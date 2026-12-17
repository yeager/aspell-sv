#!/usr/bin/env python3
import argparse
import re
import json
from pathlib import Path
import subprocess
import tempfile
from word_api import Aspell

parser = argparse.ArgumentParser()
parser.add_argument('--local', type=Path)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
base = ['aspell', '--lang=sv', '--encoding=utf-8', '--conf=/dev/null', '--per-conf=/dev/null']
directory = None
if args.local:
    directory = args.local.resolve()
    base += ['--local-data-dir='+str(directory), '--dict-dir='+str(directory), '--master=sv.rws']
vocabulary = json.loads((root/'tests/vocabulary.json').read_text())
corpus = json.loads((root/'tests/swedish-rules.json').read_text())
word_cases = [case for case in corpus['cases'] if case['scope'] == 'word']
# T281 is a standalone product name in the shared Hunspell corpus.
word_cases = [case for case in word_cases if case['text'] != 'Powershare']
reviewed = set()
for filename in ('additional-forms.txt', 'reviewed-forms-20261217.txt'):
    reviewed.update((root/'tests'/filename).read_text().splitlines())
wrong = {w[:m.start()] + m[1] + w[m.start():] for w in reviewed
         if re.fullmatch('[a-zåäöé]+', w) for m in re.finditer(r'(.)\1', w)}
with tempfile.TemporaryDirectory(prefix='aspell-sv-check-') as temp:
    engine = Aspell(directory, Path(temp))
    try:
        assert not engine.spell('Powershare')
        assert not [w for w in reviewed if not engine.spell(w)]
        assert not [w for w in wrong if engine.spell(w)]
        print(f'PASS: {len(reviewed)} reviewed forms and {len(wrong)} triple-letter negatives')
        rejected = [word for word in vocabulary['positive'] if not engine.spell(word)]
        accepted = [word for word in vocabulary['negative'] if engine.spell(word)]
        assert not rejected, ('Correct forms rejected', rejected)
        assert not accepted, ('Misspellings accepted', accepted)
        failed_cases = [case['id'] for case in word_cases
                        if engine.spell(case['text']) != case['expected_accept']]
        assert not failed_cases, ('Sourced word cases failed', failed_cases)
    finally:
        engine.close()
expected = set((root/'sv.wl').read_text().splitlines())
assert reviewed <= expected
assert not any(re.search(r'([^\W\d_])\1\1', w.casefold()) for w in expected)
dump = subprocess.run(base+['dump','master'], text=True, capture_output=True, check=True)
assert set(dump.stdout.splitlines()) == expected
corrections = json.loads((root/'lexical-corrections.json').read_text())['corrections']
assert not expected & {c['word'] for c in corrections}
print(f'PASS: {len(vocabulary["positive"])} positive, {len(vocabulary["negative"])} negative; {len(expected)} compiled forms')
print(f'PASS: {len(word_cases)} sourced word cases; context examples are not scored')
