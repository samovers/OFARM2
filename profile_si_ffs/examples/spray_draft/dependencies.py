"""Locate the already selected verifier; never create or relax its environment."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import sys

location = os.environ.get('SPRAY_DRAFT_VERIFIER')
if not location or not Path(location).is_absolute():
    raise RuntimeError('Set SPRAY_DRAFT_VERIFIER to the absolute directory of the separately supplied, selected verifier. See README.md. No substitute verifier is available.')
VERIFIER_ROOT = Path(location).resolve(strict=True)
pin = json.loads((Path(__file__).resolve().parent / 'verifier-selection.json').read_bytes())
selection_bytes = (VERIFIER_ROOT / 'dependency-selection.json').read_bytes()
if hashlib.sha256(selection_bytes).hexdigest() != pin['dependencySelectionRawSha256']:
    raise RuntimeError('The supplied verifier has a different execution selection. A separate reviewed setup and consumer re-pin are required.')
transport_path = VERIFIER_ROOT / 'owner_calls.py'
transport_bytes = transport_path.read_bytes()
if hashlib.sha256(transport_bytes).hexdigest() != pin['ownerTransportSha256']:
    raise RuntimeError('The supplied verifier transport has changed.')
spec = importlib.util.spec_from_file_location('spray_draft_verifier_transport', transport_path)
TRANSPORT = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = TRANSPORT
exec(compile(transport_bytes, str(transport_path), 'exec'), TRANSPORT.__dict__)
TRANSPORT.candidate_closure(pin['manifestRawSha256'])
# The separate execution boundary owns path resolution and dependency policy.
EXECUTION_SELECTION = TRANSPORT.load_selection()
TRANSPORT.verify_interpreter(EXECUTION_SELECTION)
TRANSPORT.verify_dependencies(EXECUTION_SELECTION)
SOURCE_ROOTS = {
    'repository': Path(__file__).resolve().parents[3],
    'verifier': VERIFIER_ROOT,
    'environment': Path(EXECUTION_SELECTION['libraries']['manifestPath']).parent,
}
