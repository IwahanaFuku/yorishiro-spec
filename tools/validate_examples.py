"""Validate the examples against the schemas.

examples/*.json must all pass; examples/negative/*.json must all be rejected.
The file name prefix (contact-event / emotion-params / envelope) picks the schema.
Usage: python tools/validate_examples.py   (needs the `jsonschema` package)
"""
import json
import pathlib
import sys

from jsonschema import Draft202012Validator
from referencing import Registry, Resource

root = pathlib.Path(__file__).resolve().parent.parent
schemas = {p.name.removesuffix('.schema.json'): json.loads(p.read_text(encoding='utf-8'))
           for p in (root / 'schemas').glob('*.schema.json')}
registry = Registry().with_resources([(s['$id'], Resource.from_contents(s)) for s in schemas.values()])
for s in schemas.values():
    Draft202012Validator.check_schema(s)
validators = {k: Draft202012Validator(v, registry=registry) for k, v in schemas.items()}


def validator_for(path):
    for name in sorted(validators, key=len, reverse=True):
        if path.name.startswith(name):
            return validators[name]
    raise SystemExit(f'no schema for {path.name}')


bad = 0
pos = sorted((root / 'examples').glob('*.json'))
for f in pos:
    errors = list(validator_for(f).iter_errors(json.loads(f.read_text(encoding='utf-8'))))
    if errors:
        bad += 1
        print(f'FAIL (should pass) {f.name}: {errors[0].message}')
neg = sorted((root / 'examples' / 'negative').glob('*.json'))
for f in neg:
    if not list(validator_for(f).iter_errors(json.loads(f.read_text(encoding='utf-8')))):
        bad += 1
        print(f'FAIL (should be rejected) negative/{f.name}')
print(f'examples: {len(pos)} should pass, negative: {len(neg)} should be rejected, problems: {bad}')
sys.exit(1 if bad else 0)
