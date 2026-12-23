#!/usr/bin/env python3
"""Trial of the tests that read PROOF_122_even.md (finding D1 of the check of the changes).

Every number that these tests compare as part of a whole phrase is found in the document by the
pattern of its phrase, raised by one in a copy of the document in memory, and the five tests that
open the document are run on the copy.  The document on disk is not changed.  For every change the
output names the tests that fail; the last lines say whether every change was noticed and whether
the five tests pass on the unchanged document.

usage: python3 scripts/mutate_doc.py > out/mutate_doc.txt
"""
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import test_122_even as t  # noqa: E402

TESTS = ['test_tables_of_the_document', 'test_numbers_of_the_document', 'test_prose_numbers_at_42',
         'test_prose_numbers_at_50', 'test_lists_in_prose']

# (label, pattern, number of places where the phrase stands in the document)
PHRASES = [
    ('Section 8, sample: start states', r'(\d+) pseudo-random states at n = 62 \(seed 1\)', 1),
    ('Section 8, sample: orbits that end on {0}', r'\(seed 1\)\. (\d+) orbits end on \{0\}', 1),
    ('Section 8, sample: rotation classes', r'The other orbits end on (\d+) rotation classes of cycles \(largest', 1),
    ('Section 8, sample: largest period', r'\(largest period met: (\d+)\)', 1),
    ('Section 8, sample: classes with an edge', r'\(largest period met: \d+\)\. For (\d+) of them', 1),
    ('Section 8, sample: classes by odd runs', r'runs of odd length \((\d+), (\d+) and (\d+) classes\)', 1),
    ('row (a) and Section 7.4, sample', r'of (\d+) random states, (\d+) end on \{0\}; the others end on (\d+) rotation classes', 2),
    ('Section 8, cycle of T: ring sizes found', r'\((\d+) of the 60 ring sizes', 1),
    ('Section 8, cycle of T: ring sizes not found', r'ring sizes; not at n = (\d+), (\d+), (\d+), (\d+)\), the number', 1),
    ('n = 42: closed class and cycles', r'the closed class has (\d+) of the (\d+) cycles', 1),
    ('n = 42: periodic states', r'\((\d+) at n = 42\)', 1),
    ('n = 42: basin of zero', r'\((\d+) states in\n(\d+) rotation classes at n = 42\)', 1),
    ('n = 42: all-state program', r'\((\d+) states, of which (\d+) = 2\^22 - 2 in the basin of CB\)', 1),
    ('n = 50: all-state program', r'\((\d+) states, (\d+) single flips\)', 1),
    ('row C1: the n with k* = 1', r'k\* = 1 at n = ((?:\d+, )+\d+), and k\* = 0 at the other n', 1),
    ('Section 7.3: the n with Z(n)', r'So Z\(n\) holds at n = ((?:\d+, )+\d+)\. With Theorem 7\(d\)', 1),
]


def failing(doc):
    saved = t.document
    t.document = lambda: doc
    out = []
    try:
        for name in TESTS:
            try:
                getattr(t, name)()
            except AssertionError:
                out.append(name)
    finally:
        t.document = saved
    return out


def main():
    doc = t.document()
    base = failing(doc)
    changes = unnoticed = 0
    for label, pattern, places in PHRASES:
        found = list(re.finditer(pattern, doc))
        assert len(found) == places, (label, len(found))
        for k, m in enumerate(found):
            for g in range(1, m.re.groups + 1):
                for d in re.finditer(r'\d+', m.group(g)):
                    a, b = m.start(g) + d.start(), m.start(g) + d.end()
                    old = doc[a:b]
                    new = str(int(old) + 1)
                    fails = failing(doc[:a] + new + doc[b:])
                    changes += 1
                    unnoticed += not fails
                    where = label if places == 1 else '%s, place %d of %d' % (label, k + 1, places)
                    print('%s: %s -> %s: %s' % (where, old, new, ', '.join(fails) if fails else 'NOT NOTICED'))
    print('changes tried: %d' % changes)
    print('changes that no test noticed: %d' % unnoticed)
    print('tests that fail on the unchanged document: %d' % len(base))
    return 0 if unnoticed == 0 and not base else 1


if __name__ == '__main__':
    sys.exit(main())
