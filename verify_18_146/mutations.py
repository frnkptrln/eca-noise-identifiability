#!/usr/bin/env python3
"""mutations.py -- which numbers of PROOF_18_146.md do the author's tests read?
Works on a private copy of proofs_18_146 (argument: the directory that holds the copy of the repository layout,
with proofs_18_146/, proofs_open_c/scripts/ and data/fw_sweep.csv).  For every change of one number in the copy of the
document the author's tests are run in the copy; the line says whether a test failed (noticed) or all passed.
The author's folder in the repository is not touched."""
import os, subprocess, sys
repo = sys.argv[1]
doc = os.path.join(repo, 'proofs_18_146', 'PROOF_18_146.md')
orig = open(doc, encoding='utf-8').read()
M = [
 ('there are 86609270976450563 of them', 'there are 86609270976450564 of them'),
 ('| 26 | 1505 | 95 | yes, yes | yes | 1362, 842 |', '| 26 | 1505 | 95 | yes, yes | yes | 1362, 843 |'),
 ('n = 15: 4 classes; n = 31: 156 classes', 'n = 15: 4 classes; n = 31: 157 classes'),
 ('at n = 31 a single edge for all 289 classes', 'at n = 31 a single edge for all 288 classes'),
 ('(260 of 261, 289 of 290 and 769 of 770 classes)', '(259 of 261, 289 of 290 and 769 of 770 classes)'),
 ('for 270, 856, 322 and 204 random states', 'for 271, 856, 322 and 204 random states'),
 ('| 63 | 18 | A | 37494 | 12021 | 12021 | 0 | 0 |', '| 63 | 18 | A | 37495 | 12021 | 12021 | 0 | 0 |'),
 ('there are 153 rotation classes of cycles on one parity', 'there are 154 rotation classes of cycles on one parity'),
 ('All 464 classes with 2 kinks have an edge', 'All 463 classes with 2 kinks have an edge'),
 ('one class with 4 kinks has no edge to a class with fewer kinks', 'one class with 10 kinks has no edge to a class with fewer kinks'),
 ('the class of (1100)^4, with 8 kinks, has not', 'the class of (1100)^4, with 6 kinks, has not'),
 ('only if it does so within 20000 steps', 'only if it does so within 30000 steps'),
 ('at most 40 cycles are expanded', 'at most 50 cycles are expanded'),
 ('with probability 1/2, 1/4, 1/8, 3/4 in turn', 'with probability 1/2, 1/4, 1/8, 7/8 in turn'),
 ('with 2000000 states each', 'with 3000000 states each'),
 ('for both rules and n = 4..17 (`scripts/kinkpath.py`', 'for both rules and n = 4..18 (`scripts/kinkpath.py`'),
 ('on rings of up to 11 cells (test `test_claim_a`)', 'on rings of up to 12 cells (test `test_claim_a`)'),
 ('because gamma({**1**}) = gamma_min + 1 there', 'because gamma({**1**}) = gamma_min + 2 there'),
 ('for rules 18, 146, 183, 182 and n = 3..11: `out/direct_check.txt`', 'for rules 18, 146, 183, 182 and n = 3..12: `out/direct_check.txt`'),
 ('and k* = 1 at the other n with 4 <= n <= 20', 'and k* = 1 at the other n with 4 <= n <= 21'),
 ('for both rules and every n from 4 to 32, special or not', 'for both rules and every n from 4 to 33, special or not'),
 ('for n = 3..64, and the identities of Lemmas 5 and 6 for the first 4n steps', 'for n = 3..65, and the identities of Lemmas 5 and 6 for the first 4n steps'),
 ('run for rules 18 and 146, n = 4..29: `out/g1ring/`', 'run for rules 18 and 146, n = 4..30: `out/g1ring/`'),
 ('(n = 31: 156) or 11 kinks (n = 31: 26)', '(n = 31: 156) or 11 kinks (n = 31: 27)'),
 ('**COMPUTED** for n <= 17, **SAMPLED** at the four larger ring sizes', '**COMPUTED** for n <= 18, **SAMPLED** at the four larger ring sizes'),
 ('the construction in the proof of Theorem 12 was carried out by `kinkpath.py` for all cycles with n <= 17', 'the construction in the proof of Theorem 12 was carried out by `kinkpath.py` for all cycles with n <= 19'),
 ('(two programs, Section 8), independently of Theorem 12', '(three programs, Section 8), independently of Theorem 12'),
 ('computed for n <= 32 only (all seven occur)', 'computed for n <= 33 only (all seven occur)'),
]
env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
def run():
    r = subprocess.run([sys.executable, '-m', 'pytest', '-p', 'no:cacheprovider', '-q', '-x', os.path.join(repo, 'proofs_18_146', 'test_18_146.py')], capture_output=True, text=True, cwd=repo, env=env)
    last = r.stdout.strip().split('\n')[-1]
    failed = [l.split('::')[1].split(' ')[0] for l in r.stdout.split('\n') if l.startswith('FAILED')]
    return r.returncode, last, failed
rc, last, _ = run()
print('unchanged copy:', last)
noticed = 0
try:
    for old, new in M:
        c = orig.count(old)
        if c != 1:
            print(f'SKIPPED (occurs {c} times): {old!r}'); continue
        open(doc, 'w', encoding='utf-8').write(orig.replace(old, new))
        rc, last, failed = run()
        noticed += rc != 0
        print(('noticed by ' + ', '.join(failed) if rc else 'NOT noticed') + f': {old!r} -> {new!r}')
finally:
    open(doc, 'w', encoding='utf-8').write(orig)
print(f'changes: {len(M)}; noticed: {noticed}')
