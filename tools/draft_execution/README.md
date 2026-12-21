# Build and check the fictional draft diagnostic

[Delivery #446](https://github.com/samovers/OFARM2/issues/446) covers execution dependency verification on Apple silicon Macs. The diagnostic evaluates a fixed fictional spray request without trusted transaction or owner originals. **A successful check must produce a failed domain report.** The domain remains incomplete. Atomic commit and live C4 stay unevaluated, runtime admission stays unestablished, and real approval and payload publication stay blocked.

Use a trusted checkout at the reviewed revision. The checkout supplies the programs and expected hashes. Use a separate trusted local CPython 3.12 for staging and verification. The checker itself uses the selected 3.12.14. Git is needed only for staging. The scripts use the standard library and write only to new local destinations. Use ordinary directories under your control, direct paths without symlinks or parent traversal, a file system preserving Unix modes and timestamps, and a private location outside the source trees. The host, system libraries and original checkout must be trustworthy. Keep other writers out while a build or call is running.

## Stage once

Start at the OFARM2 repository root. Set `PY` to the absolute path of your trusted Python executable. Set `OFARM` to a trusted full clone of [samovers/OFARM](https://github.com/samovers/OFARM) with the public commits in [sources.json](sources.json) and [the act inventory](inputs/act.json). Keep Git history available. Staging reads blobs directly by commit and path, without checking out or running their code.

Set `VENDOR` to an otherwise empty directory containing exactly these ten separately acquired originals. Preserve their bytes.

| Input | Name in VENDOR | Expected source |
| --- | --- | --- |
| Python distribution | `runtime-26.1020.11348.tar.xz` | [Vendor Darwin arm64 archive](https://persistent.oaistatic.com/codex-primary-runtime/alpha/26.1020.11348/codex-primary-runtime-darwin-arm64-26.1020.11348.tar.xz), 340,356,808 bytes, [source digest](inputs/native-runtime.json) |
| Seven wheels | Each exact `filename` | Use each wheel's `url`, size and SHA-256 in [libraries.json](inputs/libraries.json). Keep the wheels intact. |
| Tcl and Tk 9.0.4 notices | `tcl-license.terms`, `tk-license.terms` | [Two URLs and pins](inputs/notices.json) |

If a required original is unavailable, stop. A nearby installed version cannot replace it. The vendor distribution is the largest availability risk.

```sh
TOOLS="$PWD/tools/draft_execution"
WORK="$(mktemp -d /private/tmp/draft-check.XXXXXX)"
"$PY" -I -B -S "$TOOLS/stage.py" "$OFARM" "$VENDOR" "$WORK/staged"
```

Staging reconstructs the five inventory files. Public provenance fields in the older inventories are annotations only. The assertion-act package keeps 26 executable and contract inputs from the published 29-entry list. The delivery manifest, approved proposal and interface review for that package stay outside the bundle. Authorization and occupancy retain their own delivery inventories. The five packages total 326 files.

## Build and call offline

```sh
"$PY" -I -B -S "$TOOLS/build.py" "$WORK/staged" "$WORK/output"
"$PY" -I -B -S "$TOOLS/diagnose.py" "$WORK/output/bundle"
```

Check for `DOMAIN_REPORT`, `FAIL`, `INCOMPLETE` and a null payload. The command exits unsuccessfully on an integrity error, an unsafe verdict or any change to the expected findings. Move the entire bundle together and repeat the second command with the new directory. No installation, settings changes or system Python writes are needed.

The output includes the local directory, a deterministic uncompressed tar archive and `result.json`. [The external pins](expected.json) bind the archive, complete inventory, candidate, dependency selection and transport. Verify against this checkout before use. The tool checks all files before starting the selected interpreter. The archive is local test material. Keep it private.

The [source map](sources.json) identifies 270 public Git originals and eleven generic project files in [project](project/). The issuer supplied one [Python source](project/condition-property-source/resolve_property.py.md) ending in a blank line. Its entire original byte sequence is visible between two fixed Markdown delimiters. This preserves that line without changing repository whitespace policy. The builder checks both delimiters and the length and digest of the complete enclosed file, then writes it under its original name. No embedded workspace reference is an input. [The transport template](owner_calls.py.in) binds one regenerated selection. Only those two members are regenerated among the 283 verifier members. The 935 standard-library files include 188 timestamp caches. The builder aligns copied source dates with their selected caches and retains two native libraries and 146 wheel files. Each worker loads all 188 verified caches into its import loader before checking. It records how many cached modules the guarded imports actually request. Python startup imports precede this counter. The loader compiles other verified sources only when they have no selected cache. A missing, changed or stale selected cache must stop the run. The bundle preserves OFARM's license, Python's license and bundled notices, wheel notices, and Tcl and Tk terms.

## Reproduce the five Mac checks

Use a fresh checkout and staged inputs outside the directories being denied. Before going offline, save the public 29-entry inventory **only for the rejection test**.

```sh
git -C "$OFARM" show a343920df53a7a85aecd6ec910c644fe245f5dc6:04_implementation_and_conformance/conformance_runners/complete_typed_assertion/implementation/dependency-manifests/act.json > "$WORK/old-act.json"
```

On the original host, deny the original workspace, prototype and shared Python. On a new Mac without those originals, use three real source directories such as the OFARM clone, vendor directory and a separate original checkout. For each distinct directory supply a separate existing readable relative file as a control. The check rejects repeated directory or file identities. This example uses the latter arrangement with `ORIGINAL` set to the other checkout. Use a Python executable outside the denied directories.

```sh
"$PY" -I -B -S "$TOOLS/review.py" "$WORK/staged" "$WORK/review" \
  --old-act "$WORK/old-act.json" \
  --deny "$OFARM" LICENSE \
  --deny "$VENDOR" tcl-license.terms \
  --deny "$ORIGINAL" README.md
```

The check requires macOS `sandbox-exec`. It confirms the controls can be read before isolation, refuses if reads or a loopback bind succeed inside isolation, and writes five local results with SHA-256 digests.

| Record | What it checks |
| --- | --- |
| E1 | Fresh offline build, pinned archive install, diagnostic call and rejection of missing, changed, extra, linked or old inputs, altered source blocks and duplicate denial roots |
| E2 | Selected code, membership, redirection, interpreter and import refusals before a verdict |
| E3 | Independent inventories, five preflight hashes, stale candidate rejection and the complete fixed report except its updated package fingerprint |
| E4 | Two locations, matching findings, worker cache loads and actual import counts, no recompilation of cached sources or writes, and refusals after the move |
| E5 | Closed gates on the fictional request |

Keep review outputs local. The separate practice app can take the new pins only after this delivery merges.
