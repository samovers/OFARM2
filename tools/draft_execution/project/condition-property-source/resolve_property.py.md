```python
"""Conditional source resolution for a separately selected generic property map.

No source file, network or registry lookup occurs. The caller must select the rule, map
and method pins independently. Exact byte consistency is not source admission.
"""
from pathlib import Path
import re

from jsonschema import Draft202012Validator
from strict_inputs import InputError, digest, parse, sha

RULE_SHA256 = '34cdf687821d4a16f3f9c77fdc81379001bae09f6df9b087b8bd8ed7b6bffeda'
MAP_SCHEMA_SHA256 = '17841222b74651d9ee906d57fb069888a764fa47265d5bb32d9b6e04bf0e49bf'
PARENT_TYPE = 'ofarm.assertionDomainMeasurementUseDefinition.v0.1'
TARGET_TYPE = 'ofarm.assertionDomainInterpretationTermDefinition.v0.1'
QUALIFICATION = ('Conditional generic property revision selection only. '
                 'No domain schema/meaning acceptance, production authority, '
                 'source-use admission, C3 closure, storage or publication.')
HEX = re.compile(r'[0-9a-f]{64}\Z')
DIGEST = re.compile(r'sha256:[0-9a-f]{64}\Z')


def _pin_valid(pin, with_ref=False):
    keys = {'rawSha256', 'byteLength', 'wholeJcsDigest'}
    if with_ref:
        keys.add('ref')
    return (type(pin) is dict and set(pin) == keys
            and type(pin['rawSha256']) is str and HEX.fullmatch(pin['rawSha256'])
            and type(pin['byteLength']) is int and 0 <= pin['byteLength'] <= 2097152
            and type(pin['wholeJcsDigest']) is str and DIGEST.fullmatch(pin['wholeJcsDigest'])
            and (not with_ref or type(pin['ref']) is str and bool(pin['ref'])))


def resolve(*, rule_bytes, rule_pin, map_bytes, map_pin,
            method_bytes, method_pin, property_bytes):
    """Resolve only the selector actually read from method /propertyBinding.

    Pins are external selection inputs, never derived from offered byte values.
    None means unavailable. Returned facts retain the revision selector, with
    original raw/JCS hashes separately. The caller still validates domain
    schemas and meaning and supplies real C3 occurrence/owner dependencies.
    """
    errors, missing, provenance = [], [], {}

    def fail(code, input_name):
        errors.append({'code': code, 'input': input_name})

    def unavailable(code, input_name):
        missing.append({'code': code, 'input': input_name})

    def checked(name, raw, pin, with_ref=False):
        if not _pin_valid(pin, with_ref):
            fail('INVALID_INDEPENDENT_PIN', name)
            return None
        if raw is None:
            unavailable('ORIGINAL_UNAVAILABLE', name)
            return None
        if type(raw) is not bytes:
            fail('ORIGINAL_NOT_BYTES', name)
            return None
        if len(raw) != pin['byteLength'] or sha(raw) != pin['rawSha256']:
            fail('ORIGINAL_RAW_PIN_MISMATCH', name)
            return None
        try:
            value = parse(raw)
        except InputError:
            fail('INVALID_JSON_ORIGINAL', name)
            return None
        if digest(value) != pin['wholeJcsDigest']:
            fail('ORIGINAL_JCS_PIN_MISMATCH', name)
            return None
        if type(value) is not dict:
            fail('JSON_OBJECT_REQUIRED', name)
            return None
        provenance[name] = dict(pin)
        return value

    def result(selection=None):
        if selection is None and not errors and not missing:
            unavailable('RESOLUTION_FACT_UNAVAILABLE', 'property')
        disposition = 'FAIL' if errors else 'NOT_EVALUATED' if missing else 'PASS'
        answer = {'disposition': disposition, 'diagnostics': errors + missing,
                  'provenance': provenance, 'qualification': QUALIFICATION,
                  'selectorOrigin': {'input': 'method', 'pointer': '/propertyBinding'}}
        if disposition == 'PASS':
            answer['selection'] = selection
        return answer

    # Validate each independently available input even if another is missing.
    rule = checked('rule', rule_bytes, rule_pin)
    mapping = checked('map', map_bytes, map_pin)
    method = checked('method', method_bytes, method_pin, with_ref=True)
    if property_bytes is not None and type(property_bytes) is not bytes:
        fail('ORIGINAL_NOT_BYTES', 'property')
    if rule is not None and sha(rule_bytes) != RULE_SHA256:
        unavailable('RULE_NOT_SUPPORTED', 'rule')

    entries = None
    if mapping is not None:
        try:
            schema_raw = (Path(__file__).resolve().parent / 'mapping.schema.json').read_bytes()
        except OSError:
            unavailable('CHECKER_SCHEMA_UNAVAILABLE', 'checker')
        else:
            if sha(schema_raw) != MAP_SCHEMA_SHA256:
                fail('CHECKER_SCHEMA_PIN_MISMATCH', 'checker')
            else:
                schema = parse(schema_raw)
                # The exact self-contained local schema has no remote refs.
                violations = list(Draft202012Validator(schema).iter_errors(mapping))
                if violations:
                    fail('REVISION_MAP_SCHEMA', 'map')
                else:
                    entries = mapping['entries']
                    seen = set()
                    for entry in entries:
                        ref = entry['binding']['ref']
                        if ref in seen:
                            fail('DUPLICATE_OR_CONFLICTING_REF', 'map')
                        seen.add(ref)

    binding = None
    if method is not None:
        if type(method) is not dict or method.get('schemaVersion') != PARENT_TYPE:
            unavailable('PARENT_TYPE_OUTSIDE_RULE', 'method')
        elif method.get('definitionId') != method_pin['ref']:
            fail('PARENT_IDENTITY_MISMATCH', 'method')
        else:
            selector = method.get('propertyBinding')
            if (type(selector) is dict and set(selector) == {'ref', 'revisionRef'}
                    and all(type(selector[key]) is str and selector[key]
                            for key in ('ref', 'revisionRef'))):
                binding = selector
            elif (type(selector) is dict and set(selector) == {'ref', 'digest'}
                  and type(selector['ref']) is str and selector['ref']
                  and type(selector['digest']) is str and DIGEST.fullmatch(selector['digest'])):
                unavailable('DIGEST_SELECTOR_REMAINS_EXISTING_CONSUMER_PATH', 'method')
            else:
                fail('INVALID_PROPERTY_REVISION_SELECTOR', 'method')

    selected = None
    if entries is not None and binding is not None:
        matches = [(n, entry) for n, entry in enumerate(entries) if entry['binding'] == binding]
        if not matches:
            unavailable('REVISION_NOT_MAPPED', 'map')
        elif len(matches) > 1:
            fail('AMBIGUOUS_REVISION_MAPPING', 'map')
        else:
            index, entry = matches[0]
            target_pin = {key: entry[key] for key in ('rawSha256', 'byteLength', 'wholeJcsDigest')}
            target = checked('property', property_bytes, target_pin)
            if target is not None:
                if type(target) is not dict or target.get('schemaVersion') != TARGET_TYPE:
                    fail('PROPERTY_TYPE_MISMATCH', 'property')
                elif target.get('definitionId') != binding['ref']:
                    fail('PROPERTY_IDENTITY_MISMATCH', 'property')
                else:
                    selected = {'binding': dict(binding), **target_pin,
                                'schemaVersion': TARGET_TYPE,
                                'mapEntryPointer': '/entries/' + str(index),
                                'propertyIdentityPointer': '/definitionId'}
    return result(selected)

```
