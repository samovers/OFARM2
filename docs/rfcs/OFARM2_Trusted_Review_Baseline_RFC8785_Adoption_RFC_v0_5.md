# OFARM2 trusted review-baseline rfc8785 adoption RFC v0.5

Status: process-history-corrected Phase A design prepared locally after the
exact v0.4 bytes passed the mandatory local package-contract check, were
committed and pushed as branch record
`e4e2f7782800e0b7faaa90e2551b20adeee2ff71`, and then stopped before any
replacement draft opened. Pull request #460 is closed unmerged; its closing
gate run `47520435514` failed at startup under GitHub's then-applicable public-
repository default, and the later path-scoped Actions policy is a separate
control-plane prerequisite with no transferred review or acceptance evidence.
At preparation time on 5 December 2026, this v0.5 had not been committed or
published. Until a later, separately authorized recovery publishes these exact
reviewed bytes, it does not replace v0.1, the preserved local v0.2, the
preserved checked local v0.3 or the committed v0.4 branch record. Such an exact
publication would supersede only the prior design record; it would not select
a dependency-adoption route or transfer semantic authority or evidence. No
dependency adoption, protocol exception, publisher-policy change, runtime
packaging change, hosted execution, spend, ready transition, merge, repair,
retry or recovery is authorized by this document.

## 1. Capability and problem

This RFC designs the dependency-policy work needed for a possible future
adoption of the exact `rfc8785==0.1.4` wheel into OFARM2's trusted review
baseline.

Draft [#456](https://github.com/samovers/OFARM2/pull/456) consumes that package.
The current executor can run an admitted pull-request test merge and install
the dependency locks from that merge. The independent publisher instead
derives the permitted dependency lock and installed set from its trusted
default-branch policy checkout. The proposed candidate has 50 baseline pins
and 51 installed distributions including `pip`; current trusted policy has 49
and 50. The admitted executor can therefore produce substantive provisional
candidate evidence, but the current publisher cannot authenticate it as the
established dependency environment or issue an authoritative receipt.

A lock-only pull request does not close that publication gap. This design
records the exact gap and the prerequisite boundaries without treating a later
main-branch run as retroactive pre-merge authority.

After the formal review, [#458](https://github.com/samovers/OFARM2/pull/458)
merged and regenerated the tracked baseline test inventory. It did not change
the dependency locks, package checker, conformance and publication workflows,
publisher policy, Delivery Protocol or retired transition precedent used by
this design. The earlier #456 execution merge is historical. As of 5 December
2026, #456 is open and draft at head
`93d5e334336633f527bccfd9824d55023d799a98`, tree
`b99ec9c49a6064e6d7dcceff03df8b9c137c3d69`, against base
`fdc07e9fbd484c0e8dfd47fca57cd8aec4167493`, and GitHub reports the clean
test merge `20c2facaac4b38bdb0592f283dcb6377fa851c84`. Its generated-inventory
conflict is resolved. That consumer-side repair does not resolve the trusted
dependency-policy or publication prerequisite designed here. The live head,
base and provider test merge must be re-read before any later public effect;
no former execution coordinate or 5,817-entry inventory is current admission
evidence.

## 2. Primary trust boundary

The primary trust boundary is the **trusted CI/conformance
verification-environment dependency policy**.

This corrected Phase A draft changes design text only. A later, separately
approved implementation in this Delivery may change the qualified baseline
lock, its exact contract, a local dependency qualifier and hostile tests,
mechanically regenerated test inventory, and factual dependency-baseline
documentation. That implementation is not authorized now.

The boundary excludes:

- Delivery Protocol ordering and evidence-sufficiency authority;
- independent publisher policy, workflow selection and receipt custody;
- Event Ingress meaning and #456/#458 implementation;
- application runtime dependency packaging and production installation;
- database, tenant, audit, key and deployment authority.

If progress requires a change in an excluded boundary, work stops before that
edit and the prerequisite is proposed as a separate Delivery.

## 3. Risk classification and protected assets

This is high-risk Phase A because the dependency environment produces
conformance evidence used for acceptance.

Protected assets are:

- the exact dependency environment used by both complete baselines;
- independent validation by trusted default-branch publisher policy;
- the binding among the policy revision, candidate execution tree, raw locks,
  exact installed set, source artifacts and publication receipt;
- the rule that candidate content cannot define the policy used to validate
  itself;
- the Delivery Protocol ordering that requires applicable publication and
  receipt gates before the final packet and native merge.

The main risks are circular trust and an evidence gap hidden by a successful
candidate run. Candidate execution is useful evidence, but it remains
provisional until a separately authorized publisher path validates it. A human
merge decision does not waive a standing mechanical gate.

## 4. Authority map

- The task owner may approve in-boundary dependency-policy implementation and
  may later authorize exact-head native merge only after every then-applicable
  gate is valid.
- The task owner may separately decide whether to sponsor a distinct
  workflow-governance or evidence-publication prerequisite. No decision in
  Delivery #459 waives an existing publication or receipt gate.
- The workflow-governance owner owns changes to Delivery Protocol ordering and
  evidence sufficiency.
- The independent publication owner owns changes to candidate-policy
  recognition, artifact custody, publication and receipt semantics.
- The named draft and this RFC own Phase A dependency-policy design only.
- Independent reviewers own demonstrated design and implementation Blockers.
- Trusted default-branch admission and publication code own mechanical
  verification, not human approval.
- GitHub owns provider state and native merge transition.
- The CI/conformance owner may implement only a later approved in-boundary
  dependency-policy slice.
- Runtime, database, tenant, key, audit and deployment authorities retain their
  existing owners.

In this RFC, **owner decision record** means the complete decision card and the
owner's later reply retained in the order required by the Delivery Protocol.
A summary or substitute approval is not authority.
Copies or summaries of a decision never replace the owner's later reply in
the retained owner decision record.

## 5. Trusted and untrusted inputs

Trusted inputs for a later delivery are the authenticated default-branch
policy revision, exact reviewed head, live base and test merge, pinned lock
bytes, wheel bytes after exact digest verification, the accepted canonical
manifest, repository-owned schemas and validators, and provider records
independently re-read through the trusted path.

Untrusted inputs include candidate pull-request content, downloaded artifacts
before exact identity and digest validation, package metadata before binding
to wheel bytes, issue or review prose as machine evidence, local qualification
on a different platform, and any receipt field without independent provider
and artifact validation.

This RFC does not claim to contain compromise of GitHub's identity provider,
repository-owner credentials, the configured runner image, PyPI, or SHA-256.
It must not weaken existing controls for those risks.

### 5.1 State and ordering model

The state machine is fail-closed:

```text
LOCAL_CORRECTED_DESIGN
  -- separately authorized recovery of exact reviewed bytes
                                            -> PUBLIC_CORRECTED_PHASE_A
  -- no authority / changed bytes / changed live fact
                                            -> STOPPED

PUBLIC_CORRECTED_PHASE_A
  -- expected checks + exact-head zero-Blocker formal review
                                            -> PREREQUISITE_DECISION_PENDING
  -- check failure / Blocker / scope drift / unexpected execution
                                            -> STOPPED

PREREQUISITE_DECISION_PENDING
  -- no owner reply -----------------------> WAITING
  -- sponsor pre-merge publisher transition
                                            -> SEPARATE_PUBLICATION_DELIVERY_REQUIRED
  -- sponsor merge-order change -----------> SEPARATE_GOVERNANCE_DELIVERY_REQUIRED
  -- treat #459 as its own waiver ---------> STOPPED

SEPARATE_PUBLICATION_DELIVERY_REQUIRED
  -- accepted, merged, still-effective authority directly re-read
                                            -> ACCEPTED_EFFECTIVE_PREREQUISITE_VERIFIED
  -- absent/failed/retired transition -----> WAITING

SEPARATE_GOVERNANCE_DELIVERY_REQUIRED
  -- accepted, merged, still-effective authority directly re-read
                                            -> ACCEPTED_EFFECTIVE_PREREQUISITE_VERIFIED
  -- absent/failed amendment --------------> WAITING

ACCEPTED_EFFECTIVE_PREREQUISITE_VERIFIED
  -- exact authority and consumer bound ---> NEW_459_IMPLEMENTATION_DECISION_REQUIRED
  -- expired/revoked/mismatched authority --> STOPPED

NEW_459_IMPLEMENTATION_DECISION_REQUIRED
  -- later exact in-boundary authority ----> IMPLEMENTING
  -- no authority / boundary expansion ---> STOPPED

IMPLEMENTING
  -- cheap checks + exact-head review + admission
                                            -> CANDIDATE_EXECUTION
  -- failure / changed head / Blocker ------> STOPPED

CANDIDATE_EXECUTION
  -- full conformance + native lanes + ticket
                                            -> PROVISIONAL_EVIDENCE_COMPLETE
  -- failure / drift / missing artifact ----> STOPPED

PROVISIONAL_EVIDENCE_COMPLETE
  -- applicable independent publication and receipt succeed
                                            -> AUTHORITATIVE_EVIDENCE_COMPLETE
  -- current main publisher sees changed lock
                                            -> PUBLICATION_GAP_CONFIRMED

AUTHORITATIVE_EVIDENCE_COMPLETE
  -- final scope/evidence/excellence recheck
                                            -> FINAL_SCOPE_EVIDENCE_AND_EXCELLENCE_RECHECK
  -- changed main/head/scope/finding/gate --> STOPPED

FINAL_SCOPE_EVIDENCE_AND_EXCELLENCE_RECHECK
  -- all applicable gates and scope valid -> READY_FOR_USER_FINAL_REVIEW
  -- missing receipt / changed fact -------> STOPPED

READY_FOR_USER_FINAL_REVIEW
  -- complete exact-head packet presented -> AI_YIELDS_WITH_EXACT_HEAD_PACKET

AI_YIELDS_WITH_EXACT_HEAD_PACKET
  -- later exact owner authorization ------> USER_AUTHORIZED_EXACT_HEAD_MERGE
  -- no reply / different reply -----------> WAITING

USER_AUTHORIZED_EXACT_HEAD_MERGE
  -- packet and later reply retrieved -----> AI_RECHECKS_HEAD_STATE_GATES_AND_CANCELLATION

AI_RECHECKS_HEAD_STATE_GATES_AND_CANCELLATION
  -- every gate valid, expected head exact -> EXPECTED_HEAD_NATIVE_MERGE
  -- changed head/state/gate/scope/reply ---> STOPPED

EXPECTED_HEAD_NATIVE_MERGE
  -- native merge accepted, result re-read -> MERGED_STATE_VERIFIED
  -- native rejection ---------------------> STOPPED

MERGED_STATE_VERIFIED
  -- merge and required records complete --> DELIVERY_CLOSURE_ELIGIBLE

PUBLICATION_GAP_CONFIRMED,
SEPARATE_PUBLICATION_DELIVERY_REQUIRED,
SEPARATE_GOVERNANCE_DELIVERY_REQUIRED,
STOPPED
  -- no retry, repair, merge, revert or continuation without new authority
```

Under the current Delivery Protocol there is no transition from
`PROVISIONAL_EVIDENCE_COMPLETE` to a final packet while publication or receipt
is absent. If a future accepted protocol amendment changes that order, its
exact states and limits control; this RFC does not pre-authorize or invent
them.

### 5.2 Protected-output custody model

| Protected item | Custodian and binding | Fail-closed rule |
| --- | --- | --- |
| Trusted policy revision | GitHub/Git default-branch commit, workflow SHA and independently verified tree | Candidate content cannot choose or rewrite the policy coordinate used to validate itself. |
| Canonical dependency requirement | Accepted OFARM merge, exact manifest Git blob, required version and module digests | A different manifest, version, module digest or unaccepted source stops qualification. |
| Wheel bytes | Untrusted until filename, length, SHA-256, metadata, tag and installed module bytes match the qualification record and canonical manifest | Any byte, metadata, tag or implementation mismatch refuses qualification. |
| Candidate baseline evidence | Producer runs the authenticated test merge and creates provisional archives bound to source run, attempt, merge commit and artifact identity | Producer success is substantive but never authoritative by itself. |
| Publication ticket | Trusted handoff rechecks admission, seals exact provisional artifact IDs/digests and source identity, then uploads the ticket last | Missing, ambiguous, unexpected or re-run identity refuses publication. |
| Authoritative artifacts | Independent publisher downloads exact IDs, verifies archive digests and validates content under trusted policy | Current main policy cannot authenticate an installed set that differs from its own locks. |
| Final receipt | Independent publisher binds admission, source/publisher workflows and exact artifact IDs/digests; external verification re-reads provider state and bytes | Receipt text alone does not establish package, tree or human authority. |
| Human decision and merge authority | Original complete decision card and owner's later reply, each directly retrievable in required order | A later reply authorizes merge only after standing gates; it is not a waiver. |

## 6. Canonical dependency and wheel evidence

Canonical OFARM pull request
[#49](https://github.com/samovers/OFARM/pull/49) merged on 20 November 2026
at 11:39:03 UTC. Its accepted head is
`2c4cfb56a3853bb01224dcdff8777a695123ace3` and its merge commit is
`2f3187f7b33770dfde677477e79cb8202843edb5`, with accepted tree
`8b8cefdb87c01cea5a407c1dc63b2aa9e441dd81`.

The accepted
[dependency manifest](https://github.com/samovers/OFARM/blob/2f3187f7b33770dfde677477e79cb8202843edb5/03_machine_contracts/drafts_non_default/event_ingress_classification_proof/dependency-manifest.json)
has Git blob `53582c698ef3cf97451b70ba083d616aecdc528f`, raw SHA-256
`d706a5ff9ef705daef152b5f5b294fe5b1ffbf4fc42ec0e63424154fdf35a3ed`
and size 1,026 bytes. At current #456 head
`93d5e334336633f527bccfd9824d55023d799a98`, the extracted non-default
[manifest](https://github.com/samovers/OFARM2/blob/93d5e334336633f527bccfd9824d55023d799a98/contracts/drafts_reference/event_ingress_classification_proof/dependency-manifest.json)
has the same Git blob and size. It requires:

- distribution version `rfc8785==0.1.4`;
- `rfc8785/__init__.py` SHA-256
  `fa44927afd547caf7547247078bcf28863d1e69caf116d258c532b3f20ffd154`;
- `rfc8785/_impl.py` SHA-256
  `c25bc3a046528482d53bee3487b837f31dd9c05f33e8f13288c7aab320932cec`.

Canonical acceptance is therefore no longer pending. It remains a hard
precondition: later work must re-read the accepted commit and stop if its
manifest, the #456 extraction, or any required digest disagrees.

A local source audit found all 17 declared canonical source files byte-identical
to the #456 extraction. The refreshed head retains manifest blob
`53582c698ef3cf97451b70ba083d616aecdc528f`,
[consumer qualifier](https://github.com/samovers/OFARM2/blob/93d5e334336633f527bccfd9824d55023d799a98/kernel/_submission_event_checker.py#L25-L69)
blob `313f9f716f889a8e23a8b1817c166035841dcc0a`,
[adapter](https://github.com/samovers/OFARM2/blob/93d5e334336633f527bccfd9824d55023d799a98/kernel/_submission_event_admission.py#L229-L299)
blob `c775eb9e917cb0c9864ad8a7ad101e7dbd8ae284`, and candidate baseline-lock
blob `f4594a6ae25d99fb36dd94ee1fbb1f1986392908`. The private Event Ingress
adapter calls the qualified package during admission and original-result
readback. Local CPython 3.12.13 probes observed a conditional pass with the
qualified package and fail-closed dependency errors when it was absent. These
local observations supply limited consumer evidence for the review environment;
they do not prove production image contents or authorize the consumer for
deployment.

The candidate wheel selected by the proposed lock is
`rfc8785-0.1.4-py3-none-any.whl`, 9,240 bytes, at the
[PyPI file coordinate](https://files.pythonhosted.org/packages/4d/78/119878110660b2ad709888c8a1614fce7e2fab39080ab960656dc8605bf6/rfc8785-0.1.4-py3-none-any.whl),
with SHA-256
`520d690b448ecf0703691c76e1a34a24ddcd4fc5bc41d589cb7c58ec651bcd48`.
Its observed metadata names `rfc8785` version `0.1.4`, tag `py3-none-any`,
`Requires-Python >=3.8`, and no non-extra runtime dependency.

The module digests above were observed from those wheel bytes in a local
Darwin arm64 CPython 3.14.5 qualification. That observation is useful design
evidence, but it is not an authoritative Linux baseline result and the formal
reviewer did not independently verify the wheel bytes or installed sets. A
later implementation must prove, in the pinned Linux x86_64 CPython 3.12.13
environment, this complete chain:

```text
accepted canonical manifest commit and blob
  -> required distribution version and both module digests
  -> exact wheel filename, length and SHA-256
  -> embedded metadata, RECORD paths and installed module bytes
  -> exact proposed lock bytes and raw lock digest
  -> exact 51-entry installed array and canonical installed-set digest
```

Any disagreement stops before baseline or publication credit.

The proposed lock line is:

```text
rfc8785==0.1.4 \
    --hash=sha256:520d690b448ecf0703691c76e1a34a24ddcd4fc5bc41d589cb7c58ec651bcd48
```

| Evidence | Current trusted policy | Proposed future policy |
| --- | --- | --- |
| Baseline pins | 49 | 50 |
| Baseline lock raw SHA-256 | `c634822a164f456a5d0e1280d2b47d737bc3a6629f67cd47ac7543670ae2f3f7` | `8593b897470c797ae6029420d2c86843dc50a9ff4d6cb8a505fb3791114fff74` |
| Package-manager lock raw SHA-256 | `549d9ca34c7e72097b0e135cb11039cf7a9a560dd4d9159ef6626d9fb4ad8679` | unchanged |
| Installed distributions including `pip==26.1` | 50 | 51 |
| Canonical installed-set SHA-256 | `43b758b3f385c4f366e64407f299977d0bfb3861fb7b6ca2ac5841b90f4dc341` | `2e5ad948974eed282b0f8b640b67f3888779438a911021acce6c28daa739b984` |

These are local design coordinates, not adopted-policy evidence. Exact Linux
qualification and authenticated publication remain required.

The lock and installed-set comparison remains current at trusted policy
[`fdc07e9fbd484c0e8dfd47fca57cd8aec4167493`](https://github.com/samovers/OFARM2/commit/fdc07e9fbd484c0e8dfd47fca57cd8aec4167493),
tree `0c11ad9176123f1ea0875bad0676a755ac898243`, because the baseline,
package-manager and tools locks and the package checker are byte-identical to
the prior policy. The conformance, gate, publication and review-opening
workflows, publisher policy, admission policy, baseline runner, Delivery
Protocol and retired CI-transition RFC are also byte-identical.

The earlier executed comparison is historical. It was bound to trusted policy
`dd791229cce4888366c332a334df71e1e856dd41`, #456 candidate head
`3f9cbff4ef4d18c4d448f9e449bd341bf4301020`, authenticated test merge
`4d6edfa9b3841a4a82739596c9ca2a0be9b266bb` and execution tree
`75b8f0f5e600caf952d4ac53dc2c607c400830ac`. It cannot be used as current
admission, baseline, publication or receipt evidence.

The #458 merge advanced the tracked inventory from Git blob
`6377a1c3d95d16716f39c99b59b8d0fd1a636826`, raw SHA-256
`b6a7f6ed9af08192431cc2298fc41c40ca4b987115e6fff2a37d60481e9ec49b`,
5,817 entries and entries digest
`f5b0f9cd8fbdea9a2051b69adcbe75c95962242255bee3c881075dc6d17d4eec`
to Git blob `2d4ab3de679be5b6683fc9de777b0932a42f2228`, raw SHA-256
`8b58b2f503758844eb515a88feafdfe1eaebbb055c749ccf6e22474c29aeb49a`,
5,871 entries and entries digest
`681b83b675cc9da2c1ac1b8a4981d0c757f67ea876c984a0fa97d9cb7b3299e9`.
The 54 added entries belong to #458's separate capture-normalization boundary.

The shared ancestor inventory had 5,817 entries; current `main` has 5,871; the
former #456 head had 5,913; and current #456 integration head
`93d5e334336633f527bccfd9824d55023d799a98` has 5,967. The current #456
inventory has Git blob `1693a3f8b09eb7a0791513dacda5131e2b9f4d1b`, raw SHA-256
`9c83e09aad481a27a8521dab720b6ba3f60b5f70034737e8c904f2086d576ade`
and entries digest
`b4b3584a00d7ebcb0ab0dc6f9b587cadcb45da94e3ab477ecb5b69973b65a695`.
Local regeneration and collection reproduced those 5,967 entries. That is
consumer-side collection evidence, not hosted admission or full-suite
evidence. A future #459 dependency-policy implementation must create and
authenticate its own exact reviewed head, current base, test merge and
inventory, and reproduce the entire lock, wheel and installed-set comparison.
None of the historical coordinates or digests can be carried forward by
assertion.

## 7. Candidate execution and independent publication

The [conformance workflow](../../.github/workflows/conformance.yml) first uses
trusted default-branch admission code to bind the live pull request, reviewed
head, base and GitHub test merge. It then checks out that authenticated test
merge and installs the candidate package-manager and baseline locks with
hashes, binary-only packages and no dependency resolution.

The [baseline runner](../../conformance/run_review_baseline.py) records the raw
candidate lock digests, exact sorted installed array and canonical digest,
missing/mismatched and unexpected distributions, and `pip check`. Two complete
baselines, strict equivalence, platform evidence and both native lanes can
therefore test the proposed dependency environment before merge.

After those lanes succeed, trusted handoff code rechecks admission, seals the
exact provisional artifact IDs/digests and source coordinates, and uploads an
immutable publication ticket last. The archives and ticket remain
**provisional**.

The [publication policy](../../conformance/evidence_publication_policy.py)
executes independently from trusted default-branch policy. It reconstructs the
permitted raw lock digests and exact installed set from that checkout. Current
main policy expects 49 baseline pins and 50 installed distributions including
`pip`; candidate evidence reports 50 and 51. That mismatch is the remaining
publication gap. The current publisher correctly refuses established
artifacts and an authoritative receipt.

If `main`, the reviewed head, admission comment, test merge, source run,
workflow policy coordinate or publication ticket changes before publication
starts, stop. A later main advance must not be silently substituted for the
policy coordinate reviewed for the source run. If the publisher's trusted
policy SHA no longer equals the source policy coordinate, the publisher flow
must stop before a valid receipt. Current code checks equality during source
admission for non-lifecycle sources and during receipt binding for every
source. Old provisional artifacts cannot be rerun or credited under the new
policy.

## 8. Required pre-merge candidate evidence

A later implementation must not skip the useful evidence that the current
executor can produce. Before any final scope recheck or packet, it must show:

1. in-boundary implementation authority for one exact dependency-policy pull
   request after a separate prerequisite is accepted and effective;
2. permitted cheap checks on the exact head, including the repository package
   contract check in its intended environment;
3. exact-head formal review with zero unresolved Blockers;
4. a fresh authenticated admission that binds head, base, test merge, trusted
   policy, review body and provider identity;
5. two complete clean candidate baselines in the pinned Linux x86_64 CPython
   3.12.13 environment with exact raw lock and installed-set results;
6. strict equivalence, platform evidence and both native verifier lanes;
7. a handoff ticket uploaded last that seals all provisional artifact
   identities and digests;
8. an explicit label on every candidate archive, ticket and report that it is
   provisional until independent publication and receipt succeed.

A successful candidate run does not by itself adopt the package. Conversely,
the current publisher refusal does not erase the substantive provisional test
results. The final packet must identify both what passed and the exact
publication/receipt gap. Under current protocol, it cannot become merge-ready
while that gap remains.

## 9. Separate prerequisites; no in-Delivery waiver

### 9.1 Pre-merge publication transition

The current-protocol-compatible shape is a separate evidence-publication
Delivery that creates bounded recognition of the exact unmerged dependency
policy. It crosses publication custody and must have its own authority map,
exact consumer, policy/source authentication, one-use or otherwise bounded
grant, use journal, refusal semantics, external verification, sunset and
retirement.

The former
[CI policy transition](OFARM2_CI_Policy_Transition_RFC_v0_1.md) is retired and
audit-only. Its grants were limited to earlier named consumers and cannot be
replayed for #459. It supplies design precedent, not authority.

### 9.2 Merge-order or evidence-sufficiency amendment

Under the current
[Delivery Protocol](../development/DELIVERY_PROTOCOL.md), required hosted
baselines and publication precede the final packet and native merge. A
main-push run after merge cannot retroactively authorize an already completed
merge. The task owner's later exact-head reply remains conditional on every
standing gate.

A proposal to merge before authoritative publication therefore requires a
separate workflow-governance/evidence-sufficiency Delivery and an accepted,
merged, versioned protocol amendment before #459 can rely on it. That
amendment would have to name the exact consumer and deferred gates, risk
interval, failure/revert limits, expiry or review point, and interaction with
publisher custody. If it also changes what the independent publisher
recognizes, the publisher change remains a separate authority boundary.

#459 may rely on such an amendment only if the accepted amendment preserves
the full admitted candidate execution, trusted handoff ticket, final
scope/evidence/excellence recheck and a complete exact-head packet. That packet
must label the source evidence provisional and state that established
artifacts and the final publication receipt are absent. Only the exact
accepted amendment could define what decision, if any, may follow that
truthful packet. This RFC does not define that authority.

The retired CI transition expressly rejected its merge-first alternative as a
new evidence-sufficiency decision that violated its retained pre-merge
acceptance invariant. No accepted narrow transition currently applies to
`rfc8785` or #459.

This RFC creates neither prerequisite and offers no ordinary merge-first route.

## 10. Decision-level invariants and refusal cases

- Publisher policy and workflow remain unchanged in an in-boundary adoption.
- Candidate evidence never defines the policy that validates itself.
- The exact wheel and every installed distribution remain hash/version pinned.
- Canonical manifest version and module digests bind the wheel, proposed lock
  and installed bytes.
- Both complete baselines report identical raw locks and installed arrays.
- Missing, mismatched or unexpected distributions and failed `pip check`
  refuse acceptance.
- Candidate evidence is provisional until an independent publisher validates
  it and issues an authoritative receipt.
- No final packet or native merge is allowed while any applicable publication
  or receipt gate is absent.
- An owner decision or exact-head authorization does not waive a gate.
- #456's review-environment consumer need is locally evidenced and its
  generated-inventory conflict is resolved, but it remains blocked on the
  trusted dependency-policy and publication prerequisite; deployed runtime
  packaging stays separately owned.
- Opening or reviewing this RFC selects no prerequisite or implementation.
- No direct-main write, admin merge, automatic merge, manual evidence forgery,
  rerun substitution or partial baseline success is acceptable.

| Invariant | Reachable negative case | Required result |
| --- | --- | --- |
| Publisher policy/workflow stay unchanged | The in-boundary implementation diff touches a publisher or workflow path. | Scope check stops before commit or push; propose a separate Delivery. |
| Candidate evidence cannot define validating policy | Source execution SHA or policy SHA differs from the authenticated trusted coordinate. | Admission or publication policy refuses the run. |
| Canonical manifest binds wheel and lock | Accepted manifest, #456 extraction, required version, module digest, wheel digest or lock line disagrees. | Qualifier stops before baseline credit. |
| Exact installed environment stays pinned | A package is missing, extra, mismatched, or `pip check` fails. | Baseline and publisher validation refuse acceptance. |
| Both baselines are identical | One envelope changes a raw lock digest, version, installed array or canonical digest. | Strict equivalence refuses acceptance. |
| Candidate results remain provisional | A source archive or ticket is described as authoritative before independent publication. | Review blocks the packet; no receipt or merge credit. |
| Publication and receipt precede final packet | A packet is proposed with either gate missing under current protocol. | Stop; do not request merge authority. |
| Owner reply is not a waiver | A #459 decision is represented as overriding current protocol. | Stop and route a separate governance prerequisite. |
| #456 cannot bypass prerequisites | #456 is admitted with an unauthenticated or stale head/base/test merge, while current trusted policy still has 49 pins, or before a valid adopted-policy receipt. | Coordination stops admission or the admission/publisher path refuses the mismatch. |
| No provider or evidence shortcut | A direct-main/admin/auto merge, earlier run, partial lane or copied receipt is proposed. | Do not issue the mutation; packet stays incomplete. |

## 11. Future in-boundary implementation areas

Only a later valid decision may authorize changes in these expected areas:

- `requirements-review-baseline.lock`;
- `kernel/tests/test_review_baseline.py`;
- a local dependency qualifier and hostile tests under `conformance/`;
- mechanically regenerated `conformance/review_baseline_test_inventory.json`
  if candidate test node IDs change, starting from the current 5,871-entry
  inventory rather than the historical 5,817-entry inventory;
- factual dependency-baseline documentation, including correction of the stale
  count in `conformance/REVIEW_BASELINE.md` from the 30 packages recorded for
  the original resolution to the actual current 49-pin lock;
- this RFC.

No workflow, Delivery Protocol, runtime dependency manifest or publisher-policy
file belongs to the in-boundary slice. Discovering a need to change one is a
stop and separate Delivery proposal.

## 12. Qualification and hostile tests

A later implementation must bind:

- the accepted canonical merge and manifest blob;
- required distribution version and both canonical module digests;
- wheel filename, length, raw digest, metadata, tag and non-extra dependency
  set;
- wheel RECORD paths to installed implementation bytes;
- an independent canonicalization vector;
- target lock bytes and raw digest;
- complete target installed array and canonical digest.

Hostile controls must refuse:

- absent, duplicate, renamed, differently versioned or differently hashed lock
  entries;
- wrong canonical source commit or manifest blob;
- disagreement between canonical and extracted #456 manifests;
- wrong wheel bytes, embedded metadata, tag, RECORD path or installed module
  bytes;
- missing `rfc8785`, extra distributions, wrong versions or wrong canonical
  installed-set digest;
- failed `pip check`, non-empty missing/mismatched data or unexpected packages;
- evidence from the wrong head, base, test merge, policy, run attempt, workflow
  or artifact;
- reuse of the historical 5,817-entry inventory after #458 advanced the tracked
  inventory to 5,871 entries;
- a changed `main` policy coordinate between source admission and publisher
  start;
- a provisional result presented as authoritative adopted-policy evidence.

The required repository package check must run on final staged bytes in the
supported pinned environment. The formal reviewer reported failures on both
v0.1 and main under CPython 3.13.18 because that interpreter is unsupported.
Those observations neither demonstrate an RFC defect nor supply a successful
check in the intended CPython 3.12.13 environment.

## 13. Future completion evidence and final packet

For one exact reviewed candidate head `H`, base `B`, authenticated test merge
`M` and trusted policy coordinate `P`, a later accepted implementation must
show:

1. GitHub/Git binds `H`, `B` and `M` to the intended pull request, parents and
   trees, with no silent head or base substitution.
2. Cheap checks and exact-head formal review pass with zero unresolved
   Blockers.
3. Admission binds the live review, `H`, `B`, `M`, `P`, workflow and provider
   identities.
4. Both complete candidate baselines report dependency-lock SHA-256
   `8593b897470c797ae6029420d2c86843dc50a9ff4d6cb8a505fb3791114fff74`,
   package-manager-lock SHA-256
   `549d9ca34c7e72097b0e135cb11039cf7a9a560dd4d9159ef6626d9fb4ad8679`,
   the identical 51-item installed array and digest
   `2e5ad948974eed282b0f8b640b67f3888779438a911021acce6c28daa739b984`,
   empty mismatch maps and passing `pip check`.
5. The tracked test inventory descends from the authenticated current-base
   inventory, includes every mechanically added candidate test ID, and passes
   twice without failures, skips, deselections or unavailable cases; strict
   equivalence passes. The historical 5,817-entry inventory is not accepted.
6. Platform and both native verifier lanes pass and bind their provisional
   archives to the same source run and attempt.
7. Trusted handoff rechecks admission and uploads the immutable publication
   ticket last, sealing exact provisional artifact IDs and digests.
8. An applicable separately accepted publication path authenticates policy,
   source, ticket and downloaded archive bytes, derives established artifacts,
   and uploads an authoritative receipt last.
9. External verification re-reads provider state and exact artifact bytes and
   validates the receipt, rather than trusting receipt text alone.
10. A final scope/evidence/excellence recheck confirms the implementation is
    still inside the dependency-policy boundary, all required hostile cases
    and exact lock/installed-set claims are evidenced, no review finding is
    unresolved, `EXC-001` through `EXC-006` have been re-evaluated, and no
    relevant head, base, main, policy or provider fact has changed.

Only then may the complete exact-head final packet be prepared. It must include
every field required by the controlling Delivery Protocol:

- Delivery issue, repository, pull request and full current head SHA;
- capability, primary trust boundary, final changed paths and material diff
  summary;
- permitted effects, non-effects, unresolved Follow-ups and Phase A deviations
  with evidence that semantic scope stayed intact;
- cheap checks, exact-head review, admission, hosted evidence, publication and
  receipt results as applicable;
- explicit Blockers, Follow-ups and Preferences;
- `EXC-001` through `EXC-006`, including deletions, duplicate paths or state,
  abstractions added and the simplest credible alternative;
- for approval-governed work, the decision, live card, semantic approval and
  named-pull-request references;
- same-task provenance sufficient to retrieve the packet later; and
- this exact sentence with the pull-request number and full head filled in:

```text
I authorize the AI to merge samovers/OFARM2 PR #<NUMBER> at head <FULL_HEAD_SHA>.
```

The AI must present that packet and end the turn without merging. Only the
entire visible text of the exact sentence in a later task-user message in the
same task authorizes merge. The packet and later reply must remain directly
retrievable in that order; semantic approval, reviews, checks, GitHub activity,
delegation, summaries or copied text do not substitute.

Immediately before native merge, the AI must retrieve the packet and later
reply and re-read the pull request, full head, open/non-draft and close/reopen
state, scope, cancellation state, demonstrated findings, and every check,
admission, publication and receipt gate. A changed gate, new review, main
advance, different head, later stop/cancellation or conflicting task-user
message invalidates the authorization.

The merge must use GitHub's normal pull-request merge operation with the
expected-head condition set to the authorized SHA. It must not use `--admin`,
`--auto` or a direct target-branch push. A native rejection is a stop. After a
successful native merge, the merged pull request, merge commit, target state
and required Delivery records must be re-read before closure is claimed.

An automatic main-push baseline after merge is supplementary verification. It
does not replace any pre-merge gate under the current protocol. If a future
accepted versioned amendment authorizes different ordering, the packet must
follow that amendment exactly, retain the full pre-merge evidence and final
recheck above, and disclose every deferred item, including the absence of
established artifacts and receipt. This RFC does not provide that authority.

## 14. Recovery and reapproval

A real failure, missing publication, unexpected artifact, changed
prerequisite, changed main policy, publisher-authority need, new protected
asset, expanded effect, changed named pull request or changed decision-level
invariant stops work. It requires a new decision version or separate Delivery
as applicable.

No failure authorizes a rerun, repair in place, override, merge, close,
replacement or revert. Each requires current evidence and its own applicable
authority.

## 15. Review and process history

The first design opening produced two process failures that remain part of the
record:

1. the required repository package check was not run before the #460 design
   commit; and
2. the approved RFC hash did not match the published bytes because of a
   trailing blank-line difference.

The original automatic `claude-review` run `44746292872`, job `136322365313`,
completed successfully but posted no review, comment, inline comment, check
output or verdict. Job success alone was not the promised design review and
did not satisfy the opening criterion.

The later formal review on #460 head
`b121e21f9097eb9ea1ffce9579f12a9620f9247c` is the operative review. It was
[submitted on 20 November 2026 at 18:48 UTC](https://github.com/samovers/OFARM2/pull/460#pullrequestreview-5997767504)
and recorded three Blockers, three Follow-ups and two Preferences. It had no
separate inline review threads. The preserved local v0.2 responded to that
review with three independent zero-finding reviews, but its recovery version 4
correctly became stale before presentation when `main` advanced. The preserved
v0.3 retained those corrections and refreshed the base-sensitive evidence. Its
exact candidate tree later passed the mandatory local package-contract check,
but it was not committed or published because #456's live state changed before
the recovery opening. V0.4 refreshed only that consumer-sensitive evidence.
Its exact bytes passed the mandatory local package-contract check, were
committed on exact base `fdc07e9fbd484c0e8dfd47fca57cd8aec4167493`
as `e4e2f7782800e0b7faaa90e2551b20adeee2ff71`, and were pushed to branch
`design/rfc8785-trusted-baseline-adoption-v6`. The recovery then closed #460
unmerged and stopped before opening a replacement because closing gate run
`47520435514` failed at startup, with zero jobs and zero artifacts, under
GitHub's then-applicable public-repository default for `pull_request_target`.
The later active path-scoped Actions policy, provider ID `24129`, permits
`pull_request_target` and `issue_comment` only for
`.github/workflows/review-baseline-gate.yml`. Its live state must be re-read
before any later recovery effect. Creating it triggered no workflow, job,
artifact or runner use. It is a current repository prerequisite, not review,
admission, baseline, publication or acceptance evidence for a new draft. No
pull request contains v0.4. This v0.5 changes only this process and status
history; the substantive dependency-policy design is unchanged.

The new `main` commit is the merge of #458 at 20 November 2026 19:11:40 UTC,
with parents `dd791229cce4888366c332a334df71e1e856dd41` and
`6eb26f4f15db584ce8aa65a79375f8e7134eae19`. That separate Delivery added
capture-normalization design, implementation and tests and regenerated the
test inventory. It changed no dependency or publication-policy input named
above. Exact-head source run `44799856910` and independent publisher run
`44806477885` completed successfully: both 5,871-case baselines, strict
equivalence, all 23 platform checks, both 17-step native lanes, the established
artifacts and the final receipt passed. That chain accepts the new base; it does
not adopt the candidate dependency.

The separate #456 refresh resolved its generated-inventory conflict at head
`93d5e334336633f527bccfd9824d55023d799a98`. Local focused verification
passed 214 of 214 checks and a local exact-head review reported zero Blockers.
Its 5,967-entry full suite has not run in hosted admission, and its clean test
merge remains live provider state that must be re-read. More importantly,
current trusted policy still lacks `rfc8785==0.1.4`; the refresh does not
remove #459's dependency-policy and publication prerequisite.

The stale `30` count in current review-baseline documentation is a factual
documentation defect: the current baseline lock has 49 pins. Correcting it
belongs with a later in-boundary dependency-policy implementation, not with a
publisher or protocol change.

Local #456 follow-up established the review-environment consumer path and its
fail-closed behavior, but application runtime packaging is not solved by adding
a package to the evidence-only review baseline. Before future production
composition uses this consumer, the runtime owner must separately identify the
application-image delivery and prove that the deployable image contains the
qualified dependencies and still fails closed when qualification fails.

## 16. Decision status and next bounded choice

No dependency-adoption implementation, publication-transition or governance-
amendment route is selected. #460 remains closed unmerged as the original
public record; its failed closing run, source branch and all earlier recovery
packets remain historical records. The committed v0.4 branch record is also
preserved. No semantic implementation card becomes live merely because v0.5
exists. Neither the passing package-contract result for the preserved v0.3
candidate tree nor the later v0.4 result transfers to these changed bytes.

At preparation time, these exact local bytes received an independent zero-
Blocker review. The preparation-time next bounded choice is whether to
authorize a new design-only recovery opening. Any such opening must run a newly
authorized mandatory package-contract check on the exact final staged v0.5
bytes before any commit, create and verify one checked commit on a fresh
branch, open one replacement draft, add the reciprocal supersession link to
#460, and obtain entirely fresh opening checks and a fresh formal exact-head
review while keeping #459 open. It makes no dependency, protocol, publisher or
runtime change. Only after GitHub assigns the replacement number and Phase A
reaches zero Blockers may a separate semantic decision card name that draft. A
still later choice, based on the reviewed public design, may decide whether to
sponsor the recommended current-protocol-compatible publication prerequisite,
sponsor a separate governance amendment, or keep the dependency adoption
blocked.

The governing process remains the
[Delivery Protocol](../development/DELIVERY_PROTOCOL.md). The existing
[review-baseline documentation](../../conformance/REVIEW_BASELINE.md) remains
the record of current behavior despite its stale explanatory pin count; the
lock itself is the exact dependency input.
