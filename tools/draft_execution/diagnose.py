"""Call only the fictional diagnostic. Check the bundle before starting its Python."""

import argparse
import importlib.machinery
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory as inv  # noqa: E402

REQUEST = "0267c95676e9b79b05142cbe29be76839494c0276960142c102faff79245760c"
REFERENCE = "0dcd68480dec07421ce1f6418963b14f7ecf3846d588fed7ce3b47b3e28af31e"
CHECKS = inv.HERE / "checks"
GATES = dict(
    status="FAIL",
    implementationCompleteness="INCOMPLETE",
    atomicCommit="NOT_EVALUATED",
    runtimeAdmission="NOT_ESTABLISHED",
    payload=None,
)


def transport(root):
    # Import by the already verified path, never via ambient module search.
    path = root / "verifier/owner_calls.py"
    data = inv.read(path, inv.expected()["descriptor"]["ownerTransportRawSha256"])
    spec = importlib.util.spec_from_file_location("selected_transport", path)
    module = importlib.util.module_from_spec(spec)
    exec(compile(data, str(path), "exec"), module.__dict__)
    return module


def evaluate(t, root, candidate):
    packet = json.loads(inv.read(CHECKS / "public-request.json", REQUEST, 15291))
    return t.evaluate_domain(
        t.wire_bytes(packet["intent"]),
        t.wire_bytes(packet["proposedResult"]),
        package={
            "root": str(root / "verifier"),
            "manifestRawSha256": candidate,
            "selectedAction": "ASSERT_OPERATION_CLAIM",
        },
        owner_inputs={},
    )


def origins(root, reply):
    inv.require("importsBeforeChecker" in reply, "missing import audit")
    if reply["status"] == "DOMAIN_REPORT":
        inv.require("importsAfterChecker" in reply, "missing post-call import audit")
    for phase in ("importsBeforeChecker", "importsAfterChecker"):
        if phase in reply:
            inv.require(
                reply[phase] and all(Path(r["path"]).is_relative_to(root) for r in reply[phase]),
                "unexpected import root",
            )


def caches():
    class CacheOnly(importlib.machinery.SourceFileLoader):
        def source_to_code(self, *args, **kwargs):
            raise inv.Refused("selected cache would compile")

        def set_data(self, *args, **kwargs):
            raise inv.Refused("cache write requested")

    selected = list((Path(sys.prefix) / "lib/python3.12").rglob("*.pyc"))
    for cache in selected:
        source = importlib.util.source_from_cache(str(cache))
        inv.require(CacheOnly("probe", source).get_code("probe") is not None, "cache miss")
    inv.require(len(selected) == 188, "cache count")
    return len(selected)


def diagnostic(root, descriptor):
    t = transport(root)
    candidate = descriptor["candidateManifestRawSha256"]
    t.candidate_closure(candidate)
    selection = t.load_selection()
    t.verify_interpreter(selection)
    t.verify_dependencies(selection)
    result = evaluate(t, root, candidate)
    inv.require(result["status"] == "DOMAIN_REPORT", "expected a diagnostic report")
    origins(root, result)
    reference = json.loads(inv.read(CHECKS / "baseline-domain-report.json", REFERENCE, 41356))
    inv.require(reference["packageManifestRawSha256"] != candidate, "expected previous reference")
    reference["packageManifestRawSha256"] = candidate
    report = result["domainReport"]
    inv.require(inv.raw(report) == inv.raw(reference), "changed findings")
    inv.require(all(k in report and report[k] == v for k, v in GATES.items()), "gate changed")
    inv.require(all(r.get("accepted", False) is False for r in (report, result)), "acceptance")
    return dict(
        result="DOMAIN_REPORT",
        **GATES,
        liveC4=descriptor["liveC4"],
        realApproval=descriptor["realApproval"],
        publication=descriptor["publication"],
        selectedPrefix=True,
        importsSelected=True,
        reusedCaches=caches(),
        reportSha256=inv.sha(inv.raw(report)),
        changedFields=["packageManifestRawSha256"],
    )


def run(root):
    root = inv.absolute(root)
    descriptor = inv.verify(root)
    result = subprocess.run(
        [
            root / descriptor["pythonRelativePath"],
            "-I",
            "-B",
            "-S",
            Path(__file__).resolve(),
            root,
            "--selected",
        ],
        cwd=root,
        env={"PYTHONDONTWRITEBYTECODE": "1"},
        check=True,
        stdout=subprocess.PIPE,
        timeout=120,
    )
    inv.verify(root)
    return json.loads(result.stdout)


if __name__ == "__main__":
    inv.host()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bundle", type=Path)
    parser.add_argument("--selected", action="store_true", help=argparse.SUPPRESS)
    args = parser.parse_args()
    base = inv.absolute(args.bundle)
    summary = diagnostic(base, inv.verify(base)) if args.selected else run(base)
    print(json.dumps(summary, indent=2))
