"""Reproduce E1–E5 on macOS, with network and declared original roots denied."""

import argparse
import importlib
import json
import os
import shutil
import socket
import subprocess
import sys
import tarfile
from contextlib import contextmanager
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import diagnose  # noqa: E402
import inventory as inv  # noqa: E402


def bind_controls(denies):
    controls = {}
    roots, files = set(), set()
    for directory, test in denies:
        directory = inv.absolute(directory)
        path = inv.absolute(directory / inv.relative(test))
        inv.require(directory.is_dir() and path.is_file(), "missing source control")
        identities = [(s.st_dev, s.st_ino) for s in (directory.stat(), path.stat())]
        inv.require(
            identities[0] not in roots and identities[1] not in files,
            "repeated directory or source control",
        )
        roots.add(identities[0])
        files.add(identities[1])
        with path.open("rb") as f:
            inv.require(f.read(1), "empty source control")
        controls[str(directory)] = test
    inv.require(len(controls) >= 3, "need three distinct source roots")
    return controls


def denied(controls):
    hits = set()
    for root, relative in controls.items():
        path = Path(root) / inv.relative(relative)
        try:
            with path.open("rb") as f:
                f.read(1)
        except PermissionError:
            hits.add(root)
    inv.require(hits == controls.keys() and len(hits) >= 3, "source denial failed")
    with socket.socket() as sock:
        try:
            sock.bind(("127.0.0.1", 0))
        except PermissionError:
            return len(hits)
    raise inv.Refused("network denial failed")


def run_isolated(stage, result, original, denies):
    controls = bind_controls(denies)
    params, rules = [], []
    for i, directory in enumerate(controls):
        params.extend(["-D", f"DIR{i}={directory}"])
        rules.append(f'(subpath (param "DIR{i}"))')
    profile = "(version 1)(allow default)(deny network*)(deny file-read* " + " ".join(rules) + ")"
    with inv.fresh(result) as work:
        subprocess.run(
            [
                "/usr/bin/sandbox-exec",
                *params,
                "-p",
                profile,
                sys.executable,
                "-I",
                "-B",
                "-S",
                Path(__file__).resolve(),
                "--inside",
                stage,
                work,
                original,
                json.dumps(controls),
            ],
            check=True,
            cwd=work,
            env={},
        )
        for i in range(1, 6):
            name = f"E{i}.json"
            print(name, inv.sha(inv.read(work / name)))


@contextmanager
def mutate(path, mode):
    """Only modify disposable copies. Restore exact bytes, dates and modes."""
    backup = path.with_name(path.name + ".saved")
    if mode == "extra":
        inv.put(path, b"unexpected")
        try:
            yield
        finally:
            path.unlink()
        return
    with inv_scratch(path) as external:
        saved = external / backup.name
        path.rename(saved)
        try:
            if mode == "changed":
                inv.put(path, b"changed")
            elif mode == "redirected":
                path.symlink_to(saved)
            elif mode == "linked":
                os.link(saved, path)
            elif mode == "old roster":
                inv.put(path, inv.read(external.parent / "historical.json"))
            else:
                inv.require(mode == "missing", "unknown mutation")
            yield
        finally:
            path.unlink(missing_ok=True)
            saved.rename(path)


@contextmanager
def inv_scratch(path):
    # All mutations run below the isolated review's fresh working directory.
    inv.require(path.is_relative_to(Path.cwd()), "test cannot modify originals")
    directory = Path.cwd() / "scratch"
    directory.mkdir()
    try:
        yield directory
    finally:
        directory.rmdir()


def producer_refusals(stage, work, original):
    replica = work / "staging copy"
    shutil.copytree(stage, replica, symlinks=True)
    inv.put(work / "historical.json", original)
    selected = replica / "owners/act/act_common.py"
    outcomes = {}
    for mode, target in [
        ("missing", selected),
        ("changed", selected),
        ("extra", selected.parent / "unexpected"),
        ("redirected", selected),
        ("linked", selected),
        ("old roster", replica / "manifests/act.json"),
    ]:
        dest = work / "must not exist"
        with mutate(target, mode):
            try:
                build.build(replica, dest)
            except inv.Refused as exc:
                inv.require(not dest.exists(), "partial bundle escaped")
                outcomes[mode] = str(exc)
            else:
                raise inv.Refused("invalid input produced a bundle")
    return outcomes


def refused(value):
    inv.require(
        value["status"] == "DEPENDENCY_INTEGRITY_ERROR"
        and value.get("ownerReport") is None
        and value.get("domainReport") is None,
        "unsafe verdict or unexpected failure",
    )
    return value["error"].split(":", 1)[0]


def selection_refusals(root, t, candidate):
    cases = {}

    def reject(group, target, mode, domain=False):
        with mutate(target, mode):
            response = diagnose.evaluate(t, root, candidate) if domain else t.preflight("act")
            cases[group + " " + mode] = refused(response)

    for mode in ("missing", "changed"):
        reject("interpreter", root / "python/bin/python3.12", mode)
    for group in ("stdlib", "native-runtime", "libraries", *inv.OWNERS):
        manifest = json.loads(inv.read(root / "manifests" / (group + ".json")))
        directory = root / manifest["root"]
        for mode in ("missing", "changed", "redirected", "linked"):
            reject(group, directory / manifest["files"][0]["path"], mode)
        reject(group, directory / "unexpected.txt", "extra")
    for group in ("libraries", "owners", "manifests"):
        reject(group + " directory", root / group, "redirected")
    for path in ("dependency-selection.json", "verify_domain.py", "candidate-manifest.json"):
        reject(path, root / "verifier" / path, "changed", True)
    reject("verifier", root / "verifier/unselected.py", "extra", True)
    stdlib = root / "python/lib/python3.12"
    reject("selected cache", stdlib / "__pycache__/__future__.cpython-312.pyc", "changed", True)
    source = stdlib / "__future__.py"
    info = source.stat()
    try:
        os.utime(source, (info.st_atime, info.st_mtime + 1))
        failure = refused(diagnose.evaluate(t, root, candidate))
        inv.require(failure == "CACHE_FALLBACK_REFUSED", "invalid cache used")
        cases["stale selected cache"] = failure
    finally:
        os.utime(source, ns=(info.st_atime_ns, info.st_mtime_ns))
    try:
        t.verify_interpreter(t.load_selection())
    except t.IntegrityError as exc:
        inv.require(str(exc) == "RUNNING_INTERPRETER_IDENTITY_MISMATCH", "wrong refusal")
        cases["different interpreter"] = str(exc)
    else:
        raise inv.Refused("wrong interpreter accepted")
    inv.verify(root)
    return cases


def import_probe(root, folder):
    inv.verify(root)
    t = diagnose.transport(root)
    selection = t.load_selection()
    t.verify_interpreter(selection)
    pin = inv.expected()["descriptor"]["candidateManifestRawSha256"]
    t.install_import_guard(
        selection, "domain", t.verify_dependencies(selection), t.candidate_closure(pin)
    )
    sys.path.insert(0, str(folder))
    try:
        importlib.import_module("unselected_probe")
    except t.IntegrityError as exc:
        inv.require(str(exc).startswith("UNPINNED_IMPORT_ORIGIN:"), "wrong import refusal")
        return
    raise inv.Refused("unexpected import")


def install(output, work):
    pins = inv.expected()
    archive = output / inv.ARCHIVE
    inv.read(archive, pins["archiveRawSha256"], pins["archiveByteLength"])
    destination = work / "install"
    destination.mkdir()
    with tarfile.open(archive, "r:") as tar:
        seen = set()
        for item in tar:
            path = inv.relative(item.name)
            inv.require(
                item.isfile() and path.parts[0] == "bundle" and path not in seen,
                "unexpected archive entry",
            )
            seen.add(path)
            target = destination / path
            inv.put(target, tar.extractfile(item).read())
            target.chmod(item.mode & 0o755)
            os.utime(target, (item.mtime, item.mtime))
        inv.require(len(seen) == pins["archiveMembers"], "archive count")
    return destination / "bundle"


def reconcile(root, stage):
    src, selection, inputs, _ = inv.checkout()
    owners = build.verify_stage(stage, src, selection, inputs)
    for kind, group in {**inputs, **owners}.items():
        inv.require(
            inv.read(root / f"manifests/{kind}.json") == inv.raw(group), "inventory changed"
        )
        for r in group["files"]:
            inv.read(root / group["root"] / r["path"], r["rawSha256"], r["byteLength"])
    for row in src["project"] + src["verifier"]:
        inv.read(root / "verifier" / row["path"], row["rawSha256"], row["byteLength"])
    ip = selection["interpreter"]
    inv.read(root / ip["path"], ip["rawSha256"])
    return dict(
        preservedVerifier=281,
        generatedVerifier=2,
        owners=sum(inv.OWNERS.values()),
        python=1,
        stdlib=935,
        native=2,
        libraries=146,
    )


def observe(root):
    # ctime catches writes even if the original mode and mtime were restored.
    return {p: p.stat().st_ctime_ns for p in root.rglob("*")}


def checked_call(root):
    before = observe(root)
    reply = diagnose.run(root)
    inv.require(observe(root) == before, "write during diagnostic")
    return reply


def check_distinct_roots(work):
    folder = work / "duplicate controls"
    items = [(folder, name) for name in ("one", "two", "three")]
    for root, name in items:
        inv.put(root / name, b"readable")
    try:
        bind_controls(items)
    except inv.Refused as exc:
        inv.require(str(exc) == "repeated directory or source control", "unexpected control error")
        return True
    raise inv.Refused("counted one root three times")


def check_literal(work):
    rows = inv.checkout()[0]["project"]
    project = work / "project copy"
    shutil.copytree(inv.HERE / "project", project)
    source = project / (inv.FENCED + ".md")
    good = inv.read(source)
    rejected = []
    for label, bad in [
        ("framing", b"!" + good[1:]),
        ("missing final newline", good[: -len(inv.END) - 1] + inv.END),
        ("same-size edit", good.replace(b"def resolve(", b"def changed(", 1)),
        ("appended data", good + b"extra"),
    ]:
        source.write_bytes(bad)
        try:
            inv.project_members(project, rows)
        except inv.Refused:
            rejected.append(label)
        else:
            raise inv.Refused("changed source accepted")
    source.write_bytes(good)
    inv.project_members(project, rows)
    return rejected


def exercise(stage, work, original, controls):
    denied_count = denied(controls)
    output = work / "fresh"
    pins = build.build(stage, output)
    root = install(output, work)
    inv.verify(root)
    totals = reconcile(root, stage)
    first = checked_call(root)

    old_roster = inv.read(original, inv.checkout()[0]["rosters"]["act"])
    inv.indexed(json.loads(old_roster)["files"], 29)
    refusals = producer_refusals(stage, work, old_roster)
    inv.put(
        work / "E1.json",
        inv.raw(
            dict(
                rootsDenied=denied_count,
                networkDenied=True,
                offlineCall=first["result"],
                inventory=totals,
                build=pins,
                producerRefusals=refusals,
                sourceRefusals=check_literal(work),
                repeatedRootRefused=check_distinct_roots(work),
            )
        ),
    )

    moved = work / "another location with spaces"
    root.rename(moved)
    inv.require(not root.exists(), "first installation still present")
    second = checked_call(moved)
    inv.require(first == second and denied(controls) == denied_count, "relocation mismatch")
    t = diagnose.transport(moved)
    candidate = pins["descriptor"]["candidateManifestRawSha256"]
    cases = selection_refusals(moved, t, candidate)
    rogue = work / "rogue"
    inv.put(rogue / "unselected_probe.py", b'raise RuntimeError("unselected module ran")')
    subprocess.run(
        [
            moved / "python/bin/python3.12",
            "-I",
            "-B",
            "-S",
            Path(__file__).resolve(),
            "--probe",
            moved,
            rogue,
        ],
        env={},
        check=True,
        timeout=90,
    )
    cases["unselected import"] = "UNPINNED_IMPORT_ORIGIN"
    inv.put(work / "E2.json", inv.raw(dict(refusals=len(cases), cases=cases)))

    reference = json.loads(
        inv.read(diagnose.CHECKS / "baseline-domain-report.json", diagnose.REFERENCE)
    )
    stale = refused(diagnose.evaluate(t, moved, reference["packageManifestRawSha256"]))
    inv.require(stale == "CANDIDATE_MANIFEST_BYTES_MISMATCH", "stale pin failure")
    preflights = {}
    selection = inv.checkout()[1]
    for name in inv.OWNERS:
        reply = t.preflight(name)
        digest = selection["owners"][name]["manifestRawSha256"]
        inv.require(
            reply["status"] == "PREFLIGHT_OK" and reply["ownerPackageManifestRawSha256"] == digest,
            "preflight mismatch",
        )
        diagnose.origins(moved, reply)
        preflights[name] = digest
    inv.put(
        work / "E3.json",
        inv.raw(
            dict(
                preflights=preflights,
                staleRefusal=stale,
                inventory=totals,
                request=diagnose.REQUEST,
                reference=diagnose.REFERENCE,
                report=first["reportSha256"],
                changedFields=first["changedFields"],
                candidate=candidate,
            )
        ),
    )
    inv.verify(moved)
    inv.put(
        work / "E4.json",
        inv.raw(
            dict(
                first=first,
                moved=second,
                firstPathAbsent=True,
                rootsDenied=denied_count,
                writes=0,
                inventoryPreserved=True,
                missing=cases["act missing"],
                differentInterpreter=cases["different interpreter"],
            )
        ),
    )
    inv.put(work / "E5.json", inv.raw(dict(first, acceptanceGranted=False)))


if __name__ == "__main__":
    inv.host()
    if sys.argv[1:2] == ["--inside"]:
        exercise(Path(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4]), json.loads(sys.argv[5]))
    elif sys.argv[1:2] == ["--probe"]:
        import_probe(Path(sys.argv[2]), Path(sys.argv[3]))
    else:
        parser = argparse.ArgumentParser(description=__doc__)
        parser.add_argument("stage", type=Path)
        parser.add_argument("result", type=Path)
        parser.add_argument("--old-act", type=Path, required=True)
        parser.add_argument(
            "--deny",
            nargs=2,
            metavar=("ROOT", "READABLE_MEMBER"),
            action="append",
            required=True,
            type=Path,
        )
        args = parser.parse_args()
        run_isolated(
            inv.absolute(args.stage),
            inv.absolute(args.result),
            inv.absolute(args.old_act),
            [(root, str(test)) for root, test in args.deny],
        )
