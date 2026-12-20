"""Build the pinned local diagnostic offline. No package installation or extraction to existing paths."""

import argparse
import importlib.util
import io
import json
import os
import stat
import sys
import tarfile
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory as inv  # noqa: E402


def verify_stage(stage, src, selection, inputs):
    # Reject redirected entries before opening even the manifests.
    files, _ = inv.names(stage)
    resources = inv.external(inputs)
    expected = ["vendor/" + p for p in resources] + ["OFARM-LICENSE"]
    expected.extend("verifier/" + r["path"] for r in src["verifier"])
    owners = {}
    for kind, count in inv.OWNERS.items():
        owner = selection["owners"][kind]
        path = owner["manifestPath"]
        inv.require(path in files, "missing owner inventory")
        manifest = json.loads(inv.read(stage / path, owner["manifestRawSha256"]))
        inv.require(
            manifest["root"] == owner["root"] and manifest["fileCount"] == count,
            "owner selection mismatch",
        )
        owners[kind] = manifest
        expected.append(path)
        expected.extend(owner["root"] + "/" + p for p in inv.indexed(manifest["files"], count))
    inv.closed(stage, expected)
    for name, (digest, size) in resources.items():
        inv.read(stage / "vendor" / name, digest, size)
    inv.read(stage / "OFARM-LICENSE", src["licenseSha256"])
    return owners


def copy_members(source, destination, rows):
    for pin in rows:
        path = inv.relative(pin["path"])
        inv.put(destination / path, inv.read(source / path, pin["rawSha256"], pin["byteLength"]))


def supply_code(stage, root, src, selection, inputs, owners, project):
    verifier = root / "verifier"
    copy_members(stage / "verifier", verifier, src["verifier"])
    for name, data in project.items():
        inv.put(verifier / name, data)
    for kind, manifest in owners.items():
        path = manifest["root"]
        copy_members(stage / path, root / path, manifest["files"])
        inv.put(root / "manifests" / (kind + ".json"), inv.raw(manifest))
    for label in ("native-runtime", "stdlib", "libraries"):
        inv.put(root / "manifests" / (label + ".json"), inv.raw(inputs[label]))

    for kind, owner in selection["owners"].items():
        owner.update(
            fileCount=len(owners[kind]["files"]), manifestRawSha256=inv.sha(inv.raw(owners[kind]))
        )
    settings = inv.raw(selection)
    inv.require(inv.sha(settings) == inv.SELECTION, "selection mismatch")
    inv.put(verifier / "dependency-selection.json", settings)
    template = inv.read(inv.HERE / "owner_calls.py.in", inv.TRANSPORT)
    transport = template.replace(b"@SELECTION_SHA256@", inv.sha(settings).encode())
    inv.put(verifier / "owner_calls.py", transport)

    candidate = dict(src["metadata"], members=[])
    for name in sorted(inv.names(verifier)[0]):
        data = inv.read(verifier / name)
        candidate["members"].append(dict(path=name, rawSha256=inv.sha(data), byteLength=len(data)))
    inv.require(len(candidate["members"]) == candidate["memberCount"] == 283, "candidate count")
    manifest = inv.raw(candidate)
    inv.put(verifier / "candidate-manifest.json", manifest)
    descriptor = dict(
        schemaVersion="ofarm.localPortableVerifier.v0.1",
        status="LOCAL_CANDIDATE_NOT_DOMAIN_ADMISSION",
        platform="Darwin",
        machine="arm64",
        candidateManifestRawSha256=inv.sha(manifest),
        dependencySelectionRawSha256=inv.sha(settings),
        ownerTransportRawSha256=inv.sha(transport),
        libraryManifestRawSha256=selection["libraries"]["manifestRawSha256"],
        pythonRelativePath=selection["interpreter"]["path"],
        verifierRelativePath="verifier",
        liveC4="NOT_EVALUATED",
        realApproval="BLOCKED",
        publication="BLOCKED",
    )
    inv.put(root / "bundle.json", inv.raw(descriptor))
    return descriptor


def runtime(vendor, root, selection, inputs):
    # Never extract paths or restore modes, links or timestamps supplied by an archive.
    prefix = "codex-primary-runtime/dependencies/"
    wanted = {selection["interpreter"]["path"]: selection["interpreter"]}
    for kind in ("stdlib", "native-runtime"):
        group = inputs[kind]
        for row in group["files"]:
            wanted[group["root"] + "/" + row["path"]] = row
    inv.require(len(wanted) == 938, "runtime inventory")
    found = set()
    with tarfile.open(vendor / inv.VENDOR, "r|xz") as archive:
        for info in archive:
            if not info.name.startswith(prefix):
                continue
            name = info.name[len(prefix) :]
            if name not in wanted:
                continue
            inv.require(info.isfile() and name not in found, "invalid runtime member")
            row = wanted[name]
            data = archive.extractfile(info).read()
            inv.require(
                len(data) == row.get("byteLength", info.size) and inv.sha(data) == row["rawSha256"],
                "runtime file changed",
            )
            inv.put(root / inv.relative(name), data)
            found.add(name)
    inv.require(found == wanted.keys(), "missing runtime member")

    libs = inputs["libraries"]
    remaining = inv.indexed(libs["files"], 146)
    for wheel in libs["wheels"]:
        with zipfile.ZipFile(vendor / wheel["filename"]) as source:
            for info in source.infolist():
                if info.is_dir():
                    continue
                name = info.filename
                mode = stat.S_IFMT(info.external_attr >> 16)
                inv.require(name in remaining and mode in (0, stat.S_IFREG), "invalid wheel entry")
                data, row = source.read(info), remaining.pop(name)
                inv.require(
                    len(data) == row["byteLength"] and inv.sha(data) == row["rawSha256"],
                    "wheel member mismatch",
                )
                inv.put(root / "libraries" / inv.relative(name), data)
    inv.require(not remaining, "incomplete library set")


def cache_dates(root):
    dates = {}
    for cache in (root / "python/lib/python3.12").rglob("*.pyc"):
        data = inv.read(cache)
        source = Path(importlib.util.source_from_cache(str(cache)))
        inv.require(
            data[:4] == importlib.util.MAGIC_NUMBER
            and data[4:8] == bytes(4)
            and source.stat().st_size == int.from_bytes(data[12:16], "little"),
            "wrong timestamp cache",
        )
        dates[source.relative_to(root).as_posix()] = int.from_bytes(data[8:12], "little")
    inv.require(len(dates) == 188, "wrong cache count")
    return dates


def seal(root, archive, descriptor):
    dates = cache_dates(root)
    rows = []
    for name in sorted(inv.names(root)[0]):
        data = inv.read(root / name)
        mode = (
            0o755 if name == "python/bin/python3.12" or name.endswith((".so", ".dylib")) else 0o644
        )
        rows.append(
            dict(
                path=name,
                rawSha256=inv.sha(data),
                byteLength=len(data),
                mode=mode,
                mtime=dates.get(name, 0),
            )
        )
    inventory = inv.raw(
        dict(schemaVersion="ofarm.portableExecutionInventory.v0.1", fileCount=len(rows), files=rows)
    )
    inv.put(root / "bundle-manifest.json", inventory)
    entries = rows + [dict(path="bundle-manifest.json", mode=0o644, mtime=0)]
    with tarfile.open(archive, "x", format=tarfile.PAX_FORMAT) as tar:
        for row in sorted(entries, key=lambda x: x["path"]):
            path = root / row["path"]
            data = inv.read(path)
            info = tarfile.TarInfo("bundle/" + row["path"])
            info.size, info.mode, info.mtime = len(data), row["mode"], row["mtime"]
            path.chmod(info.mode)
            os.utime(path, (info.mtime, info.mtime))
            tar.addfile(info, io.BytesIO(data))
    return dict(
        descriptor=descriptor,
        bundleManifestRawSha256=inv.sha(inventory),
        inventoryMembers=len(rows),
        archiveMembers=len(entries),
        archiveByteLength=archive.stat().st_size,
        archiveRawSha256=inv.sha(inv.read(archive)),
    )


def assemble(stage, work):
    src, selection, inputs, project = inv.checkout()
    owners = verify_stage(stage, src, selection, inputs)
    root = work / "bundle"
    descriptor = supply_code(stage, root, src, selection, inputs, owners, project)
    runtime(stage / "vendor", root, selection, inputs)
    inv.put(root / "README.md", inv.read(inv.HERE / "BUNDLE.md", inv.README))
    inv.put(
        root / "licenses/OFARM-LICENSE", inv.read(stage / "OFARM-LICENSE", src["licenseSha256"])
    )
    notices = inv.read(inv.HERE / "inputs/notices.json", inv.NOTICES)
    inv.put(root / "licenses/sources.json", notices)
    for notice in json.loads(notices):
        name = notice["project"] + "-license.terms"
        inv.put(root / "licenses" / name, inv.read(stage / "vendor" / name, notice["sha256"]))
    return seal(root, work / inv.ARCHIVE, descriptor)


def build(stage, output):
    stage, output = inv.absolute(stage), inv.absolute(output)
    inv.require(not output.is_relative_to(stage), "output inside inputs")
    with inv.fresh(output) as work:
        result = assemble(stage, work)
        inv.require(result == inv.expected(), "output differs from reviewed selection")
        inv.put(work / "result.json", inv.raw(result))
    return result


if __name__ == "__main__":
    inv.host()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    print(inv.raw(build(args.stage, args.output)).decode())
