# Local spray draft example

Enter a fictional spray record, save it offline, sync it to a local inbox,
inspect its checks, make a corrected copy and mark the draft as reviewed.
Originals are preserved. Temporary connection failures retry while the page
is running, including when the local server restarts.

This example belongs to the Slovenian plant protection record-keeping
profile. Review acknowledges a draft. The amounts and notes are fictional.
Live C4 stays unevaluated. Real approval and publication stay blocked.

## Separate execution prerequisite

Use the checker from [the merged Apple silicon Mac setup](https://github.com/samovers/OFARM2/tree/a8a8f430d63511c48a91df293fedda9da49c2de1/tools/draft_execution). Follow its instructions to build the private bundle, or use its exact local archive. It supplies Python 3.12.14, the verifier and its inputs. Keep the whole bundle together in a directory you control.

If installing from the archive, run these two commands in the directory containing `draft-execution-darwin-arm64.tar`. Choose an empty private install directory. Unpack only if the archive matches the [published hashes](https://github.com/samovers/OFARM2/blob/a8a8f430d63511c48a91df293fedda9da49c2de1/tools/draft_execution/expected.json).

```sh
INSTALL=/absolute/path/to/empty-install-directory
printf '%s  %s\n' 9a2032548bebe9d11e0e012499c78215a57671a48b5ea62f305c10b07115e89b draft-execution-darwin-arm64.tar | shasum -a 256 -c - &&
  tar -xf draft-execution-darwin-arm64.tar -C "$INSTALL"
```

Set `SPRAY_BUNDLE` to the absolute path of the built or unpacked `bundle` directory. Set `EXECUTION_TOOLS` to `tools/draft_execution` in the trusted checkout of the linked revision. Use a separate trusted local CPython 3.12 for the first check. From `profile_si_ffs/examples/spray_draft/`, run these commands.

```sh
export SPRAY_BUNDLE=/absolute/path/to/install-directory/bundle
EXECUTION_TOOLS=/absolute/path/to/trusted-checkout/tools/draft_execution
TRUSTED_PYTHON=/absolute/path/to/trusted/python3.12
export SPRAY_DRAFT_VERIFIER="$SPRAY_BUNDLE/verifier"
export SPRAY_DRAFT_PYTHON="$SPRAY_BUNDLE/python/bin/python3.12"
PYTHONDONTWRITEBYTECODE=1 "$TRUSTED_PYTHON" -B -I -S "$EXECUTION_TOOLS/diagnose.py" "$SPRAY_BUNDLE" &&
  PYTHONDONTWRITEBYTECODE=1 "$SPRAY_DRAFT_PYTHON" -B -I -S app.py --port 8766
```

A successful setup check returns `DOMAIN_REPORT` with `FAIL`, `INCOMPLETE` and a null payload for the supplier's fictional request. The app binds the candidate, execution selection and transport in [verifier-selection.json](verifier-selection.json). The selected transport resolves and checks the bundle and evaluates each eligible draft's own inputs.

Open `http://127.0.0.1:8766`. This separate port avoids sharing the original
rehearsal's browser storage. Keep the server and page open for automatic sync.
The browser must load the page online once before offline use. The server
listens only on loopback. Its local database and diagnostic reports are under
`.local/` and must not be committed. No saved user records are included here.

The five files under `fixtures/` are the fictional rehearsals for the original
form, operator details, water volume, job and amount rules. Each record selects
its own catalog by hash. The two job-format records use different catalogs.
Keep each old reader and catalog while a saved original or test fixture needs
the pair, unless a reviewed replacement reads the same bytes with the same
result.

## Checks

Use the same separate execution environment to run the checks.

```sh
PYTHONDONTWRITEBYTECODE=1 "$SPRAY_DRAFT_PYTHON" -B -I -S run_checks.py
npm ci --ignore-scripts
npx --no-install playwright install chromium
npm test
```

The browser checks require Node 20 or later. The Python runner executes all 70
existing checks and returns failure for a
skipped verifier check. The browser suite runs the 45 original cases and 11 review regressions
with a disposable inbox and fresh browser storage. It requires real verifier reports where asserted.
It includes two distinct records, correction retention, offline recovery,
server restart, lost replies, storage failures and blocked approval routes.
Test output goes under ignored `.local/test-evidence/`. The Playwright version
is locked to the version used by the completed rehearsal.

For the delivery check, use a fresh checkout on Apple silicon and block access
to the original workspace, prototype and shared Python. Replay the five saved
examples and check that missing or changed verifier inputs stop startup.

## PR boundary

The primary boundary is **draft capture and diagnostic presentation**. The PR
packages the existing behavior with mechanical source/test path changes. It
adds no feature, production handler, authentication, governed storage,
approval path, deployment, CI activation or generic C3 completion. Existing
repository schemas and the fictional builder are reused at their pinned
bytes. The external verifier implementation and its execution guard are
supplied by the separate execution bundle and are not copied into this example.

Next, enter a fictional record and open its draft review to see the findings.
