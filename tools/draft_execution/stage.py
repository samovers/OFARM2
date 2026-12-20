"""Read the pinned public OFARM objects and the supplied vendor files once."""

import argparse
import io
import json
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import inventory as inv  # noqa: E402


def blobs(repo, requests):
    """Use a trusted complete Git clone. Never run a checkout or a fetch."""
    query = "".join(f"{commit}:{inv.relative(path)}\n" for commit, path in requests)
    result = subprocess.run(
        ["/usr/bin/git", "--no-replace-objects", "-C", repo, "cat-file", "--batch"],
        input=query.encode(),
        stdout=subprocess.PIPE,
        check=True,
        env={
            "PATH": "/usr/bin:/bin",
            "GIT_NO_LAZY_FETCH": "1",
            "GIT_CONFIG_NOSYSTEM": "1",
            "GIT_CONFIG_GLOBAL": "/dev/null",
            "GIT_ALLOW_PROTOCOL": "",
        },
    )
    stream = io.BytesIO(result.stdout)
    for _ in requests:
        header = stream.readline().split()
        inv.require(len(header) == 3 and header[1] == b"blob", "missing public blob")
        size = int(header[2])
        data = stream.read(size)
        inv.require(len(data) == size and stream.read(1) == b"\n", "short Git object")
        yield header[0].decode(), data
    inv.require(not stream.read(), "unexpected Git output")


def roster(name, rows, src, inputs, provenance):
    if name == "act":
        excluded = {
            "DELIVERY_MANIFEST.json",
            "sources/approved-proposal.md",
            "sources/interface-review.md",
        }
        selected = inputs["act"]
        public = inv.indexed(rows, 29)
        inv.require(
            public.keys() - inv.indexed(selected["files"], 26).keys() == excluded,
            "act roster changed",
        )
        for r in selected["files"]:
            inv.require(all(r[k] == v for k, v in public[r["path"]].items()), "act pin")
        return selected
    if name == "state":
        return {**src["state"], "files": rows}
    # Reconstruct the frozen provenance fields from the public input pins.
    # These are inert annotations. Only the reviewed Git map supplies files.
    for row in rows:
        row["originalSource"] = provenance["owners/" + name + "/" + row["path"]]
    return dict(
        kind=name,
        selection="UNCHANGED_FROZEN_EXTERNAL_SUBSET",
        root="owners/" + name,
        frozenManifestRawSha256=src["metadata"]["frozenManifestRawSha256"],
        fileCount=len(rows),
        files=rows,
        deliverySealMeaning="A DELIVERY_MANIFEST is provenance only. "
        "Its larger reviewed delivery is not the selected runtime subset.",
    )


def owner_sources(repo, output, src, selection, inputs, provenance):
    requests = [(src["revision"], src["rosterDirectory"] + n + ".json") for n in inv.OWNERS]
    members = []
    for name, (_, data) in zip(inv.OWNERS, blobs(repo, requests), strict=True):
        inv.require(inv.sha(data) == src["rosters"][name], "upstream roster changed")
        manifest = roster(name, json.loads(data)["files"], src, inputs, provenance)
        owner = selection["owners"][name]
        inv.require(inv.sha(inv.raw(manifest)) == owner["manifestRawSha256"], "owner roster")
        inv.put(output / owner["manifestPath"], inv.raw(manifest))
        entries = inv.indexed(manifest["files"], inv.OWNERS[name])
        if name in src["ownerSources"]:
            groups = src["ownerSources"][name]["groups"]
            paths = {p: d + "/" + p for d, group in groups.items() for p in group}
            inv.require(paths.keys() == entries.keys(), "owner source coverage")
        for path, row in entries.items():
            if name == "act":
                origin = manifest["sourceCommit"], row["sourcePath"]
            elif name == "state":
                origin = manifest["head"], path
            else:
                origin = src["ownerSources"][name]["revision"], paths[path]
            members.append((origin, owner["root"] + "/" + path, row))
    return members


def copy_public(repo, output, members):
    requests = [origin for origin, _, _ in members]
    for (_, destination, row), (oid, data) in zip(members, blobs(repo, requests), strict=True):
        inv.require(
            len(data) == row["byteLength"]
            and inv.sha(data) == row["rawSha256"]
            and oid == row.get("gitBlob", oid),
            "public source mismatch",
        )
        inv.put(output / inv.relative(destination), data)


def stage(repo, vendor, output):
    repo, vendor = inv.absolute(repo), inv.absolute(vendor)
    src, selection, inputs, _ = inv.checkout()
    assets = inv.external(inputs)
    inv.closed(vendor, assets)
    with inv.fresh(output) as work:
        for name, (digest, size) in assets.items():
            inv.put(work / "vendor" / name, inv.read(vendor / name, digest, size))
        ((_, license_text),) = blobs(repo, [(src["revision"], "LICENSE")])
        inv.require(inv.sha(license_text) == src["licenseSha256"], "OFARM terms")
        inv.put(work / "OFARM-LICENSE", license_text)
        copy_public(
            repo,
            work,
            [
                ((r["revision"], r["sourcePath"]), "verifier/" + r["path"], r)
                for r in src["verifier"]
            ],
        )
        pins = json.loads(inv.read(work / "verifier/input-pins.json"))["members"]
        owners = owner_sources(repo, work, src, selection, inputs, {p["path"]: p for p in pins})
        copy_public(repo, work, owners)


if __name__ == "__main__":
    inv.host()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ofarm", type=Path)
    parser.add_argument("vendor", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    stage(args.ofarm, args.vendor, args.output)
    print("Staged 270 public verifier files, 326 owner files and 10 vendor inputs.")
