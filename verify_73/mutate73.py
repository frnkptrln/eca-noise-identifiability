"""mutate73.py -- do the author's tests (proofs_73/test_73.py) notice a wrong statement?  Works on a copy of the repository (argument 1); every mutation changes one place of the document, of a script or of an
output file, the test file runs, and the change is undone."""
import os, re, subprocess, sys
root = sys.argv[1]; P = os.path.join(root, "proofs_73"); D, R, U, T, O = "PROOF_73.md", "scripts/rule73.py", "scripts/uniform73.py", "scripts/tree73.cpp", "out/tree73.txt"
MUT = [
 ("document, table row (c): a wrong word in the orbit", D, "| 000100, 010000, 000110 | windows (3,1) |", "| 000100, 010010, 000110 | windows (3,1) |"),
 ("document, table row (a): the wrong cell", D, "| (a) | 01100, 2 |", "| (a) | 01100, 3 |"),
 ("document, table row (c): wrong windows in the last column", D, "| 000100, 010000, 000110 | windows (3,1) |", "| 000100, 010000, 000110 | windows (1,3) |"),
 ("document, table row (b): a wrong cycle in the last column", D, "| {000000, 011110, 010010} |", "| {000000, 011110, 010000} |"),
 ("document, opposite phases: a wrong word", D, "00000010, 01111000, 01001010,", "00000010, 01111000, 01001000,"),
 ("document, table H: one entry", D, "| 3 | 0 | 1 | 1 |", "| 3 | 0 | 0 | 1 |"),
 ("document, 6.6: orbit for n = 12", D, "000011111000", "000011110000"),
 ("document, Lemma 8(b): another word of D_6", D, "one of the words (2 4 2 4 ... 2 4) and (1 1 1 3 ... 1 1 1 3)", "one of the words (1 5 1 5 ... 1 5) and (1 1 1 3 ... 1 1 1 3)"),
 ("document, Section 8: other seeds that end on the uniform cycle", D, "at n = 4, 5, 6, 12, 13, and at no other", "at n = 4, 5, 6, 12, and at no other"),
 ("rule73.py: rule 109", R, "RULE = 73", "RULE = 109"),
 ("rule73.py: rule 201 (111 -> 1)", R, "RULE = 73", "RULE = 201"),
 ("uniform73.py: rule 109", U, "RULE = 73", "RULE = 109"),
 ("Lemma 2: windows of length 3 instead of 4 excluded", R, "assert 4 not in lengths", "assert 3 not in lengths"),
 ("Lemma 3(c): the fourth cell instead of the third", R, "('00 11 00', 3, '000 11 0')", "('00 11 00', 4, '000 11 0')"),
 ("Lemma 4: the number of T-cycles", R, "(3 if n % 3 == 0 else n)", "n"),
 ("6.1: the other seed", U, "[0 if n % 4 == 1 else 1]", "[1 if n % 4 == 1 else 0]"),
 ("Lemma 6: up to t = 4K (true: the formula holds up to t = 4K)", U, "for t in range(n // 2 - 2):\n        assert x == formula(n, t), (n, t)\n        if t < n // 2 - 3:", "for t in range(n // 2 + 1):\n        assert x == formula(n, t), (n, t)\n        if t < n // 2:"),
 ("Lemma 6: up to t = 4K + 1 (false)", U, "for t in range(n // 2 - 2):\n        assert x == formula(n, t), (n, t)\n        if t < n // 2 - 3:", "for t in range(n // 2 + 2):\n        assert x == formula(n, t), (n, t)\n        if t < n // 2 + 1:"),
 ("Lemma 7 without (R1)", U, "if k == 1 and s[0] or any(s[i] and s[(i + 1) % k] for i in range(k)):", "if False:"),
 ("Lemma 7 without (R2)", U, "any(g[i] == 'J' and any(near[i]) for i in range(k)) or ", ""),
 ("Lemma 7 without (R3)", U, " or any(g[i] == 1 and not any(near[i]) for i in range(k)):", ":"),
 ("Lemma 8(a): D_2 empty for 3 not dividing N", U, "assert N % 3 == 0 or len(out) <= 2", "assert N % 3 == 0 or len(out) <= 1"),
 ("Lemma 8(b): D_5 empty for odd M", U, "assert N % 6 != 3 or len(out) <= 5", "assert N % 6 != 3 or len(out) <= 4"),
 ("6.6: tree73.cpp without the condition 'odd state' (true for the largest depth at n = 12, 36, 60; only the counts change)", T, "return i % 2 == 0 ? (a || !b) : (b || !a);", "return true;"),
 ("6.6: tree73.cpp with rule 109", T, "return 73 >>", "return 109 >>"),
 ("output: another largest depth", O, "largest depth 8; e_0 has a depth: no\nn=60", "largest depth 9; e_0 has a depth: no\nn=60"),
]
def run():
    r = subprocess.run([sys.executable, "-B", "-m", "pytest", "proofs_73/test_73.py", "-q", "-p", "no:cacheprovider"], cwd=root, capture_output=True, text=True)
    return sorted(set(re.findall(r"FAILED \S+::(\w+)", r.stdout))), r.stdout.strip().split("\n")[-1]
print("unchanged:", run()[1].split(" in ")[0]); miss = 0
for name, f, a, b in MUT:
    path = os.path.join(P, f); s = open(path, encoding="utf-8").read(); assert s.count(a) == 1, (name, s.count(a))
    open(path, "w", encoding="utf-8").write(s.replace(a, b))
    try: failed, last = run()
    finally: open(path, "w", encoding="utf-8").write(s)
    miss += not failed; print(f"{name}: " + ("noticed by " + ", ".join(failed) if failed else "NOT NOTICED"), flush=True)
print("unchanged again:", run()[1].split(" in ")[0], f"; {len(MUT)} mutations, {len(MUT)-miss} noticed, {miss} not noticed")
