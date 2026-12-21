"""xcheck26.py -- the C map F, U = sigma F, chi, p and 'contains 111' against a naive second implementation (tuples), all states, n = 3..14.
usage: xcheck26.py DUMP_BINARY"""
import subprocess, sys
def F(x):
    n = len(x); return tuple((26 >> (4*x[i-1] + 2*x[i] + x[(i+1) % n])) & 1 for i in range(n))
def U(x):
    y = F(x); return tuple(y[i-1] for i in range(len(x)))          # (sigma y)_i = y_(i-1)
def formula1(u):                                                  # formula (1) of the document
    n = len(u); return tuple((u[j] + u[j-2]*(1 + u[j-1]*(1 + u[j]))) % 2 for j in range(n))
def chip(x):
    n = len(x); ones = [i for i in range(n) if x[i]]
    src = [q for j, q in enumerate(ones) if ((q - ones[j-1]) % n or n) % 2]
    c = len(src)
    return c, sum(1 for i in range(c) if ((src[(i+1) % c] - src[i]) % n or n) == 1)
def chi_paper(x):                                                 # the paper's chi, even n: consecutive ones on cells of different parity
    ones = [i for i, a in enumerate(x) if a]
    return 0 if len(ones) < 2 else sum(1 for j in range(len(ones)) if (ones[j] - ones[j-1]) % 2)
num = lambda x: sum(a << i for i, a in enumerate(x))
for n in range(3, 15):
    out = subprocess.run([sys.argv[1], str(n)], capture_output=True, text=True).stdout.split('\n')
    k = 0
    for line in out:
        if not line: continue
        x, f, u, c, p, h = map(int, line.split()); s = tuple(x >> i & 1 for i in range(n))
        assert f == num(F(s)) and u == num(U(s)) and U(s) == formula1(s) and (c, p) == chip(s)
        assert h == any(s[i-1] and s[i] and s[(i+1) % n] for i in range(n))
        if n % 2 == 0: assert c == chi_paper(s)
        k += 1
    assert k == 2**n
    print(f"n={n}: {k} states agree (F, U, formula (1), chi, p, 111{', chi = chi of the paper' if n%2==0 else ''})")
