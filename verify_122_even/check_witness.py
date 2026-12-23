#!/usr/bin/env python3
"""check_witness.py -- verifying session.  The author's stored witnesses of edges of G1 into {0} and into CB
(proofs_122_even/out/q122_N.witness.txt: class, target, a state y in hex, a cell j, a count), checked from the rule:
y lies on the cycle of the representative of its class (q122_N.classes.txt), and the orbit of y + e_j reaches the zero
state (target zero) or a checkerboard state (target cb).  The count is not checked.  Even n = 4..44."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
AUT = os.path.join(HERE, '..', 'proofs_122_even', 'out')
def step(x, n, mask):
    l = ((x << 1) | (x >> (n - 1))) & mask
    r = ((x >> 1) | (x << (n - 1))) & mask
    return ((~x & (l | r)) | (x & (l ^ r))) & mask
def slow(x, n):
    y = 0
    for i in range(n):
        a, b, c = (x >> ((i - 1) % n)) & 1, (x >> i) & 1, (x >> ((i + 1) % n)) & 1
        if (122 >> (4 * a + 2 * b + c)) & 1:
            y |= 1 << i
    return y
total_bad = 0
total_lines = 0
for n in range(4, 46, 2):
    mask = (1 << n) - 1
    for x in (1, 5 & mask, 0x2d & mask, mask >> 1, 0x1234567 & mask):
        assert step(x, n, mask) == slow(x, n)
    codd = sum(1 << i for i in range(1, n, 2)); ceven = codd ^ mask
    cls = {}
    for line in open(os.path.join(AUT, 'q122_%d.classes.txt' % n)):
        p = line.split()
        cls[int(p[0])] = (int(p[1], 16), int(p[2]))
    lines = bad = zero = cb = 0
    for line in open(os.path.join(AUT, 'q122_%d.witness.txt' % n)):
        k, target, y, j, cnt = line.split()
        k, y, j = int(k), int(y, 16), int(j)
        lines += 1
        z0, per = cls[k]
        on, z = (y == z0), z0
        for _ in range(per):
            if on: break
            z = step(z, n, mask); on = (z == y)
        z = y ^ (1 << j); ok = False
        for _ in range(200000):
            if target == 'zero' and z == 0: ok = True; break
            if target == 'cb' and z in (codd, ceven): ok = True; break
            z = step(z, n, mask)
        if target == 'zero': zero += 1
        else: cb += 1
        if not (on and ok): bad += 1
    total_bad += bad
    total_lines += lines
    print('n=%d: witness lines %d (into {0}: %d, into CB: %d), wrong: %d' % (n, lines, zero, cb, bad))
print('witness lines in all: %d; wrong lines in all: %d' % (total_lines, total_bad))
