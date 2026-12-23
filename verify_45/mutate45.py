"""mutate45.py -- do the author's tests (proofs_45/test_45.py) notice a wrong statement?  Works on a copy of the repository (argument 1); every mutation changes one place of the document, of a script, of the test or of an output,
the test file runs, and the change is undone."""
import os, re, subprocess, sys
root = sys.argv[1]; P = os.path.join(root, "proofs_45"); D, R, C, T, O = "PROOF_45.md", "scripts/rule45.py", "scripts/orbit45.c", "test_45.py", "out/orbit45.txt"
MUT = [
 ("document: a word in the case v = 111", D, "110000 -> 100110", "110000 -> 100010"),
 ("document: table of T_1", D, "| T_1 | 00 | 10 | 01 | 01 |", "| T_1 | 00 | 10 | 01 | 11 |"),
 ("document: the values of T_1 T_0", D, "T_1 T_0 sends 00, 01, 10, 11 to 01, 00, 01, 01", "T_1 T_0 sends 00, 01, 10, 11 to 01, 00, 01, 00"),
 ("document: steps of an orbit, n = 16", D, "after 81 steps", "after 82 steps"),
 ("document, n = 32: the true statement 'its rotation by one cell' instead of 'the same cycle'", D, "| the same cycle after 865 183 steps |", "| its rotation by one cell after 865 183 steps |"),
 ("document: rules 101, 75 and 90", D, "The same holds for rules 101, 75 and 89", "The same holds for rules 101, 75 and 90"),
 ("document, Lemma 2: 'two states of A'", D, "3 divides n and C consists of a state of A or is B.", "3 divides n and C consists of two states of A or is B."),
 ("document, Section 5: the condition for halving without '1 +'", D, "x_(i+p(x)/2) = 1 + x_i on the cells", "x_(i+p(x)/2) = x_i on the cells"),
 ("document, Section 7: 4408 of 4411", D, "4409 of 4411", "4408 of 4411"),
 ("rule45.py: rule 75", R, "RULE = 45", "RULE = 75"),
 ("rule45.py: rule 61 (100 -> 1)", R, "RULE = 45", "RULE = 61"),
 ("Lemma 2 without B", R, " | {frozenset(word(w) * (n // 3) for w in ('011', '110', '101'))}", ""),
 ("Lemma 2 for all n: words of length 7 for 111", R, "length = 9 if v == 7 else 7", "length = 7"),
 ("Lemma 3(a): the period never changes", R, "assert p[z] == p[x] or 2 * p[z] == p[x]", "assert p[z] == p[x]"),
 ("Lemma 3: two preimages of 1", R, "(3 if n % 2 == 0 else 1)", "(2 if n % 2 == 0 else 1)"),
 ("Lemma 3(b): two preimages", R, "assert fixed == 1 and period(z) == 3", "assert fixed == 2 and period(z) == 3"),
 ("Theorem 1: also for powers of two", R, "    if n & n - 1:\n        assert all(full)", "    if True:\n        assert all(full)"),
 ("orbit45.c: another formula for F", C, "return (left(x) ^ (x | ~right(x))) & full;", "return (left(x) ^ (x | right(x))) & full;"),
 ("orbit45.c: steps counted from 1", C, "before = 0;", "before = 1;"),
 ("test: halving at a quarter of the period", T, "w[(i + p // 2) % n]", "w[(i + p // 4) % n]"),
 ("test: halving without the alternating states (they satisfy the other condition, so this is the same statement)", T, "(w in (word('01') * (n // 2), word('10') * (n // 2)) or any(", "(any("),
 ("output: another length, n = 32", O, "cycle of length 26636800 after 2205592", "cycle of length 26636802 after 2205592"),
]
def run():
    r = subprocess.run([sys.executable, "-B", "-m", "pytest", "proofs_45/test_45.py", "-q", "-p", "no:cacheprovider"], cwd=root, capture_output=True, text=True)
    return sorted(set(re.findall(r"FAILED \S+::(\w+)", r.stdout))), r.stdout.strip().split("\n")[-1]
print("unchanged:", run()[1].split(" in ")[0]); miss = 0
for name, f, a, b in MUT:
    path = os.path.join(P, f); s = open(path, encoding="utf-8").read(); assert s.count(a) == 1, (name, s.count(a))
    open(path, "w", encoding="utf-8").write(s.replace(a, b))
    try: failed, last = run()
    finally: open(path, "w", encoding="utf-8").write(s)
    miss += not failed; print(f"{name}: " + ("noticed by " + ", ".join(failed) if failed else "NOT NOTICED"), flush=True)
print("unchanged again:", run()[1].split(" in ")[0], f"; {len(MUT)} mutations, {len(MUT)-miss} noticed, {miss} not noticed")
