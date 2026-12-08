"""Randomised checks of Lemmas 1-6 and 11 of PROOF_35.md beyond the exhaustive range (no state table).

Usage: python3 check35_random.py [SEED=35]
For each n in NS and TRIALS random states (density drawn uniformly from (0,1)): iterate rule 35 until the
state lies in {0,1} u S u W (bounded by 20 n^2 steps), and check that kappa is constant along the orbit,
that c (the number of codes 101) never increases, and that the end state is of the type that Lemma 6
predicts from kappa.  Then, for random words over 10 and 100, the hop of Lemma 11.
A sampled check is evidence, not a proof; the range is stated in the output.
"""
import sys, random

NS = [19, 20, 21, 24, 25, 27, 30, 33, 40, 64, 99, 128]
TRIALS = 300
seed = int(sys.argv[1]) if len(sys.argv) > 1 else 35
rng = random.Random(seed)
ok_all = True


def step(x):
    n = len(x)
    return [1 if x[i] == 0 and not (x[i - 1] == 1 and x[(i + 1) % n] == 0) else 0 for i in range(n)]


def kappa(x):
    return sum(1 for i in range(len(x)) if x[i] == 1 and x[i - 1] == 0)


def c101(x):
    n = len(x)
    return sum(1 for i in range(n) if x[i - 1] == 1 and x[i] == 0 and x[(i + 1) % n] == 1)


def inW(x):
    n = len(x)
    return all(not (x[i] and x[i - 1]) for i in range(n)) and all(x[i - 1] or x[i] or x[(i + 1) % n] for i in range(n))


def inS(x):
    return 0 < sum(x) < len(x) and c101(x) == 0


def qseq(x):
    """q-sequence of a W-state, starting at the first run of ones at or after cell 0 (cyclic list)."""
    n = len(x)
    st = [i for i in range(n) if x[i] == 1]
    return [(st[(t + 1) % len(st)] - st[t]) % n - 1 for t in range(len(st))]


def canon(seq):
    return min(tuple(seq[t:] + seq[:t]) for t in range(len(seq)))


for n in NS:
    good = True; tmax = 0
    for _ in range(TRIALS):
        d = rng.random()
        x = [1 if rng.random() < d else 0 for _ in range(n)]
        k0 = kappa(x); c = c101(x); t = 0
        const = sum(x) in (0, n)
        while not (const or inS(x) or inW(x)):
            x = step(x); t += 1
            c2 = c101(x)
            if kappa(x) != k0 or c2 > c or t > 20 * n * n:
                good = False; break
            c = c2
        tmax = max(tmax, t)
        if not const:
            # Lemma 6: 3 kappa <= n -> ends in S; 3 kappa > n -> ends in W with c = 3 kappa - n
            if 3 * k0 <= n:
                good &= inS(x)
            else:
                good &= inW(x) and c101(x) == 3 * k0 - n
    ok_all &= good
    print(f"n={n:3d}  {TRIALS} random states: kappa invariant, c non-increasing, end state as in Lemma 6 "
          f"(longest transient {tmax})  {'OK' if good else 'FAIL'}", flush=True)
    # hop lemma on random W-words
    good = True; cases = 0
    for _ in range(TRIALS):
        a = rng.randrange(1, n // 2 + 1)
        if (n - 2 * a) % 3 or n - 2 * a <= 0:
            continue
        b = (n - 2 * a) // 3
        u = [1] * a + [2] * b
        rng.shuffle(u)
        x = []
        for q in u:
            x += [1] + [0] * q
        k = len(u)
        i = rng.choice([t for t in range(k) if u[t] == 2])
        j = next((i + t) % k for t in range(1, k + 1) if u[(i + t) % k] == 1)
        pos = sum(1 + q for q in u[:i]) + 2              # last zero of block i
        y = x[:]; y[pos] = 1
        t = 0
        while not inW(y) and t <= 20 * n * n:
            y = step(y); t += 1
        u2 = u[:]; u2[i] = 1; u2[j] = 2
        cases += 1
        if not inW(y) or canon(qseq(y)) != canon(u2):
            good = False
    ok_all &= good
    print(f"n={n:3d}  {cases} random hops (Lemma 11)  {'OK' if good else 'FAIL'}", flush=True)
print("ALL OK" if ok_all else "SOME CHECK FAILED")
