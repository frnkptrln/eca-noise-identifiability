"""Rule 122, even n = 4..200: the orbit of e_0 followed to its cycle and compared with the checkerboard 2-cycle."""
import sys; sys.path.insert(0, __file__.rsplit('/', 1)[0])
from eca import *
bad = []
for n in range(4, 201, 2):
    x = 1; seen = {}; t = 0
    while x not in seen:
        seen[x] = t; x = step_fast(x, n, 122); t += 1
    cyc = set(); y = x
    while True:
        cyc.add(y); y = step_fast(y, n, 122)
        if y == x:
            break
    cb = {int('01' * (n // 2), 2), int('10' * (n // 2), 2)}
    if cyc != cb:
        bad.append(n)
print('rule 122, even n = 4..200: orbit of e_0 ends on the checkerboard 2-cycle; exceptions:', bad)
