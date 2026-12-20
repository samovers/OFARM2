"""Integrity checks shared by the staging, build and offline review commands."""

import hashlib
import json
import platform
import stat
import sys
import tempfile
from contextlib import contextmanager
from pathlib import Path, PurePosixPath

HERE = Path(__file__).resolve().parent
SOURCES = "e0b6efa6ffb72d4af6966acf6809d1c92fe7e109c2d50733f60b3fef6a170c6f"
SELECTION = "ffc862cdc222cd7be22094b4b359ff78f7043c65056d6f4835ccb02e4428ae6a"
NOTICES = "e8c9e3fe35a053a14f4d17e1334601065d81d69a33f70a8cf76e8e0f9734c4c7"
TRANSPORT = "0bb5a4296b186bdbea47293492a2f40fa655a260b40a28a92a4a32fbb13dae83"
README = "5ca23c0eb01898985c87c1d2fb716b767723178bf4318eed77f23aea7f4d2bbc"
VENDOR = "runtime-26.1020.11348.tar.xz"
ARCHIVE = "draft-execution-darwin-arm64.tar"
OWNERS = {"act": 26, "event": 15, "authorization": 14, "occupancy": 12, "state": 259}


class Refused(ValueError):
    """A closed inventory or startup precondition failed."""


def require(condition, reason):
    if not condition:
        raise Refused(reason)


def host():
    require(
        sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode,
        "launch with -I -S -B",
    )
    require(
        sys.version_info[:2] == (3, 12)
        and sys.implementation.name == "cpython"
        and sys.platform == "darwin"
        and platform.machine() == "arm64",
        "requires a trusted local CPython 3.12 on Darwin arm64",
    )


def sha(data):
    return hashlib.sha256(data).hexdigest()


def raw(value):
    return (json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + "\n").encode()


def absolute(path):
    path = Path(path).absolute()
    require(
        ".." not in path.parts and path.resolve(strict=False) == path,
        "use a direct path without links or parent traversal",
    )
    return path


def relative(name):
    value = PurePosixPath(name)
    require(
        not value.is_absolute()
        and value.parts
        and ".." not in value.parts
        and value.as_posix() == name
        and "\\" not in name
        and not any(ord(c) < 32 or ord(c) == 127 for c in name),
        "unsafe member name",
    )
    return value


def read(path, digest=None, size=None):
    info = path.lstat()
    require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "redirected or nonregular input")
    require(size is None or info.st_size == size, "wrong file length")
    data = path.read_bytes()
    require(digest is None or sha(data) == digest, "file digest mismatch")
    return data


def put(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as file:
        file.write(data)
    path.chmod(0o644)


def names(root):
    """Walk explicitly. Never skip inaccessible directories or follow a link."""
    files, folders = set(), set()

    def visit(directory):
        for path in directory.iterdir():
            name = path.relative_to(root).as_posix()
            kind = path.lstat()
            if stat.S_ISDIR(kind.st_mode):
                folders.add(name)
                visit(path)
            else:
                require(
                    stat.S_ISREG(kind.st_mode) and kind.st_nlink == 1,
                    "redirected or nonregular member",
                )
                files.add(name)

    visit(absolute(root))
    return files, folders


def closed(root, expected):
    expected = list(expected)
    folders = {str(d) for n in expected for d in relative(n).parents if d.parts}
    require(len(set(expected)) == len(expected), "duplicate destination")
    require(names(absolute(root)) == (set(expected), folders), "missing or unexpected member")


@contextmanager
def fresh(output):
    """Make only a new result visible after all checks have succeeded."""
    output = absolute(output)
    require(not output.exists() and output.parent.is_dir(), "need a fresh destination")
    with tempfile.TemporaryDirectory(dir=output.parent) as tmp:
        stage = Path(tmp) / "result"
        stage.mkdir(mode=0o700)
        yield stage
        require(not output.exists() and not output.is_symlink(), "destination appeared")
        stage.rename(output)


def indexed(rows, count):
    by_name = {str(relative(row["path"])): row for row in rows}
    require(len(rows) == len(by_name) == count, "incorrect or duplicate inventory")
    return by_name


# This issuer's Python file ends with a significant blank line. The Markdown
# fence is outside the pinned bytes. Never edit, strip or synthesize newlines.
FENCED = "condition-property-source/resolve_property.py"
BEGIN, END = b"```python\n", b"```\n"


def project_members(directory, rows):
    entries = indexed(rows, 11)
    closed(directory, [n + ".md" if n == FENCED else n for n in entries])
    members = {}
    for name, row in entries.items():
        if name == FENCED:
            content = read(
                directory / (name + ".md"), size=len(BEGIN) + row["byteLength"] + len(END)
            )
            require(content.startswith(BEGIN) and content.endswith(END), "source framing")
            data = content[len(BEGIN) : -len(END)]
        else:
            data = read(directory / name, size=row["byteLength"])
        require(sha(data) == row["rawSha256"], "project source mismatch")
        members[name] = data
    return members


def checkout():
    inputs = HERE / "inputs"
    src = json.loads(read(HERE / "sources.json", SOURCES))
    closed(
        inputs,
        [
            "act.json",
            "libraries.json",
            "native-runtime.json",
            "notices.json",
            "selection.json",
            "stdlib.json",
        ],
    )
    selection = json.loads(read(inputs / "selection.json", SELECTION))
    ip = selection["interpreter"]
    pins = {
        "stdlib": ip["stdlibManifestRawSha256"],
        "libraries": selection["libraries"]["manifestRawSha256"],
        "native-runtime": selection["nativeRuntime"]["manifestRawSha256"],
        "act": selection["owners"]["act"]["manifestRawSha256"],
    }
    manifests = {n: json.loads(read(inputs / (n + ".json"), h)) for n, h in pins.items()}
    for n, count in (("stdlib", 935), ("libraries", 146), ("native-runtime", 2), ("act", 26)):
        indexed(manifests[n]["files"], count)
    project = project_members(HERE / "project", src["project"])
    public = indexed(src["verifier"], 270)
    require(project.keys().isdisjoint(public), "ambiguous verifier source")
    read(HERE / "owner_calls.py.in", TRANSPORT)
    read(HERE / "BUNDLE.md", README)
    return src, selection, manifests, project


def external(manifests):
    notices = json.loads(read(HERE / "inputs/notices.json", NOTICES))
    result = {VENDOR: (manifests["native-runtime"]["sourceArchiveRawSha256"], 340356808)}
    for wheel in manifests["libraries"]["wheels"]:
        result[wheel["filename"]] = wheel["rawSha256"], wheel["byteLength"]
    for notice in notices:
        result[notice["project"] + "-license.terms"] = notice["sha256"], notice["bytes"]
    require(len(result) == 10, "vendor input set")
    return result


def expected():
    # Fixed outside the archive. No caller-supplied digest or self-certifying descriptor.
    return json.loads(
        read(
            HERE / "expected.json",
            "2dcc69c18d0185d0d0d81b347a70f4b70159eb08a88c0a8a5cdb3517e3fb26a5",
        )
    )


def verify(root):
    root, pins = absolute(root), expected()
    files, _ = names(root)
    require("bundle-manifest.json" in files, "no bundle manifest")
    manifest = json.loads(read(root / "bundle-manifest.json", pins["bundleManifestRawSha256"]))
    members = indexed(manifest["files"], pins["inventoryMembers"])
    closed(root, [*members, "bundle-manifest.json"])
    for name, row in members.items():
        path = root / name
        read(path, row["rawSha256"], row["byteLength"])
        info = path.stat()
        require(
            stat.S_IMODE(info.st_mode) == row["mode"] and info.st_mtime_ns == row["mtime"] * 10**9,
            "mode or timestamp differs",
        )
    desc = pins["descriptor"]
    require(read(root / "bundle.json") == raw(desc), "descriptor mismatch")
    for filename, key in [
        ("owner_calls.py", "ownerTransportRawSha256"),
        ("dependency-selection.json", "dependencySelectionRawSha256"),
        ("candidate-manifest.json", "candidateManifestRawSha256"),
    ]:
        read(root / "verifier" / filename, desc[key])
    return desc
