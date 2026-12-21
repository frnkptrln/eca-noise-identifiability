"""mutate_tests.py -- do the author's tests notice a wrong statement?  Works on a copy (argument 1: a folder that contains proofs_26_all/ and
data/ring_size/mechanisms.csv); every mutation changes one place of a script or an output file, the test file runs, and the change is undone."""
import os, re, subprocess, sys
root = sys.argv[1]; P = os.path.join(root, "proofs_26_all"); C, W, D = "scripts/states26.c", "scripts/wave26.py", "scripts/definitions26.py"
MUT = [
 ("Lemma 1: a source after a short domain is always killed", C, "int killed = d[h] == 1 && (x >> ((s[h] - 1 + n) % n) & 1);", "int killed = d[h] == 1;"),
 ("Lemma 2: p must drop", C, "if (p2 > p || c2 > c) e2++;", "if (p2 >= p + (p == 0) || c2 > c) e2++;"),
 ("Lemma 3: p <= 1 one step after the flip", C, "if (b > 2 || a > 3", "if (b > 1 || a > 3"),
 ("Theorem 4(b): the other parity", C, "((M >> a) - p) % 2 == 0);", "((M >> a) - p) % 2 != 0);"),
 ("Theorem 4(c): rotation by one cell", C, "if (q != rot(x, 1 << a)) ok = 0;", "if (q != rot(x, 1)) ok = 0;"),
 ("Lemma 8: W without (W1)", C, "if (m >= 5 && m % 3 == 2) return 1;", ""),
 ("Lemma 7: W without (W3)", W, " or n % B == 1 + B // 2:", ":"),
 ("Theorem 6: k* = 1 at the powers of 4", W, "return 2 if n.bit_length() % 2 == 1 else 1", "return 1"),
 ("Proposition 5: other binomial numbers", W, "binom_odd((M - i) * (r + 1), k)", "binom_odd((M - i) * r, k)"),
 ("definitions: a flip costs nothing", D, "if d + 1 < dB[y]:\n                        dB[y] = d + 1\n                        q.append((d + 1, y, 1))", "if d < dB[y]:\n                        dB[y] = d\n                        q.append((d, y, 1))"),
 ("Lemma 2, case of equality (4): not computed anywhere, so there is nothing to change", None, None, None),
]
def run():
    r = subprocess.run([sys.executable, "-B", "-m", "pytest", "proofs_26_all/test_26_all.py", "-q", "-p", "no:cacheprovider"], cwd=root, capture_output=True, text=True)
    return sorted(set(re.findall(r"FAILED \S+::(\w+)", r.stdout))), r.stdout.strip().split("\n")[-1]
print("unchanged:", run()[1].split(" in ")[0])
for name, f, a, b in MUT:
    if f is None: print(f"{name}"); continue
    path = os.path.join(P, f); s = open(path).read(); assert s.count(a) == 1, name
    open(path, "w").write(s.replace(a, b))
    try: failed, last = run()
    finally: open(path, "w").write(s)
    print(f"{name}: " + ("noticed by " + ", ".join(failed) if failed else "NOT NOTICED"), flush=True)
print("unchanged again:", run()[1].split(" in ")[0])
