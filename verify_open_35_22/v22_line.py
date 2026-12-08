"""22.2 (line orbit = R_t / R_t + R_{t-1}) and 22.3 (ring = line while 2t+1 <= n), own code."""
import numpy as np
from v22 import step22
T = 600; W = 2 * T + 5; c = W // 2
x = np.zeros(W, np.uint8); x[c] = 1              # line simulated on a ring too large to wrap
R = [np.zeros(W, np.uint8)]; R[0][c] = 1
for t in range(1, T + 1):
    R.append((np.roll(R[-1], 1) ^ np.roll(R[-1], -1)))
ok2 = True; line = [x.copy()]
for t in range(1, T + 1):
    x = step22(x); line.append(x.copy())
    exp = R[t] if t % 2 == 0 else (R[t] ^ R[t - 1])
    ok2 &= bool((x == exp).all())
print("22.2 line orbit, t<=%d:" % T, "OK" if ok2 else "FAIL")
ok3 = True
for n in range(3, 201):
    y = np.zeros(n, np.uint8); y[0] = 1; t = 0
    while 2 * (t + 1) + 1 <= n:
        y = step22(y); t += 1
        exp = np.zeros(n, np.uint8)
        for i in range(-t, t + 1): exp[i % n] = line[t][c + i]
        ok3 &= bool((y == exp).all())
print("22.3 ring = line for 2t+1<=n, n=3..200:", "OK" if ok3 else "FAIL")
