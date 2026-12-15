#!/usr/bin/env python3
"""Lightweight source policy check, NOT a Lean compiler or proof checker."""
from pathlib import Path
import re
import sys

root = Path(__file__).resolve().parent.parent
files = [root / 'Goldbach.lean', *sorted((root / 'Goldbach').glob('*.lean'))]
errors = []
counts = {'theorem': 0, 'def': 0, 'example': 0, 'structure': 0, 'abbrev': 0}
for f in files:
    source = f.read_text(encoding='utf-8')
    # These files contain only ordinary, non-nested comments.
    code = re.sub(r'/\*.*?\*/|/\-.*?\-/', '', source, flags=re.S)
    code = re.sub(r'--[^\n]*', '', code)
    code = re.sub(r'"(?:[^"\\]|\\.)*"', '""', code)
    bad = re.findall(r'\b(?:sorry|admit|axiom|native_decide|unsafe|sorryAx)\b', code)
    if bad:
        errors.append(f'{f.relative_to(root)}: {bad}')
    for k in counts:
        counts[k] += len(re.findall(r'(?m)^\s*(?:@\[[^\n]*\]\s*)?(?:private\s+)?(?:noncomputable\s+)?'+k+r'\b', code))
    for name in re.findall(r'(?m)^import (Goldbach\.[\w.]+)\s*$', code):
        path = root.joinpath(*name.split('.')).with_suffix('.lean')
        if not path.exists():
            errors.append(f'missing import {name} in {f.name}')
print('Lean source files:', len(files))
print('Declarations by lexical scan:', counts)
if errors:
    print('\n'.join(errors), file=sys.stderr)
    sys.exit(1)
print('Source policy and local import paths: PASS')
print('Lean elaboration/kernel build: NOT checked by this script')
