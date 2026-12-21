# Generic condition-property revision selection v0.1

This contract belongs to **source identity and version resolution**, in a separate non-default prerequisite. The intended consumer is a later, separately reviewed #47 validation-integrity change. Its result is a conditional source-selection fact. It is not an eligibility, custody, storage, production authority or domain verdict.

## Exact scope

The fixed rule is [rules.v0_1.json](rules.v0_1.json), raw SHA-256 `34cdf687821d4a16f3f9c77fdc81379001bae09f6df9b087b8bd8ed7b6bffeda`. Its namespace is `ofarm.generic.condition-property.v0.1`, and its scope is `GENERIC_CONSTRUCTION_ONLY`.

Only an exact selected `ofarm.assertionDomainMeasurementUseDefinition.v0.1` method can supply the selector, at its original `/propertyBinding` field. The selector must contain exactly `ref` and `revisionRef`, both nonempty strings. Values are compared exactly, without case folding, trimming, latest-version choice or digest-to-revision coercion. The method's original `/definitionId` must equal its independently selected reference.

Only `ofarm.assertionDomainInterpretationTermDefinition.v0.1` property originals may be selected. Their original `/definitionId` must equal the selector's reference. A digest selector remains the existing consumer path. Another parent kind or rule version is outside this rule, not permission to infer a different meaning.

The map fixes one exact reference/revision pair per reference. Identical duplicates and conflicting revisions for one reference are rejected, even if an unrelated entry would otherwise match. This preserves the consumer inventory's one-reference/one-original constraint. Multiple references are permitted; this is not global uniqueness or a production registry. The namespace and selected map identity/pin together delimit the meaning. The same revision string in another independently selected map is not automatically the same source fact.

## Independently selected inputs

The caller supplies original rule, map and method bytes with independent raw SHA-256, byte length and whole-JCS digest pins. The method pin also supplies the independently selected reference. Each map entry fixes the property selector, raw SHA-256, byte length, whole-JCS digest and fixed source kind. The checker derives the requested selector from the method original, then checks the supplied property bytes against the unique selected entry. It performs no source lookup or network access.

The fixed [mapping schema](mapping.schema.json) is a sealed local checker dependency; it is checked against its hardcoded raw pin before use. The unchanged [strict JSON/JCS utility](strict_inputs.py) rejects duplicate keys, unsafe JSON values and excessive nesting. The exact existing interpreter and library manifest are reused by the review harness without installation or environment mutation.

Pins obtained from the offered bytes themselves do not establish independent selection. The caller must select the normative map outside the candidate claim and preserve that selection's provenance. This checker checks the conditional relationship; it cannot authenticate that selection process or a revision issuer. The fictional map is authored test input, explicitly selected for this construction only. Its labels are not production facts.

## Outcomes

`resolve_property.resolve` returns `PASS` only with a concrete selected property fact and checked rule/map/method/property provenance. The fact preserves the original revision binding; separate raw and whole-JCS pins identify the original. The map entry pointer and original method/property field pointers remain available for consumer observations.

Missing originals, an unmapped exact revision, an unsupported rule or an out-of-scope parent give `NOT_EVALUATED`. Malformed selectors/maps, duplicate or conflicting map entries, raw/value pin mismatches, and contradictory selected identities give `FAIL`. Independently detectable contradictions remain `FAIL` when a different input is unavailable. No result rewrites original bytes, supplies expected condition outcomes or conceals missing semantic facts.

Whole domain schema validation, property meaning and all condition/work backlinks remain the existing ordinary reader's checks. The source checker establishes only the finite kind/identity/byte relationship above. A `PASS` does not prove a complete condition, C3 dependency graph, live C4, runtime protection or publication readiness.

## Consumer handoff

A subsequent #47 implementation must consume this exact reviewed rule and checker under a pinned dependency. It must select the exact map as an independent original, and retain its raw/JCS selection and actual inventory result. The map cannot be synthesized from the offered property or silently inferred from historical fixture labels. Its selection mechanism must be explicit and reviewed; this package does not modify the public evaluation-selection schema or add an implicit map-discovery service.

For every condition-property read using this rule, the consumer must require a genuine matched method original and its actual field occurrence; a unique independently selected property original; agreement between that original's inventory pins and the map entry; the current exact source nomination; and this checker result. Required rule/map/method/property selection and comparison dependencies must reach the occurrence and its real findings. Both the emit path and selected-record continuation must use the same checked fact. Every other revision/source role must retain its existing unresolved outcome. Repeated and recursive uses retain their own method/atom scope.

The [mixed fixture](fixtures/mixed/validation-summary.json) contains 32 real-byte fictional originals, with three instances of this single edge family. All other internal selectors use actual content hashes. Its full ordinary condition evaluations pass for START, IN_PROGRESS and FINISH. The unchanged checkpoint46 collector still returns the appropriate pending-revision frontier. Neither those positives nor source-rule adoption closes the seven C3 rows; they require genuine consumer replays after the separate integration.

Next: independently review and adopt exact generic core bytes, then specify the explicit map selection and narrow #47 consumption before editing the consumer.
