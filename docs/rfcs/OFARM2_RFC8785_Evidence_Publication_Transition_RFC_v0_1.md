# OFARM2 RFC8785 Evidence Publication Transition Prerequisite RFC v0.1

Status: proposed design; no implementation or operational authority

Date: 5 December 2026

## 1. Purpose

This RFC designs a narrow prerequisite that lets OFARM2 independently publish
authoritative evidence for one future dependency-policy candidate whose review
baseline adds `rfc8785==0.1.4`.

The accepted dependency-adoption design is draft
[PR #461](https://github.com/samovers/OFARM2/pull/461). The downstream Event
Ingress consumer remains draft
[PR #456](https://github.com/samovers/OFARM2/pull/456). PR #461 remains the
sole future dependency-adoption pull request. PR #456 must later use ordinary
post-adoption publication and may not consume the transition designed here.

This document is design only. It does not:

- implement publisher or workflow code;
- adopt `rfc8785` or change a dependency lock;
- issue or activate a grant;
- admit a candidate or run hosted baselines;
- publish evidence or accept a receipt;
- change PR #461 or PR #456;
- mark a pull request ready; or
- authorize a merge.

Every later stage requires its own current evidence, review, and human
decision under the
[Delivery Protocol](https://github.com/samovers/OFARM2/blob/fdc07e9fbd484c0e8dfd47fca57cd8aec4167493/docs/development/DELIVERY_PROTOCOL.md).

## 2. Primary trust boundary

The primary trust boundary is **independent evidence publication and receipt
custody**.

Protected assets are:

- trusted default-branch publication policy;
- the source-to-publisher handoff ticket;
- exact source and publisher run identity;
- source and published artifact IDs, provider digests, bytes, and inventories;
- the one-use authorization and consumption record;
- the transition receipt uploaded last; and
- external acceptance and retirement of that receipt.

Only after separate semantic design acceptance and implementation authority,
a future implementation in this Delivery may change only the trusted
publication selector, bounded transition admission and journal adapters,
source-to-publisher handoff fields, publisher enforcement, transition receipt,
external verifier, their tests, and mechanical workflow integration needed to
prove this boundary.

It may not change dependency installation, runtime packaging, Event Ingress,
Delivery Protocol merge order, or an unrelated authority or custody boundary.
If implementation requires one of those changes, work stops before editing it
and opens a separate prerequisite or follow-up.

### 2.1 Risk classification and primary containment

This is **high-risk Phase A** because it designs a one-use authorization
decision, changes what the independent publisher may accept, and gives durable
journal state and receipt custody acceptance consequences.

The protected assets are the trusted publication policy, exact grant, both
one-use reservations, append-only journal and acknowledged tail, provider
comment and run identities, ticket and artifact bytes, transition receipt, and
external acceptance record named above.

The primary risk is circular trust or authority amplification: candidate or
provider-controlled data could make trusted policy accept a changed dependency
environment, replay a one-use grant, or treat an ambiguous write as unused.

The containment rule is that only authenticated default-branch policy may
select transition mode from an exact, out-of-band owner decision and a
single-writer durable journal. Both source and publisher slots are reserved
before dispatch. Every public write has a durable prior intent and one exact
provider reconciliation. Qualification, publication, and external verification
independently authenticate the same fixed tuple. Unknown writes, missing state,
drift, replay, revocation, expiry, partial publication, or extra attempts are
terminal and never authorize retry or partial credit.

### 2.2 Authority and custody map

- The task owner may separately approve the design, implementation, exact
  grant, and later acceptance. No comment, run, artifact, or receipt creates
  that authority.
- Trusted default-branch policy owns transition selection, qualification,
  publisher enforcement, and receipt construction.
- The delegated operator may project an approved grant and append journal
  records. The operator cannot change the approved tuple or mint authority.
- GitHub owns authenticated comment, run, artifact, and lifecycle records.
- Candidate PR #461 and its jobs are untrusted producers of provisional
  evidence.
- The independent publisher owns artifact download, validation, publication,
  and transition-receipt custody.
- The external verifier receives expected policy and grant out of band and
  alone may append `ACCEPTED` and `RETIRED`.
- PR #456 and every other pull request are foreign consumers and have no
  transition authority.

The trusted policy revision, journal tail, one-use reservations, ticket,
provisional artifacts, five published artifacts, transition receipt, and
external acceptance record remain with their named custodians. Candidate jobs
receive no write access to those stores.

### 2.3 Trusted, untrusted, and excluded inputs

Trusted inputs are the retained owner decision record, authenticated
default-branch policy revision, immutable grant fields, acknowledged journal
tail, independently reread provider records, pinned canonical OFARM
commit/tree/path/blob chain, pinned wheel bytes after size and digest
validation, exact lock bytes, and external-verifier expectations received out
of band.

Untrusted inputs are candidate files and workflows, issue/review/comment prose
as machine evidence, provider event payloads before API reconciliation,
downloaded wheels and artifacts before validation, candidate-declared expected
values, qualification output before independent comparison, ticket and receipt
fields before provider/artifact validation, and local evidence from another
platform.

This design does not claim to contain compromise of GitHub identity or API
integrity, repository-owner or operator credentials, the configured hosted
runner image or kernel, the external verifier's custodian, or SHA-256. Network,
PyPI, public-OFARM, candidate, artifact, cache, redirect, and event-payload
substitution remain in scope and must refuse through the pinned identity and
digest chain.

### 2.4 Decision-level invariants and negative cases

The section 14 cases exercise the production resolver, guards, publisher,
journal adapter, and external verifier. A parallel test-only validator or a
generic later failure does not satisfy them.

| ID | Falsifiable invariant | Production-reachable negative case | Required result |
| --- | --- | --- | --- |
| EP-INV-001 | Only the retained owner decision and trusted resolver can select transition mode. | Candidate data, a standing comment, or a receipt supplies the expected grant or tuple. | `EP-N-001`: production resolution stays ordinary or refuses before reservation. |
| EP-INV-002 | Canonical manifest, wheel, locks, installed set, and module bytes are one exact tuple. | Any member differs at qualification, publication, or external verification. | `EP-N-002`: the earliest production validator refuses. |
| EP-INV-003 | Before the sole admission POST, the operator journal adapter requires acknowledged `SOURCE_AND_PUBLISHER_RESERVED`. Before candidate execution, the source guard authenticates the provider-visible source-binding projection of that reservation. External acceptance requires the projection to match the actual journal. | The operator tail lacks the reservation; the provider projection omits or malforms its reservation reference; or well-formed provider records disagree with the journal. | `EP-N-003`: the adapter makes no admission POST, the guard executes no candidate code for a missing or malformed projection, and the verifier appends no `ACCEPTED` record for journal disagreement. |
| EP-INV-004 | Every public write has an exact prior intent and one reconciled provider result; ambiguity never causes a second write. | The admission POST succeeds but its response is lost, then the operator restarts. | `EP-N-004`: reconciliation finds exactly one comment and source run; a second POST or dispatch path refuses. |
| EP-INV-005 | The operator may post `SOURCE_BINDING` only after acknowledged `ADMISSION_RECONCILED`. Candidate execution requires exact provider-visible admission and source-binding records. External acceptance requires those records to match `ADMISSION_RECONCILED` and `SOURCE_BOUND` in the journal. | The prior journal state is wrong; a provider field conflicts with independently reread GitHub records; a projected journal reference is missing or malformed; or well-formed provider records disagree with the journal. | `EP-N-005`: the adapter makes no binding POST, the guard executes no candidate code for an observable provider-record defect, and the verifier appends no `ACCEPTED` record for journal disagreement. |
| EP-INV-006 | The operator may post `PUBLISHER_BINDING` only after acknowledged `SOURCE_PASSED`. Artifact download requires an exact provider-visible publisher-binding record. External acceptance requires that record to match `SOURCE_PASSED` and `PUBLISHER_BOUND` in the journal. | The prior journal state is wrong; a binding field conflicts with independently reread GitHub records; a projected journal reference is missing or malformed; or well-formed provider records disagree with the journal. | `EP-N-006`: the adapter makes no binding POST, the publisher downloads no artifact for an observable provider-record defect, and the verifier appends no `ACCEPTED` record for journal disagreement. |
| EP-INV-007 | The grant permits exactly one source run and one publisher run, both attempt 1. | A duplicate event, second run, rerun, attempt 2, or concurrency race appears. | `EP-N-007`: the relevant guard or publisher refuses and the campaign becomes terminal. |
| EP-INV-008 | Receipt creation and external acceptance cannot self-select policy or precede complete publication. | A receipt supplies its own expected policy/grant, is uploaded early, is missing, or follows a partial artifact set. | `EP-N-008`: external verification refuses and no `ACCEPTED` state is appended. |
| EP-INV-009 | Lifecycle drift, policy drift, revocation, expiry, sunset, and ambiguous or partial failure are vetoes. | Any one changes after freeze or before acceptance. | `EP-N-009`: the earliest applicable production gate refuses with no retry or partial credit. |
| EP-INV-010 | The ordinary path remains unchanged and transition authority cannot transfer. | No grant exists, or PR #456 or another pull request presents the transition tuple. | `EP-N-010`: the ordinary fixture stays byte-for-byte ordinary; the foreign transition request refuses. |

## 3. Current blocker

The admitted executor can test a candidate using the proposed 50-pin baseline
lock and produce provisional baseline envelopes. Those envelopes are not
authoritative by themselves.

The independent publisher checks out trusted default-branch policy and refuses
the proposed candidate twice:

1. It hashes the trusted baseline lock and requires each envelope's declared
   dependency-lock digest to match. Trusted main has 49 pins and SHA-256
   `c634822a164f456a5d0e1280d2b47d737bc3a6629f67cd47ac7543670ae2f3f7`.
   The proposed lock has 50 pins and SHA-256
   `8593b897470c797ae6029420d2c86843dc50a9ff4d6cb8a505fb3791114fff74`.
   The current refusal is `review baseline inputs differ from trusted policy`.
2. Even if an envelope falsely declared the trusted digest, the publisher
   parses the trusted locks and independently derives the installed set.
   Trusted main derives 50 distributions and canonical SHA-256
   `43b758b3f385c4f366e64407f299977d0bfb3861fb7b6ca2ac5841b90f4dc341`.
   The proposed candidate reports 51 distributions and canonical SHA-256
   `2e5ad948974eed282b0f8b640b67f3888779438a911021acce6c28daa739b984`.
   The current refusal is `dependency environment differs from locked inputs`.

The package-manager lock remains unchanged at SHA-256
`549d9ca34c7e72097b0e135cb11039cf7a9a560dd4d9159ef6626d9fb4ad8679`.

The publisher also binds source and publisher policy identities. Old
provisional artifacts cannot be replayed under newer default-branch policy.
Changing only the candidate lock therefore cannot authorize its own
publication.

## 4. Proposed route for review

The accepted dependency-adoption design's section 9.1 describes the following
current-protocol option but does not select a prerequisite or implementation
route. This RFC proposes that option for public review: use the existing
default-branch `workflow_run` publisher and add a mutually exclusive, one-use
transition mode rather than a second competing publisher.

The trusted resolver, never candidate data, selects one of two modes:

- **ordinary**: current schemas, artifact names, receipt, and refusal behavior
  remain unchanged;
- **RFC8785 transition**: available only for one hard-coded campaign, consumer
  PR #461 after a separately authorized implementation revision, one exact
  grant, one source run, and one publisher run.

The transition uses a distinct receipt schema or an explicit versioned
extension that cannot be mistaken for an ordinary receipt. The existing five
established evidence artifact names may remain unchanged, but transition
authority comes only from the transition receipt and its external acceptance.

## 5. Delivery and consumer ordering

The publication prerequisite is its own Delivery and pull request. It can
merge first under the ordinary 49-pin policy because its own candidate does not
change either dependency lock.

The merged prerequisite pins:

- repository `samovers/OFARM2` and its provider repository ID;
- Delivery #459 and consumer PR #461;
- one campaign and grant schema;
- the canonical OFARM/wheel/lock/installed-set tuple below;
- one operator identity;
- the external verifier identity;
- maximum grant lifetime and hard campaign sunset; and
- source, publisher, artifact, and cost ceilings.

It does not pin a mutable branch name.

After the prerequisite merges, a separate #459 implementation decision may
update the already-open PR #461. A later exact grant pins that candidate's
reviewed head `H`, base `B`, provider test merge `M`, review, complete admission
text and digest, expected workflow paths, attempt ceilings, and policy closure.

Provider-assigned admission-comment, source-run, ticket, artifact,
publisher-run, and receipt IDs cannot exist at approval time. The durable
journal and reconciled provider records bind each one as it is created under
already-reserved one-use slots.

After PR #461 later merges, PR #456 refreshes onto the adopted policy and uses
the ordinary publisher. No grant or receipt from this transition transfers to
PR #456.

## 6. Canonical transition tuple

The transition is limited to this tuple:

- canonical repository: `samovers/OFARM`, provider repository ID
  `1257274986`;
- accepted merge commit:
  `2f3187f7b33770dfde677477e79cb8202843edb5`;
- accepted commit tree:
  `8b8cefdb87c01cea5a407c1dc63b2aa9e441dd81`;
- manifest path:
  `03_machine_contracts/drafts_non_default/event_ingress_classification_proof/dependency-manifest.json`;
- manifest mode/type/blob: `100644`, `blob`,
  `53582c698ef3cf97451b70ba083d616aecdc528f`;
- manifest size: 1,026 bytes;
- manifest raw SHA-256:
  `d706a5ff9ef705daef152b5f5b294fe5b1ffbf4fc42ec0e63424154fdf35a3ed`;
- distribution: `rfc8785==0.1.4`;
- wheel: `rfc8785-0.1.4-py3-none-any.whl`, 9,240 bytes, SHA-256
  `520d690b448ecf0703691c76e1a34a24ddcd4fc5bc41d589cb7c58ec651bcd48`;
- wheel URL:
  `https://files.pythonhosted.org/packages/4d/78/119878110660b2ad709888c8a1614fce7e2fab39080ab960656dc8605bf6/rfc8785-0.1.4-py3-none-any.whl`;
- `rfc8785/__init__.py` SHA-256
  `fa44927afd547caf7547247078bcf28863d1e69caf116d258c532b3f20ffd154`;
- `rfc8785/_impl.py` SHA-256
  `c25bc3a046528482d53bee3487b837f31dd9c05f33e8f13288c7aab320932cec`;
- proposed baseline lock, unchanged package-manager lock, and proposed
  installed-set digests in section 3.

These are design coordinates. A future Linux run must reproduce the complete
chain.

## 7. Cross-repository public read boundary

The canonical manifest is in public repository `samovers/OFARM`. OFARM2's
workflow token is limited to OFARM2, and the operator's comment credential is
not a source-reader credential. This transition adds no cross-repository
secret, GitHub App, PAT, deploy key, or other credential custody.

The trusted qualification job, independent publisher, and external verifier
each perform a fresh content-authenticated public GitHub REST traversal with no
`Authorization` header. Each uses `api.github.com`, a pinned API version and
media type, a fixed user agent, serial bounded GET requests, and no redirect,
raw-content, mirror, or cache fallback.

Each traversal verifies the repository ID and full name, accepted commit and
tree, path, mode, type, blob, size, decoded bytes, and raw SHA-256. It writes a
separate canonical non-secret record containing endpoint paths, status,
response/body digests, provider request IDs, API version, `Date`, `ETag`, and
rate-limit headers.

The source record enters the transition ticket. The publisher independently
fetches and binds its own record in the receipt. The external verifier repeats
the traversal and compares all three content tuples.

A rate-limit, transport, header, identity, object-chain, or digest failure is
terminal for that run. If OFARM ceases to be public, any new read credential
and its custody are a separate prerequisite.

## 8. Independent qualification

Before trusted handoff, one fresh policy-owned Linux x86_64 CPython 3.12.13
job must:

1. authenticate only merged prerequisite policy and the exact candidate lock;
2. download the exact wheel from the pinned HTTPS coordinate with a bounded
   downloader and no unreviewed host redirect;
3. verify wheel size and SHA-256 before use;
4. install only that wheel into a private temporary environment with no
   dependency resolution or candidate code execution;
5. run the collector from authenticated policy with the pinned system
   interpreter, isolated flags, and a scrubbed environment;
6. inspect files without importing candidate modules;
7. confine every path to the private root and reject links and nonregular
   files;
8. validate `METADATA`, `WHEEL`, `RECORD`, every hashed row and size, unhashed
   self/optional rows, unexpected files, and both module bytes; and
9. emit canonical output outside candidate-controlled paths.

The qualification report and base64-encoded wheel bytes pass through bounded
trusted job outputs. Trusted handoff rehashes them, verifies an exact schema
below the existing ticket-size ceiling, embeds them in the transition ticket,
and uploads that ticket last. Candidate jobs cannot receive or modify these
outputs.

The independent publisher decodes and hashes the wheel again, repeats safe
archive, metadata, `RECORD`, module, and inventory validation, and compares the
qualification report with its independently fetched canonical manifest.

If implementation cannot isolate the qualification interpreter, temporary
environment, output, or handoff from candidate code, work stops and splits the
dependency-installation change into a separate Delivery.

## 9. Grant projection and durable journal

The owner's original decision messages remain semantic authority. GitHub
comments are technical projections and provider records; they cannot create
human authority.

The delegated operator maintains one append-only journal outside every
candidate, runner, and worktree, under a single-writer lock. Each record has a
sequence number, previous-record digest, canonical body digest, UTC time, and
durable sync. A separately retained acknowledged tail detects truncation or
rollback.

The state sequence is:

```text
PREPARED
  -> APPROVED
  -> GRANT_PROJECTION_INTENT
  -> GRANT_PROJECTED
  -> SOURCE_AND_PUBLISHER_RESERVED
  -> ADMISSION_INTENT
  -> ADMISSION_RECONCILED
  -> SOURCE_BINDING_INTENT
  -> SOURCE_BOUND
  -> SOURCE_PASSED
  -> PUBLISHER_BINDING_INTENT
  -> PUBLISHER_BOUND
  -> SEALED
  -> ACCEPTED
  -> RETIRED
```

The immutable genesis fixes the prospective grant ID, unique admission marker,
campaign, consumer, format, policy closure, and journal location before
approval. The exact grant packet repeats that marker. The later human approval
reference is appended afterward.

Before every public write, the journal contains an exact intent record and
body digest. After the write, the operator reconciles the provider response and
appends its immutable ID and digest. A projected or bound state is not reached
until both records exist. An unknown response is reconciled by exact identity;
it is never retried as a fresh write.

Before creating each write intent, the journal adapter checks the acknowledged
prior state required for that write. A mismatch refuses before the provider
write. A public body may name only journal records whose sequence numbers and
digests already exist and are acknowledged when that body is constructed. The
intent then hashes the complete body; the body never contains the digest of the
intent that hashes it or of a future reconciliation record.

Missing, ambiguous, duplicated, broken, truncated, rolled-back, or lost state
is terminal. Provider comments mirror evidence; they do not replace the
journal. There is one operator and no journal reconstruction from GitHub.

`ADMISSION_INTENT` is durably appended and acknowledged before the only
admission-comment POST. It binds the grant and journal sequence, repository ID
and name, consumer pull request, exact `H/B/M`, review and policy identities,
workflow path and SHA, pinned operator account and credential class, target
endpoint and method, complete UTF-8 admission body, byte length, SHA-256,
unique grant/admission marker, final admission footer, a complete paginated
pre-write comment and relevant-run inventory digest, the provider-visible
source-run correlation rule, and the bounded reconciliation deadline. The
admission body carries the grant ID and a unique admission marker fixed by the
immutable journal genesis and exact grant packet before `ADMISSION_INTENT`.
The intent then hashes the complete body; the body does not contain the intent
record digest. Once that state exists, no restart path is allowed to POST the
admission comment again.

`ADMISSION_RECONCILED` is appended only after complete provider scans
authenticate both sides:

1. exactly one new comment outside the pre-write inventory, with the expected
   database and node IDs, repository and pull-request route, author account and
   association, exact body bytes and digest, `created_at == updated_at`, no edit
   or minimization, and matching REST and GraphQL representations; and
2. exactly one corresponding attempt-1 source run, with the expected
   repository, `issue_comment` event, workflow path, ref and SHA, triggering
   actor, pull request, policy, `H/B/M`, review digest, admission comment ID and
   body digest, and bounded creation interval.

Run-list timing or a display title alone is not correspondence. The trusted
gate emits one canonical JSON dispatch record, constructed only from validated
fields, in its completed authenticated gate-job log. The record binds
`GITHUB_RUN_ID`, attempt, admission comment ID, admission marker and body
digest, pull request, grant, `H/B/M`, review and policy digests. The gate passes
the same fields to the reusable source guard in that workflow run. The operator
reads the completed log by
exact run and gate-job IDs and hashes the log bytes before appending
`ADMISSION_RECONCILED`. That journal record binds the run and job IDs, dispatch
record and log digests, comment identities and body digest, complete-scan
digests, and reconciliation time. A provider-visible run name derived from the
grant and comment ID is only a locator for the complete scan, not authority.

After any response loss or process restart at `ADMISSION_INTENT`, the operator
enters reconciliation-only mode. It rereads complete comment and workflow-run
pagination and never issues another POST. One exact comment and one exact run
advance to `ADMISSION_RECONCILED`; zero until the bounded deadline, more than
one, or any mismatch is terminal and spends the grant. A comment without its
run, a run without its exact comment, a missing dispatch record, or an
incompletely paginated scan is also terminal. Provider success responses are
still reconciled by the same reads.

## 10. Dispatch and binding order

The grant packet pins the complete admission text and digest before it is
posted. The operator first appends `SOURCE_AND_PUBLISHER_RESERVED`, then the
exact `ADMISSION_INTENT`, and only then performs the one allowed POST. Both
one-use slots are therefore spent before the admission event can dispatch the
source or automatically create a publisher run.

Posting that one exact admission comment is the sole event allowed to dispatch
candidate execution. It uses a pinned user credential or separately approved
GitHub App whose event is proven to trigger the gate; `GITHUB_TOKEN` is not
accepted for this dispatch.

A cheap source guard starts first and waits within a bounded window. The
operator must first reach `ADMISSION_RECONCILED` with the exact admission
comment and corresponding source run. It then appends the exact source-binding
intent. Its complete body binds the grant; the existing
`SOURCE_AND_PUBLISHER_RESERVED` and `ADMISSION_RECONCILED` sequence numbers and
record digests; admission comment ID and digest; source run ID and attempt;
dispatch-record digest; and exact `H/B/M`. It does not name its own intent or
the future `SOURCE_BOUND` record. The operator posts the non-dispatching
`SOURCE_BINDING` comment once, reconciles its provider ID and exact bytes, and
reaches `SOURCE_BOUND` in the journal. Independently, the source guard begins
candidate execution only after authenticating the exact provider-visible
admission and source-binding records and every projected field.

The live operator may issue the sole POST only as the uninterrupted
continuation that created and synced `ADMISSION_INTENT`. A process that starts
with a tail already at or after `ADMISSION_INTENT` has no POST path and invokes
only reconciliation. This remains true when the earlier response was absent,
malformed, timed out, or reported failure. A restart before the POST therefore
finds zero comments, becomes terminal at the bounded deadline, and consumes the
already-reserved grant rather than attempting repair.

The grant projection and both binding comments contain no admission footer.
Their expected comment events may create cheap ignored gate/source-inspection
runs, but must never dispatch candidate work. Their exact run inventory and
cost belong in the future grant packet.

The operator journal adapter sees the acknowledged journal and checks required
prior state before each public write; its refusal prevents that write and its
downstream dispatch or binding. The source and publisher guards see
authenticated provider records and validate their exact projection fields
before candidate execution or artifact download. They independently rederive
provider identity fields from authenticated GitHub comments, runs, jobs, and
artifact metadata. A projected journal sequence or digest is opaque to those
guards except for required presence and canonical encoding. They do not read or
write the external journal, and an authentic provider projection is not proof
that the journal contains the named record. The external verifier sees both the
complete acknowledged journal and provider records. Before accepting a receipt,
it proves byte-for-byte agreement and refuses any mismatch, preventing
`ACCEPTED`, `RETIRED`, and use of the receipt in a final packet.

## 11. Ticket, publisher, receipt, and acceptance

The admitted executor produces the existing three provisional artifacts with
their ordinary exact inventories. Trusted handoff rechecks admission, grant,
source binding, revocation, expiry, policy, qualification outputs, and
provisional inventory. It uploads the transition ticket last.

The automatic default-branch publisher initially reads only bounded provider
metadata. The operator verifies source success and ticket-last inventory,
appends `SOURCE_PASSED`, observes the exact publisher run and ticket identity,
and constructs the complete publisher-binding body. That body binds the grant;
the existing `SOURCE_BOUND` and `SOURCE_PASSED` sequence numbers and record
digests; exact source and publisher run identities and attempts; and exact
ticket ID and provider digest. It does not name its own intent or the future
`PUBLISHER_BOUND` record. The operator appends `PUBLISHER_BINDING_INTENT`, then
may post the non-dispatching `PUBLISHER_BINDING` comment once.

After reconciling that comment, the journal reaches `PUBLISHER_BOUND`.
Independently, the publisher may download nothing until it authenticates the
exact provider-visible `PUBLISHER_BINDING` record and all projected fields. It
then downloads the ticket by exact ID, verifies the provider digest, safely
extracts it, and downloads the remaining provisional artifacts by exact ID.
The provider record does not prove that the external journal reached
`PUBLISHER_BOUND`; the external verifier proves that agreement later.

Trusted policy independently derives the candidate tuple and repeats every
existing substantive, platform, native, source-binding, safe-extraction, and
inventory check. It uploads the same five established evidence artifacts.

The transition receipt binds:

- prerequisite policy and exact grant;
- provider records and their projected journal references;
- consumer `H/B/M`, review, and admission;
- source and publisher runs, both attempt 1;
- ticket ID and digest;
- all source artifact IDs and digests;
- all five published artifact IDs and digests; and
- the exact canonical, lock, wheel, and installed-set tuple.

The receipt is uploaded last. A fresh external verifier receives expected
policy and grant out of band, rereads original human decisions, verifies the
journal, provider state, bytes, ticket, artifacts, validators, receipt,
absence of extra attempts, revocation, expiry, and sunset, and repeats the
public OFARM traversal. It never selects policy from the receipt.

Only an external `ACCEPTED` then `RETIRED` journal tail lets the later #459
final packet cite the transition receipt.

## 12. Replay, drift, revocation, and failure

- One source and one publisher run are allowed, both attempt 1.
- `latest successful`, attempt 2, duplicate projection, duplicate binding,
  duplicate use, or a foreign consumer refuses.
- Grant-specific concurrency serializes guards but is not authority.
- Edited, deleted, minimized, missing, or foreign provider records refuse.
- Force-push, close/reopen, head/base/test-merge change, review or admission
  change, workflow or policy change, or main advance after freeze refuses.
- Ordinary baseline revocation remains a veto. The transition adds a distinct
  exact-grant revocation.
- Bounded scans must prove complete pagination. A pagination gap refuses.
- The grant lasts at most 24 hours. The campaign has a fixed sunset no later
  than seven days after activation, with no grace period or renewal.
- Consumption, failure, revocation, expiry, or sunset makes the campaign inert.
  Historical audit mode can inspect but never authorize another use.

The grant is spent when `SOURCE_AND_PUBLISHER_RESERVED` is durably appended,
whether or not a later POST or run succeeds.

Source failure, publisher failure, cancellation, timeout, quota refusal,
ambiguous provider response, partial publication, or verification failure is
terminal. Preserve provider records, partial artifacts, and the journal for
diagnosis. Do not repair in place, rerun, use partial credit, or fall back to
merge-first. A later attempt needs a new reviewed policy and grant decision.

## 13. Ordinary-path preservation

Implementation must prove all of the following:

1. The current 49-pin/50-package fixture without a grant produces the same
   ordinary ticket, five established artifacts, and ordinary receipt.
2. Main-push publication remains unchanged.
3. Ordinary pull-request admission remains unchanged.
4. Candidate files, branch names, PR text, artifact contents, and environment
   variables cannot select transition mode.
5. Transition code cannot mint an ordinary receipt for a changed lock.
6. PR #456 and every foreign PR are refused as transition consumers.
7. Retired historical grants cannot activate this campaign.

## 14. Required hostile tests

The implementation test matrix drives the actual production resolver, journal
adapter, guards, publisher, and external verifier with provider-shaped inputs.
It asserts the earliest intended refusal and absence of downstream effects.
The invariant-linked production cases are:

- **EP-N-001:** candidate fields, a standing technical comment, and a receipt
  each attempt to select the grant or expected tuple; trusted resolution stays
  ordinary or refuses before reservation.
- **EP-N-002:** independently mutate each canonical, wheel, module, lock, and
  installed-set member at qualification, publication, and verification; the
  earliest production validator refuses the changed member.
- **EP-N-003:** give the production journal adapter a tail without acknowledged
  `SOURCE_AND_PUBLISHER_RESERVED`; it creates no `ADMISSION_INTENT`, makes no
  admission POST, and dispatches no source run. Separately give the source guard
  a source-binding comment whose reservation sequence or digest is absent or
  not canonically encoded; it executes no candidate code. Finally provide
  authentic, internally consistent provider records with a well-formed
  reservation reference that is absent from or different in the journal; the
  external verifier appends no `ACCEPTED` record.
- **EP-N-004:** persist the exact admission comment but lose the POST response,
  restart the real operator at `ADMISSION_INTENT`, and expose the corresponding
  provider-shaped source run and dispatch record. Reconciliation appends one
  `ADMISSION_RECONCILED`, performs no second POST or dispatch, and rejects zero,
  duplicate, wrong-marker, wrong-body, wrong-comment, wrong-run,
  missing-dispatch-record, or incomplete-pagination variants as terminal.
- **EP-N-005:** give the journal adapter a tail other than acknowledged
  `ADMISSION_RECONCILED`; it creates no `SOURCE_BINDING_INTENT` and makes no
  `SOURCE_BINDING` write. Give the source guard a binding whose projected
  journal sequence or digest is missing or malformed, or whose admission,
  comment body, marker, run, dispatch, or `H/B/M` field conflicts with the
  independently reread GitHub comment, run, or gate-job record; it waits only
  within its bound and executes no candidate code. Then provide authentic,
  internally consistent provider records with well-formed projections that
  disagree with `ADMISSION_RECONCILED` or `SOURCE_BOUND` in the journal; the
  external verifier appends no `ACCEPTED` record.
- **EP-N-006:** give the journal adapter a tail other than acknowledged
  `SOURCE_PASSED`; it creates no `PUBLISHER_BINDING_INTENT` and makes no
  `PUBLISHER_BINDING` write. Give the publisher a binding whose projected
  journal sequence or digest is missing or malformed, or whose source run,
  publisher run, attempt, ticket ID, or provider digest conflicts with
  independently reread GitHub run or artifact metadata; it downloads neither
  the ticket nor provisional artifacts. Then provide authentic, internally
  consistent provider records with well-formed projections that disagree with
  `SOURCE_PASSED` or `PUBLISHER_BOUND` in the journal; the external verifier
  appends no `ACCEPTED` record.
- **EP-N-007:** expose a duplicate admission event, second source or publisher
  run, attempt 2, or concurrency race. The relevant production gate refuses and
  the campaign becomes terminal; a second admission comment cannot rely on the
  shared `ofarm-pr-<PR>` concurrency group as a one-use lock.
- **EP-N-008:** provide a self-selecting, early, missing, duplicate, or
  partial-publication transition receipt. The external verifier appends no
  `ACCEPTED` record.
- **EP-N-009:** introduce policy or lifecycle drift, revocation, expiry,
  sunset, response ambiguity, or partial failure at every applicable boundary;
  the earliest production gate refuses with no retry or partial credit.
- **EP-N-010:** run the unchanged ordinary no-grant fixture byte for byte, then
  present the transition tuple from PR #456 and another foreign consumer. The
  ordinary result is unchanged and both foreign transition requests refuse.

Additional coverage must refuse, for the intended reason and before authority
is created:

- wrong repository, PR, `H/B/M`, review, admission, policy, workflow, lock,
  installed set, canonical manifest, wheel, module bytes, or artifact tuple;
- any candidate-supplied expected value;
- missing or altered qualification output;
- candidate code, interpreter, environment, or path influencing qualification;
- unsafe archive paths, links, special files, duplicates, collisions, or size
  excess;
- a credential, raw URL, redirect, mirror, or cache in the public OFARM read;
- missing public-read request IDs, headers, response digests, or independent
  source/publisher/verifier traversals;
- missing or broken journal records, tail mismatch, second writer, provider
  projections that disagree with the journal, or reconstruction from comments;
- technical comments dispatching candidate work;
- candidate execution before exact provider-visible admission and source
  binding;
- ticket or artifact download before exact provider-visible publisher binding;
- second source or publisher run, attempt 2, concurrency race, or replay;
- policy drift, lifecycle drift, revocation, expiry, or sunset;
- partial or failed publication presented as accepted;
- a receipt selecting its own expected policy; and
- any attempt by PR #456 to use the transition.

Every refusal must occur at the earliest gate that can observe the evidence. A
bad journal predecessor refuses at the operator adapter before the public
write. A bad provider projection refuses at the source guard or publisher
before candidate execution or artifact download. An authentic provider record
whose projection disagrees with the external journal refuses at the external
verifier before `ACCEPTED`. A generic later failure is insufficient.

## 15. Delivery sequence under the current protocol

1. Open a separate publication-custody Delivery and design-only draft for this
   RFC.
2. Complete public design review and a separate semantic design decision.
3. Implement the prerequisite with no active grant and with consumer number
   461 pinned.
4. Pass cheap tests, exact-head review, ordinary admission, both baselines,
   strict equivalence, platform and native evidence, ordinary independent
   publication, external receipt verification, final recheck, and final packet
   for the prerequisite itself.
5. Obtain separate exact-head merge authority and merge the prerequisite.
6. Under separate #459 implementation authority, update PR #461 onto that
   exact main with only the dependency-policy implementation.
7. Freeze PR #461's final `H/B/M`, review it, and prepare one exact grant
   packet with a pre-existing verified journal genesis.
8. Obtain the owner's later exact grant, execute one source and one publisher,
   externally verify and retire the receipt, and complete #459's final packet.
9. Obtain separate #459 merge authority.
10. After #459 merges, refresh PR #456 and run its own ordinary admission,
    evidence, publication, receipt, final packet, and merge decision.

There is no merge-order circle if the work remains split this way. The
publication prerequisite pins stable consumer number 461; the later grant
pins the provider coordinates that cannot exist before the prerequisite
merges.

If implementation requires PR #461's final future head inside the merged
prerequisite, work stops. Merge-first is outside this design and requires a
separate versioned governance amendment.

## 16. Ownership

- The task owner retains semantic design approval, grant, acceptance, and
  merge decisions.
- The repository owner controls repository administration and public state.
- The CI/publication maintainer owns this prerequisite Delivery and policy
  implementation.
- One pinned operator translates an exact human grant, keeps the journal, and
  performs only approved technical writes.
- Trusted source/handoff code owns candidate binding and the ticket.
- The independent publisher owns established artifact and receipt custody.
- A fresh external verifier owns acceptance and retirement.
- PR #461 owns the later dependency-policy implementation.
- PR #456 owns only downstream Event Ingress work.

Repository standing is not semantic approval. If OFARM public access is lost,
credential creation and custody belong to a separate prerequisite.

## 17. Completion evidence

The prerequisite itself is complete only with ordinary current-protocol
evidence for its exact reviewed head: issue and PR, review and admission, both
baselines, equivalence, platform/native results, ticket-last handoff,
independent publication, receipt, external verification, final recheck, final
packet, and later merge authority.

The later one-use transition record must additionally contain:

- prerequisite merged commit, tree, workflow, and policy closure;
- original design, implementation, and exact-grant decisions;
- grant projection, admission, source/publisher binding, and revocation records;
- journal genesis, acknowledged tails, and final `RETIRED` hash;
- consumer `H/B/M`, review, and admission identities;
- source and publisher attempt-1 run inventories;
- ticket-last artifact identity;
- every provisional and published artifact ID and digest;
- source, publisher, and external public OFARM read records;
- canonical manifest, wheel, locks, installed sets, and qualification records;
- transition receipt and successful publisher identity;
- fresh external live-verification report;
- proof of no second attempt or foreign consumer; and
- the exact future PR #461 implementation final packet.

PR #456's later completion record must prove ordinary post-adoption policy and
must not cite the retired transition.

## 18. Future-bound facts

Known design inputs are the accepted #459 design, current protocol and
publisher behavior, canonical tuple, lock and installed-set digests, and the
stable consumer number 461.

Future-only facts include this prerequisite's eventual implementation and
merged policy identity, PR #461's future implementation `H/B/M`, operator and
grant IDs, journal location and genesis, timestamps, admission and review IDs,
source/publisher runs, ticket and artifact IDs, receipt, and external
verification. Each later authorized stage binds the facts it creates. This RFC
does not invent them.

## 19. Design acceptance and later decisions

Opening this design draft proposes this prerequisite for review. It does not
select a prerequisite or implementation route and creates no implementation or
grant authority. After public review, a separate semantic decision must accept,
reject, or revise this RFC. Implementation then needs its own plan, review,
limits, and owner decision. A future grant, hosted evidence, publication,
acceptance, ready transition, and merge are all separate decisions.

Waiting changes no authority. The current publisher continues to refuse the
50-pin/51-package candidate, PR #461 remains design-only, and PR #456 remains
blocked on the trusted dependency prerequisite.
