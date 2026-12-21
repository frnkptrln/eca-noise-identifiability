#!/usr/bin/env python3
"""Numbers and the table of ring_size_paper.tex, from the data files of the repository.

Reads (never writes) these files, paths relative to the repository root:
  data/ring_size/mechanisms.csv                 k*, k_c, cycles, ... for the 13 switching classes, n = 8..22
                                                 (no record for rule 154 at n = 22)
  data/fw_sweep.csv                             k* and k_c for all classes, n = 4..20 (used for n = 4..7)
  verify_ring_size/phase2/out/v154_n22.json     rule 154 at n = 22, computed by the verification
  proofs_94_26/out/g1_26.jsonl                  rule 26, even n: cycles by kind, k_c from the definitions (n = 4, 8, 16)
  proofs_94_26/out/g1_classes_94.jsonl          rule 94, 3 not dividing n: closed class, cycles without 101
  data/ring_size/crystal_radius.csv             can one flip leave the crystal (rule 94 at n = 3)
  proofs_43_142/out/zhu_richard_154.json        the two values quoted from Zhu and Richard, arXiv:2610.10967 (rule 154)
  literature_addendum.md                        record of the reading of that text: the bound and the range of n of the
                                                 quoted sentence (section A1), the two printed values (update of
                                                 20 November 2026).  A document, not a data file: the numbers of a
                                                 cited text enter the paper from the record of its reading.
  proofs_open_c/out/g1/g1_R_N.txt                one-flip graph of rule R on N cells from all 2^N states: closed classes
                                                 with their sizes and codes (rules 22, 26, 37, 45, 73, 122; used for
                                                 N = 23..30, compared with mechanisms.csv for N = 8..22; rule 122 from N = 3)
  data/ring_size/seed_orbits.csv                 the orbit of a single one (used for rule 122, odd n)
  proofs_open_c/out/r22/dist22.txt               rule 22, n = 3..30: R(n), is the zero state the whole closed class, codes
  proofs_open_c/out/r26/analyze26_nN.txt         rule 26, even n = 6..30: does a cycle with 111 lie in the closed class
  proofs_open_c/out/r26/search64_*.txt           rule 26 on 64 cells: the complete check of one condition and two searches
  lean/lean-toolchain, lean/lakefile.lean        the versions of Lean and of Mathlib

Writes, into the folder of this script (or --outdir):
  numbers.tex       one \\newcommand per number used in the text
  table_kstar.tex   the body of Table 1
  numbers.json      every number with the file, row and field it comes from (read by test_paper.py)

The "theorem" rows of the table evaluate the statements of the paper (function theorem_value); they are not data.
Usage: python make_numbers.py [--outdir DIR]
"""
import argparse
import csv
import itertools
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MECH = "data/ring_size/mechanisms.csv"
SWEEP = "data/fw_sweep.csv"
V154 = "verify_ring_size/phase2/out/v154_n22.json"
G26 = "proofs_94_26/out/g1_26.jsonl"
G94 = "proofs_94_26/out/g1_classes_94.jsonl"
CRYSTAL = "data/ring_size/crystal_radius.csv"
ZR = "proofs_43_142/out/zhu_richard_154.json"
ADDENDUM = "literature_addendum.md"
CODES = ["000", "001", "010", "011", "100", "101", "110", "111"]      # code number 4a + 2b + c -> word abc

RULES = [154, 43, 142, 94, 26]                 # the rules of the theorems, in the order of the paper
OPEN = [35, 37, 45, 73, 122, 22, 60, 90]       # the classes of the section on open cases: all classes of MECH
                                               # that are not in RULES (asserted in build)
SEEDS = "data/ring_size/seed_orbits.csv"
G1C = "proofs_open_c/out/g1"                   # computations of 15 December 2026 (proofs_open_c/), up to 30 cells
DIST22 = "proofs_open_c/out/r22/dist22.txt"
R26C = "proofs_open_c/out/r26"
NS = list(range(4, 23))                        # ring sizes of the table
THM_LABEL = {154: r"Thm.~\ref{154:thm:main}", 43: r"Thm.~\ref{43:thm:main}", 142: r"Thm.~\ref{43:thm:main}",
             94: r"Cor.~\ref{94:cor:all}", 26: r"Sect.~\ref{sec:26}, Thm.~\ref{26:thm:six}"}
WORDS = {4: "Four", 8: "Eight", 16: "Sixteen", 22: "TwentyTwo", 26: "TwentySix", 35: "ThirtyFive", 37: "ThirtySeven",
         45: "FortyFive", 73: "SeventyThree", 122: "OneTwentyTwo", 154: "OneFiftyFour", 94: "NinetyFour",
         43: "FortyThree", 142: "OneFortyTwo", 60: "Sixty", 90: "Ninety"}


def read_csv(rel):
    with open(os.path.join(ROOT, rel), newline="") as fh:
        return list(csv.DictReader(fh))


def read_jsonl(rel):
    with open(os.path.join(ROOT, rel)) as fh:
        return {int(r["n"]): r for r in (json.loads(line) for line in fh if line.strip())}


def is_pow2(n):
    return n >= 1 and n & (n - 1) == 0


def theorem_value(rule, n):
    """What the statements of the paper give for k* (a set of possible values), or None if they give nothing.

    154: Theorem 154:thm:main, every n >= 3.
    43, 142: Theorem 43:thm:main, every n >= 4.
    94: Corollary 94:cor:all, every n >= 3: 1 if 3 | n or n = 4, otherwise 0.
    26: Theorem 26:thm:main and Proposition 26:prop:indices.  n = 2^k >= 8: k* is 1 or 2, and 1 if k is odd.
        n = 4: only S = {{0}}, hence k* >= 1 (Lemma lem:kzero).  n = 2 (mod 6), not a power of two: 0
        (Theorem 26:thm:six).  Other n: no value.
    """
    if rule == 154 and n >= 3:
        return {1} if is_pow2(n) else {0}
    if rule in (43, 142) and n >= 4:
        return {1} if n % 4 == 0 else {0}
    if rule == 94 and n >= 3:
        return {1} if n % 3 == 0 or n == 4 else {0}
    if rule == 26 and is_pow2(n):
        if n >= 8:
            return {1} if (n.bit_length() - 1) % 2 == 1 else {1, 2}
        if n == 4:
            return "ge1"
    if rule == 26 and n % 6 == 2 and not is_pow2(n):
        return {0}
    return None


def g1_file(rule, n):
    """One output file of proofs_open_c/out/g1: closed classes as (size, codes), and the flags of the special states."""
    path = os.path.join(ROOT, G1C, f"g1_{rule}_{n}.txt")
    if not os.path.exists(path):
        return None
    closed, flags = [], {}
    with open(path) as fh:
        for line in fh:
            hit = re.match(r"closed_class_\d+: scc=\d+ size=(\d+) codes=(\d*)$", line.strip())
            if hit:
                closed.append((int(hit[1]), hit[2]))
            elif line.startswith("special_"):
                name, rest = line.split(":")
                flags[name[8:]] = dict(kv.split("=") for kv in rest.split())
            elif "=" in line:
                key, val = line.strip().split("=")
                flags[key] = val
    assert flags["rule"] == str(rule) and flags["n"] == str(n) and int(flags["closed_classes"]) == len(closed), path
    return {"closed": closed, **flags}


def g1_kstar_zero(rule, n):
    """k* = 0 or not, from the one-flip graph: one closed class K, so Sel = K (Theorem A), and k* = 0 iff the states of K
    contain all eight codes (Lemma lem:kzero)."""
    g = g1_file(rule, n)
    assert g is not None and len(g["closed"]) == 1, (rule, n)
    return g["closed"][0][1] == "01234567"


def load():
    """k*[(rule, n)] -> (value, source file, description of the row); k_c likewise."""
    kstar, kc, extra = {}, {}, {}
    for row in read_csv(SWEEP):
        r, n = int(row["rule"]), int(row["n"])
        if n <= 7:
            kstar[(r, n)] = (int(row["kstar"]), SWEEP, f"rule={r}, n={n}, field kstar")
            kc[(r, n)] = (row["k_c"], SWEEP, f"rule={r}, n={n}, field k_c")
    for row in read_csv(MECH):
        r, n = int(row["rule"]), int(row["n"])
        kstar[(r, n)] = (int(float(row["kstar"])), MECH, f"rule={r}, n={n}, field kstar")
        kc[(r, n)] = (row["k_c"], MECH, f"rule={r}, n={n}, field k_c")
        extra[(r, n)] = row
    with open(os.path.join(ROOT, V154)) as fh:
        j = json.load(fh)
    assert j["rule"] == 154 and j["n"] == 22
    assert (154, 22) not in kstar, "mechanisms.csv now has rule 154 at n = 22: drop the special case"
    kstar[(154, 22)] = (int(j["kstar"]), V154, "field kstar")
    return kstar, kc, extra


def fmt_thm(v):
    if v is None:
        return "--"
    if v == "ge1":
        return r"$\ge$1"
    return "/".join(str(a) for a in sorted(v))


def agrees(v, data):
    if v is None:
        return None
    if v == "ge1":
        return data >= 1
    return data in v


def nlist(ns):
    return ", ".join(str(a) for a in ns) if ns else "none"


def build():
    kstar, kc, extra = load()
    numbers = []          # (macro, value as typeset, source file, row/field)

    def num(macro, value, src, where):
        assert macro.isalpha(), macro
        numbers.append({"macro": macro, "value": str(value), "file": src, "where": where})

    # ---- Table 1
    lines = []
    compared = agree = uncovered = 0
    cells = []
    for r in RULES:
        data_cells, thm_cells = [], []
        for n in NS:
            val, src, where = kstar[(r, n)]
            mark = r"$^\dagger$" if src == V154 else ""
            data_cells.append(f"{val}{mark}")
            tv = theorem_value(r, n)
            thm_cells.append(fmt_thm(tv))
            ok = agrees(tv, val)
            if ok is None:
                uncovered += 1
            else:
                compared += 1
                agree += bool(ok)
            cells.append({"rule": r, "n": n, "data": val, "file": src, "where": where, "theorem": fmt_thm(tv),
                          "agree": ok})
        lines.append(f"{r} & computed & " + " & ".join(data_cells) + r" \\")
        lines.append(rf" & {THM_LABEL[r]} & " + " & ".join(thm_cells) + r" \\")
        lines.append(r"\hline")
    head = r"rule & & " + " & ".join(str(n) for n in NS) + r" \\"
    table = "\n".join([r"\begin{tabular}{@{}rl*{" + str(len(NS)) + r"}{c}@{}}", r"\hline", head, r"\hline"] + lines
                      + [r"\end{tabular}"]) + "\n"
    num("TableNmin", NS[0], "-", "first ring size of Table 1")
    num("TableNmax", NS[-1], "-", "last ring size of Table 1")
    num("TableSweepNmax", 7, SWEEP, "ring sizes 4..7 of Table 1 are taken from this file")
    num("TableMechNmin", 8, MECH, "smallest n of the file")
    assert max(int(r["n"]) for r in read_csv(SWEEP)) >= 7 and min(int(r["n"]) for r in read_csv(SWEEP)) <= 4
    num("TableCells", len(RULES) * len(NS), "-", "cells of Table 1")
    num("TableCompared", compared, "table", "cells for which the theorems give a value")
    num("TableAgree", agree, "table", "of these, cells whose computed value is admitted by the theorems")

    # ---- rule 26: the computed values quoted in the section on rule 26 (from the outputs of proofs_94_26)
    claims = []           # statements without a number that the text takes from a data file

    def claim(key, ok, src, where, text):
        assert ok, (key, text)
        claims.append({"key": key, "holds": bool(ok), "file": src, "where": where, "statement": text})

    g26 = read_jsonl(G26)
    r4, r16, r22 = g26[4], g26[16], g26[22]
    num("TwentySixFourCycles", r4["cycles"], G26, "n=4, field cycles")
    num("TwentySixFourKv", ", ".join(str(a) for a in r4["k_c_from_the_definition"]), G26,
        "n=4, field k_c_from_the_definition (codes 000, 001, ..., 111)")
    num("KstarTwentySixAtFour", max(r4["k_c_from_the_definition"]), G26, "n=4, maximum of k_c_from_the_definition")
    num("KsevenTwentySixAtSixteen", r16["k_c_from_the_definition"][7], G26,
        "n=16, field k_c_from_the_definition, entry of code 111")
    num("KstarTwentySixAtSixteen", max(r16["k_c_from_the_definition"]), G26,
        "n=16, maximum of k_c_from_the_definition")
    reach, of = r16["cycles_with_111_reachable_from_T2"].split(" of ")
    assert int(of) == r16["cycles_by_kind"]["with_111"]
    num("TwentySixSixteenWith", int(of), G26, "n=16, field cycles_by_kind, entry with_111")
    num("TwentySixSixteenReach", int(reach), G26, "n=16, field cycles_with_111_reachable_from_T2")
    num("TwentySixSixteenCarrier", r16["cycles_with_111_through_a_carrier_word"], G26,
        "n=16, field cycles_with_111_through_a_carrier_word")
    claim("26_n16_not_only_carriers",
          r16["cycles_with_111_through_a_carrier_word"] < r16["cycles_by_kind"]["with_111"], G26,
          "n=16, fields cycles_by_kind and cycles_with_111_through_a_carrier_word",
          "at n = 16 some cycle that contains 111 does not pass through a carrier word")
    chi22 = sorted(r22["c_of_cycles_with_111"])
    num("TwentySixTwentyTwoChi", " and ".join(str(a) for a in chi22), G26, "n=22, field c_of_cycles_with_111")
    claim("26_n22_chi_below_n_over_3", 3 * min(chi22) < 22, G26, "n=22, field c_of_cycles_with_111",
          "at n = 22 some cycle that contains 111 has chi < n/3")
    for n in (4, 16):                                  # the same values in the files of the study
        assert kstar[(26, n)][0] == max(g26[n]["k_c_from_the_definition"])
        assert [int(a) for a in kc[(26, n)][0].split("-")] == g26[n]["k_c_from_the_definition"]

    # ---- the computations of 15 December 2026 (proofs_open_c/): largest ring size, and the study's file as a check
    ext = max(n for n in range(3, 64) if all(g1_file(r, n) is not None for r in (22, 26, 37, 45, 73, 94, 122)))
    num("ExtNmax", ext, G1C, "largest n with an output file for each of the rules 22, 26, 37, 45, 73, 94, 122")
    for r in (22, 26, 37, 45, 73, 122):                # n = 8..22: the two computations agree on "k* = 0 or not"
        for n in range(8, 23):
            assert g1_kstar_zero(r, n) == (kstar[(r, n)][0] == 0), (r, n)

    # rule 26, even n that is not a power of two: k* = 0 iff a cycle with 111 lies in the closed class
    # (Proposition 26:prop:even); n = 6..30 from analyze26_nN.txt, compared with the closed class of g1_26_N.txt
    in_k = {}
    for n in range(6, ext + 1, 2):
        if is_pow2(n):
            continue
        rel = f"{R26C}/analyze26_n{n}.txt"
        with open(os.path.join(ROOT, rel)) as fh:
            res = [ln.split() for ln in fh if ln.startswith("RESULT")]
        assert len(res) == 1 and res[0][1:3] == [f"n={n}", "power_of_two=False"], rel
        in_k[n] = dict(kv.split("=") for kv in res[0][1:])["cycle_with_111_in_closed_class"] == "True"
        if n >= 8:
            assert in_k[n] == g1_kstar_zero(26, n), n
    num("TwentySixEvenZero", nlist([n for n in in_k if in_k[n]]), f"{R26C}/analyze26_nN.txt",
        "even N in 6..30 not a power of two, line RESULT, cycle_with_111_in_closed_class=True")
    num("TwentySixEvenPos", nlist([n for n in in_k if not in_k[n]]), f"{R26C}/analyze26_nN.txt",
        "even N in 6..30 not a power of two, line RESULT, cycle_with_111_in_closed_class=False")
    claim("26_n22_and_n10_same_residue", in_k[22] and not in_k[10] and 22 % 6 == 10 % 6 == 4, f"{R26C}/analyze26_nN.txt",
          "N=10 and N=22, line RESULT", "at n = 22 a cycle with 111 lies in the closed class, at n = 10 none does; both "
          "are 4 modulo 6")

    # rule 26 on 64 cells
    def summary(name):
        with open(os.path.join(ROOT, R26C, name)) as fh:
            lines = [ln.split()[1:] for ln in fh if ln.startswith("SUMMARY")]
        assert len(lines) == 1, name
        return dict(kv.split("=") for kv in lines[0])
    seed, rand, dom2 = (summary(f"search64_{x}.txt") for x in ("seed2", "domrand_s23", "dom2_f3"))
    num("SixtyFourSeedStates", seed["orbits"], f"{R26C}/search64_seed2.txt", "line SUMMARY, field orbits")
    num("SixtyFourRandomFlips", f"{int(rand['orbits']):,}".replace(",", r"\,"), f"{R26C}/search64_domrand_s23.txt",
        "line SUMMARY, field orbits")
    num("SixtyFourTwoDomainFlips", f"{int(dom2['orbits']):,}".replace(",", r"\,"), f"{R26C}/search64_dom2_f3.txt",
        "line SUMMARY, field orbits")
    claim("26_n64_nothing_found", all(d["n"] == "64" and d["ends_on_111"] == "0" and d["undetermined"] == "0"
                                      for d in (seed, rand, dom2)) and dom2["fmax"] == "3" and dom2["not_domain"] == "0"
          and int(seed["orbits"]) == (64 // 2 + 1) * 64 and int(rand["orbits"]) == int(rand["samples"]) * 64
          and int(dom2["orbits"]) == int(dom2["domain_states"]) * 64, f"{R26C}/search64_*.txt", "lines SUMMARY",
          "at n = 64 none of the followed orbits ends on a cycle with 111; the first file has all states F^t(e_0) + e_j "
          "with t = 0..32, the second all 64 flips of each random domain state, the third all 64 flips of each domain "
          "state with two domains and at most 3 ones on free cells")

    # ---- rule 94: n = 3, 4 and the cycles without 101
    g94 = read_jsonl(G94)
    q4 = g94[4]
    num("NinetyFourFourClosed", len(q4["closed_classes"]), G94, "n=4, number of entries of closed_classes")
    num("NinetyFourFourClassSize", q4["closed_classes"][0], G94, "n=4, field closed_classes")
    num("NinetyFourFourCodes", " and ".join(rf"$\code{{{CODES[c]}}}$" for c in q4["codes_on_K"]), G94,
        "n=4, field codes_on_K")
    claim("94_n4_class_is_block_words",
          q4["block_words"] == q4["closed_classes"][0] and q4["block_words_all_in_K"], G94,
          "n=4, fields block_words, block_words_all_in_K, closed_classes",
          "at n = 4 the closed class consists of the block words")
    num("KstarNinetyFourAtFour", kstar[(94, 4)][0], SWEEP, "rule=94, n=4, field kstar")
    rad = [r for r in read_csv(CRYSTAL) if r["rule"] == "94" and r["n"] == "3"]
    claim("94_n3_flip_leaves_crystal", len(rad) == 1 and rad[0]["radius_ge2"] == "0", CRYSTAL,
          "rule=94, n=3, field radius_ge2", "at n = 3 a single flip can leave the crystal phase")
    parts = []
    for n in (10, 14, 20, 22):
        q = g94[n]
        doubled = q["cycles_without_101"] - 1                      # all cycles without 101 except {0}
        in_k = q["cycles_without_101_in_K"] - int(q["zero_state_in_K"])
        parts.append(f"{in_k} of {doubled} at $n={n}$")
    num("NinetyFourDoubledInK", ", ".join(parts[:-1]) + " and " + parts[-1], G94,
        "n=10,14,20,22: fields cycles_without_101, cycles_without_101_in_K, zero_state_in_K")
    claim("94_doubled_in_K_as_the_theorem_says",
          all(g94[n]["cycles_without_101_in_K"] - int(g94[n]["zero_state_in_K"]) == (n // 2 if n % 6 == 2 else 0)
              for n in (10, 14, 20, 22)), G94, "n=10,14,20,22: as for NinetyFourDoubledInK",
          "the numbers of cycles of doubled words in K are those of Theorem 94:thm:emptyK(d)")

    # ---- the classes of the section on open cases: where k* >= 1 in the computed range
    for r in (35, 60, 90):                             # settled classes: the range of the study
        pos = [n for n in range(8, 23) if kstar[(r, n)][0] >= 1]
        num(f"Kpos{WORDS[r]}", nlist(pos), MECH, f"rule={r}, the n in 8..22 with kstar >= 1")
    both = f"{MECH}; {G1C}/g1_R_N.txt"                 # n = 8..22 from the first, n = 23..30 from the second source
    zero = {}                                          # (rule, n) -> is k* = 0; no entry if not computed
    for r in (37, 45, 73):
        for n in range(8, ext + 1):
            if n <= 22:
                zero[(r, n)] = kstar[(r, n)][0] == 0
            elif g1_file(r, n) is not None:
                zero[(r, n)] = g1_kstar_zero(r, n)
    missing = [n for n in range(8, ext + 1) if (45, n) not in zero]
    assert all(n % 2 == 1 for n in missing) and all((r, n) in zero for r in (37, 73) for n in range(8, ext + 1))
    num("FortyFiveNotComputed", nlist(missing), G1C, "rule 45: the N in 8..30 without a file g1_45_N.txt")
    for r in (45, 73):
        num(f"Kpos{WORDS[r]}", nlist([n for n in range(8, ext + 1) if zero.get((r, n)) is False]), both,
            f"rule {r}: the n in 8..30 with kstar >= 1, resp. with a code missing on the closed class")
    # rule 22, n = 3..30
    rows = {}
    with open(os.path.join(ROOT, DIST22)) as fh:
        head = fh.readline().split()
        for ln in fh:
            if ln.split()[0].isdigit():
                rows[int(ln.split()[0])] = dict(zip(head, ln.split()))
    assert sorted(rows) == list(range(3, ext + 1))
    alone = [n for n in rows if rows[n]["zero_alone"] == "True"]
    assert all((rows[n]["codes_on_K_all"] == "True") == (n not in alone) for n in rows)
    assert all((kstar[(22, n)][0] >= 1) == (n in alone) for n in range(4, 23))
    assert all(g1_kstar_zero(22, n) == (n not in alone) for n in range(8, ext + 1))
    num("KposTwentyTwo", nlist(alone), DIST22,
        "the n in 3..30 with codes_on_K_all = False, which are those with zero_alone = True")
    claim("22_R_holds", all(rows[n]["R(n)"] == "True" for n in rows), DIST22, "n=3..30, column R(n)",
          "R(n) holds for 3 <= n <= 30")
    claim("22_returns_outside_the_families", 5 in alone and not any(5 == 2 ** k - d for k in range(2, 8) for d in (0, 1, 2)),
          DIST22, "n=5", "the orbit of a single one reaches the zero state at n = 5, which is not of the form 2^k, "
          "2^k - 1 or 2^k - 2")
    # classes 60 and 90: the value of k* and the number of cycles at the n with k* >= 1
    cyc = set()
    for r in (60, 90):
        pos = [n for n in range(8, 23) if kstar[(r, n)][0] >= 1]
        vals = {kstar[(r, n)][0] for n in pos}
        assert len(vals) == 1, (r, vals)
        num(f"Kstar{WORDS[r]}Pos", vals.pop(), MECH, f"rule={r}, field kstar at the n in 8..22 with kstar >= 1")
        cyc |= {int(float(extra[(r, n)]["cycles"])) for n in pos}
        claim(f"{r}_only_cycle_is_zero_state",
              all(int(float(extra[(r, n)]["cycles"])) == 1 and int(float(extra[(r, n)]["n_selected"])) == 1
                  and extra[(r, n)]["selected_cover"] == "0" and extra[(r, n)]["selected_spatial_periods"] == "1"
                  and extra[(r, n)]["selected_temporal_periods"] == "1" for n in pos), MECH,
              f"rule={r}, the n in 8..22 with kstar >= 1: fields cycles, n_selected, selected_cover, "
              "selected_spatial_periods, selected_temporal_periods",
              f"class {r}: at the n of the range with k* >= 1 there is one cycle, a fixed point of spatial period 1 "
              "that contains the code 000 only, i.e. the zero state")
        claim(f"{r}_kpos_are_the_powers_of_two", pos == [n for n in range(8, 23) if is_pow2(n)], MECH,
              f"rule={r}, field kstar", f"class {r}: k* >= 1 exactly at the powers of two of the range")
    assert len(cyc) == 1, cyc
    num("CyclesSixtyNinetyPos", cyc.pop(), MECH, "rule=60 and rule=90, field cycles at the n in 8..22 with kstar >= 1")
    num("KzeroThirtySeven", nlist([n for n in range(8, ext + 1) if zero[(37, n)]]), both,
        "rule 37: the n in 8..30 with kstar = 0, resp. with all eight codes on the closed class")
    claim("37_residues", all(zero[(37, n)] == (n % 6 in (0, 5)) for n in range(8, ext + 1)), both, "rule 37, n = 8..30",
          "in the computed range k* = 0 iff n = 0 or 5 (mod 6)")
    # rule 122 (k* <= 1 by Theorem 122:thm:kst)
    g122 = {n: g1_file(122, n) for n in range(3, ext + 1)}
    even = range(4, ext + 1, 2)
    num("KzeroOneTwentyTwo", nlist([n for n in even if g1_kstar_zero(122, n)]), f"{G1C}/g1_122_N.txt",
        "even N in 4..30 with all eight codes on the closed class")
    num("KoneOneTwentyTwo", nlist([n for n in even if not g1_kstar_zero(122, n)]), f"{G1C}/g1_122_N.txt",
        "even N in 4..30 with a code missing on the closed class")
    cb = {n: g122[n]["cb_odd"]["closed"] == "1" == g122[n]["cb_odd"]["periodic"] for n in even}
    num("CheckerboardNotSelected", nlist([n for n in even if not cb[n]]), f"{G1C}/g1_122_N.txt",
        "even N in 4..30, line special_cb_odd: closed=0")
    claim("122_checkerboard_not_sufficient", any(cb[n] and not g1_kstar_zero(122, n) for n in even)
          and all(cb[n] for n in even if g1_kstar_zero(122, n)), f"{G1C}/g1_122_N.txt", "even N in 4..30",
          "the checkerboard cycle is selected at some even n with k* = 1, and at every even n with k* = 0")
    only_zero = [n for n in range(3, ext + 1, 2) if g122[n]["closed"] == [(1, "0")]]
    assert g122[3]["cycles"] == "1" and only_zero[0] == 3 and all(is_pow2(n + 1) for n in only_zero)
    num("ZeroOnlyOneTwentyTwo", nlist(only_zero[1:]), f"{G1C}/g1_122_N.txt",
        "odd N in 5..30 whose closed class has one cycle with the code 000 only")
    with open(os.path.join(ROOT, SEEDS), newline="") as fh:              # the orbit of a single one, rule 122, odd n
        seeds = {int(r["n"]): r for r in csv.DictReader(fh) if r["rule"] == "122" and int(r["n"]) % 2}
    other = [n for n in sorted(seeds) if not is_pow2(n + 1)]
    followed = list(itertools.takewhile(lambda n: seeds[n]["capped"] == "0" and seeds[n]["returns_to_zero"] == "0", other))
    assert other[0] == 5 and followed == [n for n in range(5, followed[-1] + 1, 2) if not is_pow2(n + 1)]
    num("SeedOneTwentyTwoTop", followed[-1], SEEDS, "rule=122: the largest odd n such that at every odd n >= 5 up to it that "
        "is not 2^k - 1 the orbit of a single one was followed to its cycle (capped=0) and does not reach the zero state "
        "(returns_to_zero=0)")
    claim("122_n3_zero_is_the_only_cycle", g122[3]["cycles"] == "1" and g122[3]["zero"]["periodic"] == "1",
          f"{G1C}/g1_122_3.txt", "fields cycles, special_zero", "at n = 3 the zero state is the only cycle of rule 122")
    claim("one_closed_class_everywhere", all(len(g1_file(r, n)["closed"]) == 1 for r, lo in
                                             ((22, 8), (26, 8), (37, 8), (45, 8), (73, 8), (122, 3))
                                             for n in range(lo, ext + 1) if g1_file(r, n) is not None), G1C,
          "all files of the rules 22, 26, 37, 45, 73, 122", "G_1 has exactly one closed class at every computed ring size")
    mech_rows = read_csv(MECH)
    classes = {int(r["rule"]) for r in mech_rows}
    num("NumSwitching", len(classes), MECH, "number of distinct values of the field rule")
    assert set(RULES) <= classes and classes - set(RULES) == set(OPEN) and len(OPEN) == len(set(OPEN)), \
        "OPEN must list exactly the classes of mechanisms.csv that the theorems do not treat"
    num("NumOtherSwitching", len(classes - set(RULES)), MECH,
        "number of distinct values of the field rule, without the rules 154, 43, 142, 94, 26")
    assert min(int(r["n"]) for r in mech_rows) == 8 and max(int(r["n"]) for r in mech_rows) == 22
    num("OpenNmin", 8, MECH, "smallest n of the file")
    num("OpenNmax", 22, MECH, "largest n of the file")

    # ---- the versions of Lean and Mathlib, as pinned in the folder lean/
    for name, rel, pattern in (("LeanVersion", "lean/lean-toolchain", r"^leanprover/lean4:v([0-9.]+)$"),
                               ("MathlibRelease", "lean/lakefile.lean", r'mathlib4" @ "(v[0-9.]+)"')):
        with open(os.path.join(ROOT, rel)) as fh:
            hit = re.findall(pattern, fh.read(), flags=re.M)
        assert len(hit) == 1, rel
        num(name, hit[0], rel, "the pinned version")

    # ---- Zhu and Richard, arXiv:2610.10967 (rule 154): numbers of the cited text, from the record of its reading
    with open(os.path.join(ROOT, ZR)) as fh:
        zr = json.load(fh)
    quoted = {int(n): str(v) for n, v in zr["quoted"].items()}
    assert sorted(quoted) == [22, 24], quoted
    num("ZRValues", " and ".join(f"{quoted[n]} at $n={n}$" for n in sorted(quoted)), ZR,
        "field quoted (the values named to the session that wrote the file; printed in Figure 13 of the text "
        "according to literature_addendum.md, update of 20 November 2026)")
    with open(os.path.join(ROOT, ADDENDUM), encoding="utf-8") as fh:
        add = fh.read()
    a1 = add[add.index("### A1. Zhu and Richard"):add.index("### A2.")]
    upd = " ".join(add[add.index("## Update of 20 November 2026"):add.index("## Search queries")].split())
    hit = re.findall(r"is always below ([0-9.]+) for n∈\{(\d+),…,(\d+)\}", a1)
    assert len(hit) == 1, hit
    num("ZRBound", hit[0][0], ADDENDUM, "section A1, the sentence quoted from arXiv:2610.10967 (p. 14): the bound")
    num("ZRNmin", hit[0][1], ADDENDUM, "section A1, the sentence quoted from arXiv:2610.10967: first n of the range")
    num("ZRNmax", hit[0][2], ADDENDUM, "section A1, the sentence quoted from arXiv:2610.10967: last n of the range")
    claim("zr_values_printed_in_the_text",
          all(f'{quoted[n]}" for n = {n}' in upd for n in quoted) and "Figure 13" in upd, ADDENDUM,
          "update of 20 November 2026, item 'Rule 154'",
          "the two values are recorded as printed in Figure 13 of arXiv:2610.10967 for n = 22 and n = 24")
    claim("zr_values_agree_with_the_count", zr["quoted_values_agree"] is True and zr["all_lemma6_equal_direct"] is True,
          ZR, "fields quoted_values_agree, all_lemma6_equal_direct",
          "the two values agree with the fraction of states on no cycle counted for rule 154, and the count by the "
          "description of the periodic states equals the direct count for even n = 4..24")

    tex = ["% generated by make_numbers.py from the data files of the repository; do not edit"]
    for d in numbers:
        tex.append(rf"\newcommand{{\{d['macro']}}}{{{d['value']}}}")
    return "\n".join(tex) + "\n", table, {"numbers": numbers, "claims": claims, "table": cells}


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--outdir", default=HERE)
    a = ap.parse_args()
    tex, table, meta = build()
    os.makedirs(a.outdir, exist_ok=True)
    with open(os.path.join(a.outdir, "numbers.tex"), "w") as fh:
        fh.write(tex)
    with open(os.path.join(a.outdir, "table_kstar.tex"), "w") as fh:
        fh.write(table)
    with open(os.path.join(a.outdir, "numbers.json"), "w") as fh:
        json.dump(meta, fh, indent=1)
        fh.write("\n")
    print(f"{len(meta['numbers'])} numbers, {len(meta['claims'])} claims, {len(meta['table'])} table cells -> {a.outdir}")
