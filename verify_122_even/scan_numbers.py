#!/usr/bin/env python3
"""scan_numbers.py -- verifying session.  Every integer of at least four digits in PROOF_122_even.md is looked up, as a
whole number, in the files of proofs_122_even/out/.  A number that is found may still stand there by chance; a number
that is not found is listed with its line."""
import glob, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
AUT = os.path.join(HERE, '..', 'proofs_122_even')
doc = open(os.path.join(AUT, 'PROOF_122_even.md'), encoding='utf-8').read()
outs = ''.join(open(f, errors='replace').read() + '\n' for f in sorted(glob.glob(os.path.join(AUT, 'out', '*'))))
nums = sorted(set(re.findall(r'(?<![\w.^])\d{4,}(?![\w])', doc)), key=int)
missing = [x for x in nums if not re.search(r'(?<!\d)' + x + r'(?!\d)', outs)]
print('integers with at least four digits in the document: %d' % len(nums))
print('not found in any file of out/: %d' % len(missing))
for x in missing:
    m = re.search(r'(?<!\d)' + x + r'(?!\d)', doc)
    print('  %s, line %d: ...%s...' % (x, doc.count('\n', 0, m.start()) + 1, doc[max(0, m.start() - 40):m.end() + 30].replace('\n', ' ')))
