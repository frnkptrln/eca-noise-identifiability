"""compare.py -- done last: own outputs (out/) against the author's outputs (../proofs_26_all/out/), against Table A of ../proofs_open_c/PROOF_26.md,
against the k* that the repository had before (../data/ring_size/mechanisms.csv, ../data/fw_sweep.csv), and the lists of the document.
usage: compare.py [COMMIT]    with a commit, the document and the author's outputs are taken from there instead of the working tree"""
import csv, json, os, re, subprocess, sys
from waves_own import inW, wave
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(H)
REV = sys.argv[1] if len(sys.argv) > 1 else None
def rd(*p):
    if REV and p[0] == "proofs_26_all": return subprocess.run(["git", "-C", R, "show", REV + ":" + "/".join(p)], capture_output=True, text=True, check=True).stdout
    return open(os.path.join(R, *p)).read()
print("author's files:", "commit " + REV if REV else "working tree")
own, cur = {}, None
for line in rd("verify_26_all", "out", "cycles.txt").split("\n"):
    m = re.match(r"n=(\d+): cycles (\d+), periodic states \d+, cycles with 111 (\d+)", line)
    if m: cur = int(m.group(1)); own[cur] = [int(m.group(2)), int(m.group(3)), {}]
    m = re.match(r"\s+a=(\d+) M=(\d+) p=(\d+) \(chi (\d+)\): cycles (\d+)", line)
    if m:
        k = (int(m.group(3)), int(m.group(4))); own[cur][2][k] = own[cur][2].get(k, 0) + int(m.group(5))
aut = {int(a): [int(b), int(c), {(int(x), int(y)): int(z) for x, y, z in re.findall(r"\((\d+),(\d+)\):(\d+)", rest)}]
       for a, b, c, rest in re.findall(r"cycles n=(\d+) cycles=(\d+) with 111: (\d+)(.*)", rd("proofs_26_all", "out", "cycles.txt"))}
print("cycles.txt (cycles, with 111, (p, chi)):", "equal" if all(own[n] == aut[n] for n in aut) else "DIFFERENT", f"at n = {min(aut)}..{max(aut)}")
T = {}
for line in rd("proofs_open_c", "PROOF_26.md").split("\n"):
    m = re.match(r"\| (\d+)(?: = 2\^\d)? \| \d \| (\d+) \| \d+ \| \d+ \| (\d+) \| (.*?) \|", line)
    if m: T[int(m.group(1))] = [int(m.group(2)), int(m.group(3)), {int(a): int(b) for a, b in re.findall(r"(\d+): (\d+)", m.group(4))}]
def bychi(d):
    e = {}
    for (p, x), k in d.items(): e[x] = e.get(x, 0) + k
    return e
print("Table A (cycles, with 111, chi):", "equal" if all(T[n] == own[n][:2] + [bychi(own[n][2])] for n in T) else "DIFFERENT", "at n =", sorted(T))
e1 = {int(a): int(b) for a, b in re.findall(r"edges n=(\d+) .*?ending on a cycle with 111: (\d+)", rd("proofs_26_all", "out", "edges.txt"))}
e2 = {int(a): int(b) for a, b in re.findall(r"n=(\d+) part .*?at the cell 0: (\d+);", rd("verify_26_all", "out", "flips.txt"))}
e3 = {int(a): int(b) for a, b in re.findall(r"^n=(\d+): cycles(?:.|\n)*?flips that end on a cycle with 111: (\d+)", rd("verify_26_all", "out", "cycles.txt"), re.M)}
c = sorted(set(e1) & set(e2)); z = sorted(set(e1) - set(e2))
print("edges.txt (flips that end on a cycle with 111):", "equal" if all(e1[n] == e2[n] for n in c) else "DIFFERENT", "at n =", c,
      "; 0 in both (own number from cycles.txt):", all(e1[n] == e3[n] == 0 for n in z), "at n =", z)
d1 = {int(a): (int(b), int(c), [int(v) for v in k.split(",")]) for a, b, c, k in re.findall(r"n = +(\d+): +(\d+) cycles, +(\d+) selected, k_000 .. k_111 = \[(.*?)\]", rd("proofs_26_all", "out", "definitions.txt"))}
d2 = {int(a): (int(b), int(c), [int(v) for v in k.split()]) for a, b, c, k in re.findall(r"n=(\d+): cycles (\d+), .*?selected cycles (\d+) .*?\(000..111\) = ([\d ]+);", rd("verify_26_all", "out", "kv.txt"))}
print("definitions.txt (cycles, selected, all k_v):", "equal" if all(d1[n] == d2[n] for n in d1) else "DIFFERENT", f"at n = {min(d1)}..{max(d1)}")
def th(n):
    p2 = n & (n-1) == 0
    return 2 if p2 and n.bit_length() % 2 == 1 else 0 if inW(n) and not p2 else 1
print("Theorem 6 = own k* from the definitions:", all(max(d2[n][2]) == th(n) for n in d2), f"n = {min(d2)}..{max(d2)}")
a = {int(r["n"]): int(r["kstar"]) for r in csv.DictReader(open(os.path.join(R, "data", "ring_size", "mechanisms.csv"))) if r["rule"] == "26"}
b = {int(r["n"]): int(r["kstar"]) for r in csv.DictReader(open(os.path.join(R, "data", "fw_sweep.csv"))) if r["rule"] == "26"}
print("Theorem 6 = mechanisms.csv:", all(th(n) == k for n, k in a.items()), f"n = {min(a)}..{max(a)}; = fw_sweep.csv:", all(th(n) == k for n, k in b.items()), f"n = {min(b)}..{max(b)}")
w = rd("proofs_26_all", "out", "waves.txt")
print("waves.txt: number of admissible (n, a, p) with n < 1200:", re.search(r"waves tested: (\d+)", w).group(1), "own:", sum(1 for n in range(3, 1200) for a in range(12) for p in (1, 2) if wave(n, a, p)),
      "; list of W to 130:", json.loads("[" + re.search(r"n <= 130 in W: \[(.*?)\]", w).group(1) + "]") == [n for n in range(3, 131) if inW(n)],
      "; k* for n = 3..30:", all(th(int(n)) == v for n, v in json.loads(re.search(r"k\* for n = 3..30: (\{.*\})", w).group(1)).items()))
doc = rd("proofs_26_all", "PROOF_26_all.md")
print("document: list of the n <= 130 in W that are not 2 mod 3:", [int(v) for v in re.search(r"The n <= 130 in W that are not 2 mod 3 are ([\d, ]+)\.", doc).group(1).split(",")] == [n for n in range(3, 131) if inW(n) and n % 3 != 2],
      "; witnesses:", all("".join(str(wave(n, a, p)[0] >> i & 1) for i in range(n)) in doc for n, a, p in ((31, 1, 1), (37, 2, 1), (42, 1, 2))))
