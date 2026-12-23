"""mutate30.py -- do the author's tests (proofs_30/test_30.py) notice a wrong statement?  Works on a copy (argument 1: a folder that holds a copy of proofs_30/); every mutation changes one place of the document, of a script or of an output,
the test file runs, and the change is undone."""
import os, re, subprocess, sys
root = sys.argv[1]; P = os.path.join(root, "proofs_30"); D, R, C, O, G = "PROOF_30.md", "scripts/rule30.py", "scripts/orbit30.c", "out/orbit30.txt", "out/g1_30.txt"
MUT = [
 ("document, case v = 000: 1100 -> 1010", D, "1100 -> 1011,", "1100 -> 1010,"),
 ("document, kinds of blocks: the image of S", D, "| 1 0^(a-1) 1 0^(b-2) 1 |", "| 1 0^(a-1) 1 0^(b-1) 1 |"),
 ("document, (5): 'a block R or U'", D, "(5)  the block before a block P or U is a block R or S.", "(5)  the block before a block P or U is a block R or U."),
 ("document, (6): length 5 after an R", D, "has length 3 if the block before is an R, and length 5 if it is a P.", "has length 5 if the block before is an R, and length 3 if it is a P."),
 ("document, Section 2: w becomes its rotation by six cells", D, "So w becomes its rotation by eight cells", "So w becomes its rotation by six cells"),
 ("document, Lemma 2: three cycles of rotations of w", D, "or C is one of the four cycles of rotations of w.", "or C is one of the three cycles of rotations of w."),
 ("document, table of T_0", D, "| T_0 | 00 | 10 | 11 | 11 |", "| T_0 | 00 | 10 | 11 | 01 |"),
 ("document, the values of T_0 T_1", D, "Phi = T_0 T_1 sends 00, 01, 10, 11 to 11, 00, 10, 10.", "Phi = T_0 T_1 sends 00, 01, 10, 11 to 11, 00, 10, 11."),
 ("document, single flips: rotations of w differ in 2, 6 or 8 cells", D, "(4, 6 or 8 in twelve)", "(2, 6 or 8 in twelve)"),
 ("document, (10): n = 3 * 2^j for Q", D, "So if C' = Q, then n = 5 * 2^j", "So if C' = Q, then n = 3 * 2^j"),
 ("document, Theorem 1(b): k* = 1", D, "does not end on Q, then k* = 0.", "does not end on Q, then k* = 1."),
 ("document, Theorem 1(c): without the condition on w (not proved in the document)", D, " and the orbit of some flip of w does not end on a cycle of rotations of w, then k* = 0.", " then k* = 0."),
 ("document, Section 5, n = 10: the cells 0, 2 and 4", D, "for the cells 0, 2 and 3 they end on a cycle of length 15", "for the cells 0, 2 and 4 they end on a cycle of length 15"),
 ("document, Section 5, n = 24: another length", D, "| 24 | ends on a cycle of length 185 040", "| 24 | ends on a cycle of length 185 042"),
 ("document, Section 5, n = 48: nine and three", D, "ten end on cycles of this length, two on cycles", "nine end on cycles of this length, three on cycles"),
 ("document, Section 5, n = 5: codes 000, 010 and 111", D, "k_v = 1 for the codes 000, 010 and 101", "k_v = 1 for the codes 000, 010 and 111"),
 ("document, Section 6: graph up to n = 30", D, "| the same with an older program, `proofs_open_c/scripts/g1ring.c` | n = 3..24 |", "| the same with an older program, `proofs_open_c/scripts/g1ring.c` | n = 3..30 |"),
 ("document, Section 6: words of length 11 for 101", D, "for 101: 13)", "for 101: 11)"),
 ("document, Section 7: 41 of 49", D, "42 of 49", "41 of 49"),
 ("document: rules 86, 135 and 147", D, "The same holds for rules 86, 135 and 149", "The same holds for rules 86, 135 and 147"),
 ("rule30.py: rule 86", R, "RULE = 30", "RULE = 86"),
 ("rule30.py: Lemma 2 without Q", R, "    if n % 5 == 0:\n        out.add(frozenset(rotations(Q * (n // 5))))\n", ""),
 ("rule30.py: Lemma 2 without the cycles of w", R, "    if n % 12 == 0:\n", "    if n % 12 == 1:\n"),
 ("rule30.py: Lemma 2 for all n with words of length 11 for 101", R, "5: 13}", "5: 11}"),
 ("rule30.py: Lemma 3(a), the period never changes", R, "assert p[z] == p[x] or 2 * p[z] == p[x]", "assert p[z] == p[x]"),
 ("rule30.py: Lemma 3(b), two preimages", R, "assert step[z] == z and count[z] == 1", "assert step[z] == z and count[z] == 2"),
 ("rule30.py: single flips, period n/2", R, "[j + 1:]) == n for j in range(n))", "[j + 1:]) == n / 2 for j in range(n))"),
 ("rule30.py: Theorem 1 also at 5 * 2^k", R, "return n in (3, 5)", "return n in (3,)"),
 ("orbit30.c: another formula for F", C, "return left(x) ^ (x | right(x));", "return left(x) ^ (x & right(x));"),
 ("output: another length at n = 48", O, "orbit of e_0: cycle of length 3035918676", "orbit of e_0: cycle of length 3035918678"),
 ("output: 41 selected cycles at n = 24", G, "size=42", "size=41"),
]
def run():
    r = subprocess.run([sys.executable, "-B", "-m", "pytest", "proofs_30/test_30.py", "-q", "-p", "no:cacheprovider"], cwd=root, capture_output=True, text=True)
    return sorted(set(re.findall(r"FAILED \S+::(\w+)", r.stdout))), r.stdout.strip().split("\n")[-1]
print("unchanged:", run()[1].split(" in ")[0]); miss = 0
for name, f, a, b in MUT:
    path = os.path.join(P, f); s = open(path, encoding="utf-8").read(); assert s.count(a) == 1, (name, s.count(a))
    open(path, "w", encoding="utf-8").write(s.replace(a, b))
    try: failed, last = run()
    finally: open(path, "w", encoding="utf-8").write(s)
    miss += not failed; print(f"{name}: " + ("noticed by " + ", ".join(failed) if failed else "NOT NOTICED"), flush=True)
print("unchanged again:", run()[1].split(" in ")[0], f"; {len(MUT)} mutations, {len(MUT)-miss} noticed, {miss} not noticed")
