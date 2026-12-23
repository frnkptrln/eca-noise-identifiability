"""Tests of paper/: every number of the paper against the data files, and the build of the PDF.

Run from the repository root or from paper/:   python -m pytest paper/test_paper.py -q
The build test needs pdflatex (and bibtex with plain.bst, or pybtex) on PATH; without pdflatex it FAILS, unless
PAPER_ALLOW_NO_TEX=1 is set, in which case it is skipped.

What "every number" means here.  The text of ring_size_paper.tex contains three kinds of numerals:
  (a) values taken from data files: they enter only through the macros of numbers.tex and through table_kstar.tex,
      both written by make_numbers.py.  Tests 1 to 5 recompute each of them here, with separate code, from the files.
  (b) numbers that belong to the mathematics or name its objects (rule numbers, ring sizes in statements and in the
      simulated figures, indices, exponents) and bibliographic numbers and dates.  They are not data.  Test 6 lists
      every numeral of the source that is not of kind (a) and compares the list with the allowlist below, so that a
      number typed by hand into the text is noticed.
  (c) statements without a number that the text takes from a data file ("claims" of numbers.json): test 4.
  (d) dates, the numbers that the statements have in the proof documents (Theorem 122.3, ...) and the version number of
      the repository.  They are not macros and not in the allowlist: test_dates_of_the_text compares every date with
      an exact list, and QUOTED_PHRASES admits the other ones inside given phrases only, each of which
      test_quoted_phrases_against_their_sources compares with the file it speaks of.

The values up to 30 cells (Section 6.2) enter through make_numbers.py from the output files of proofs_open_c/.  Here they
are recomputed from other files, those of the verification (verify_open_c/out/), whose code is separate.
The numbered statements that are new in version 3 (3.45 to 3.47, 5.10 to 5.16 with B.8 to B.10, 6.6(c), (d), 6.10 to 6.18) are
tested on small rings with the code of section 7 of this file, written from the definitions of Section 2 of the paper,
and against the same files.  These are tests, not proofs.
"""
import collections
import csv
import itertools
import json
import math
import os
import re
import shutil
import subprocess
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.dont_write_bytecode = True


def _csv(rel):
    with open(os.path.join(ROOT, rel), newline="") as fh:
        return list(csv.DictReader(fh))


def _jsonl(rel):
    with open(os.path.join(ROOT, rel)) as fh:
        return {int(json.loads(l)["n"]): json.loads(l) for l in fh if l.strip()}


def _read(name):
    with open(os.path.join(HERE, name)) as fh:
        return fh.read()


def _macros():
    return dict(re.findall(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}\s*$", _read("numbers.tex"), flags=re.M))


def _kstar():
    """k* by (rule, n), read independently of make_numbers.py: n <= 7 from fw_sweep.csv, n >= 8 from mechanisms.csv."""
    k = {}
    for r in _csv("data/fw_sweep.csv"):
        if int(r["n"]) <= 7:
            k[(int(r["rule"]), int(r["n"]))] = int(r["kstar"])
    for r in _csv("data/ring_size/mechanisms.csv"):
        k[(int(r["rule"]), int(r["n"]))] = int(float(r["kstar"]))
    return k


# ---------------------------------------------------------------- 1. generated files are up to date

def test_generated_files_are_fresh(tmp_path):
    subprocess.run([sys.executable, os.path.join(HERE, "make_numbers.py"), "--outdir", str(tmp_path)], check=True,
                   env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    for name in ("numbers.tex", "table_kstar.tex", "numbers.json"):
        assert (tmp_path / name).read_text() == _read(name), f"{name} is stale: run make_numbers.py"


# ---------------------------------------------------------------- 2. Table 1 against the data files

def _in_W(n):
    """n lies in the set W of Theorem 5.16.  Not evaluated from its congruences, as make_numbers.py does, but from the
    conditions of Proposition 5.15: n = p + M (2^(a+1) + 1) with p = 1 or 2."""
    for a in range(n.bit_length()):
        d = 2 ** (a + 1) + 1
        for p in (1, 2):
            M, rest = divmod(n - p, d)
            if M >= 1 and rest == 0 and ((a == 0 and p == 2) or (a >= 1 and M % 2 ** a == 0 and (M // 2 ** a - p) % 2 == 0)):
                return True
    return False


def _kstar_26(n):
    """Theorem 5.16."""
    if n & (n - 1) == 0:
        return 2 if n in (4, 16, 64, 256, 1024) else 1
    return 0 if _in_W(n) else 1


def _theorem(rule, n):
    """The statements of the paper, written out once more (not imported from make_numbers.py)."""
    pow2 = n & (n - 1) == 0
    if rule == 154:
        return "1" if pow2 else "0"
    if rule in (43, 142):
        return "1" if n % 4 == 0 else "0"
    if rule == 94:                                               # Corollary 3.47: every n >= 3
        return "1" if n % 3 == 0 or n == 4 else "0"
    if rule == 26:                                               # Theorem 5.16: every n >= 3
        return str(_kstar_26(n))
    raise ValueError(rule)


def test_table_against_data_files():
    k = _kstar()
    v154 = json.load(open(os.path.join(ROOT, "verify_ring_size/phase2/out/v154_n22.json")))
    assert (154, 22) not in k and v154["rule"] == 154 and v154["n"] == 22
    rows = [l for l in _read("table_kstar.tex").splitlines() if "&" in l]
    assert [c.strip(" \\") for c in rows[0].split("&")][2:] == [str(n) for n in range(4, 23)]
    body = rows[1:]
    assert len(body) == 10
    agree = 0
    for i, rule in enumerate((154, 43, 142, 94, 26)):
        data = [c.strip(" \\") for c in body[2 * i].split("&")]
        thm = [c.strip(" \\") for c in body[2 * i + 1].split("&")]
        assert data[0] == str(rule) and data[1] == "computed" and thm[0] == ""
        for n, d, t in zip(range(4, 23), data[2:], thm[2:]):
            if (rule, n) == (154, 22):
                assert d == f"{v154['kstar']}" + r"$^\dagger$"
                value = int(v154["kstar"])
            else:
                assert d == str(k[(rule, n)]), (rule, n)
                value = k[(rule, n)]
            assert t == _theorem(rule, n), (rule, n, t)
            agree += str(value) == t
    assert int(_macros()["TableAgree"]) == agree == 95, "a computed value contradicts a theorem"


def test_overlap_of_the_two_data_files():
    """mechanisms.csv (n >= 8) and fw_sweep.csv (n <= 20) agree where both have the five rules."""
    sweep = {(int(r["rule"]), int(r["n"])): int(r["kstar"]) for r in _csv("data/fw_sweep.csv")}
    k = _kstar()
    for rule in (154, 43, 142, 94, 26):
        for n in range(8, 21):
            assert sweep[(rule, n)] == k[(rule, n)], (rule, n)


# ---------------------------------------------------------------- 3. every macro of numbers.tex

def _ns(pred, rule, lo=8, hi=22):
    k = _kstar()
    return ", ".join(str(n) for n in range(lo, hi + 1) if pred(k[(rule, n)], n)) or "none"


def _verified(rule, n):
    """The closed classes of the one-flip graph as the verification of 15 December 2026 computed them with code of its
    own (verify_open_c/out/g1/): list of dictionaries with size, codes (set of code numbers) and flags; None if the
    file does not exist.  make_numbers.py reads the files of proofs_open_c/ and not these."""
    path = os.path.join(ROOT, f"verify_open_c/out/g1/g1v_{rule}_{n}.txt")
    if not os.path.exists(path):
        return None
    with open(path) as fh:
        lines = [l.split() for l in fh]
    head = {l[0]: l[1] for l in lines if len(l) == 2}
    assert (head["rule"], head["n"]) == (str(rule), str(n)), path
    classes = []
    for l in lines:
        if l[0] == "closedclass":
            d = dict(zip(l[2::2], map(int, l[3::2])))
            d["codes"] = {c for c in range(8) if d["codes"] >> c & 1}
            classes.append(d)
    assert len(classes) == int(head["closed"]), path
    return {"cycles": int(head["cycles"]), "closed": classes, "not_reaching_zero": int(head["unreach0"])}


ALL_CODES = set(range(8))


def _covers(rule, n):
    """k* = 0, read off the verified one-flip graph (one closed class; Theorem 2.8 and Lemma 2.2)."""
    v = _verified(rule, n)
    assert len(v["closed"]) == 1, (rule, n)
    return v["closed"][0]["codes"] == ALL_CODES


def _join(ns):
    return ", ".join(map(str, ns)) or "none"


def _bijection_on_odd_rings_45(n):
    F = _step(45, n)
    return len(set(F)) == len(F)


def _seed_122():
    """The largest N such that the study followed the orbit of a single one under rule 122 to its cycle at every odd
    n <= N that is not 2^k - 1, and found that it does not reach 0.  The table of the study's verification must say the
    same at each of these n; up to n = 41 the code of section 7 of this file must, too."""
    study = {int(r["n"]): (r["capped"], r["returns_to_zero"]) for r in _csv("data/ring_size/seed_orbits.csv")
             if r["rule"] == "122"}
    own = {int(r["n"]): (r["determined"], r["returns_to_zero"])
           for r in _csv("verify_ring_size/phase2/out/seed_orbits_own.csv") if r["rule"] == "122"}
    top = 3
    for n in range(5, 256, 2):
        if n & (n + 1) == 0:                                                                  # 2^k - 1: Proposition 6.9
            continue
        if study[n] != ("0", "0"):
            break
        assert own[n] == ("1", "0") and (n > 41 or not _orbit_reaches_zero(122, n)), n
        top = n
    return str(top)


def _low_top():
    """The largest n such that verify_26_all/out/lowp.txt covers all states with one and with two short domains for 5..n."""
    parts = {}
    with open(os.path.join(ROOT, "verify_26_all/out/lowp.txt")) as fh:
        for line in fh:
            head, _, rest = line.partition(":")
            n, p, _, part = head.split()
            i, of = map(int, part.split("/"))
            assert rest.rstrip().endswith("failures 0"), head
            parts.setdefault((int(n[2:]), int(p[2:])), {}).setdefault(of, set()).add(i)
    complete = lambda n, p: any(got == set(range(of)) for of, got in parts.get((n, p), {}).items())
    top = 4                                                                   # no state with p = 1 or 2 is periodic below 5
    while complete(top + 1, 1) and complete(top + 1, 2):
        top += 1
    assert {n for n, _ in parts} == set(range(5, top + 1))
    return top


def test_every_number_against_data_files():
    m = _macros()
    k = _kstar()
    g26 = _jsonl("proofs_94_26/out/g1_26.jsonl")
    g94 = _jsonl("proofs_94_26/out/g1_classes_94.jsonl")
    mech = _csv("data/ring_size/mechanisms.csv")
    codes = ["000", "001", "010", "011", "100", "101", "110", "111"]
    doubled = []
    for n in (10, 14, 20, 22):
        q = g94[n]
        doubled.append(f"{q['cycles_without_101_in_K'] - int(q['zero_state_in_K'])} of "
                       f"{q['cycles_without_101'] - 1} at $n={n}$")
    # the range up to which every one of the seven rules has a file of the verification; rule 45 is a bijection for odd n
    # and was not run by the verification at n = 25, 27, 29
    top = max(n for n in range(8, 64) if all(_verified(r, n) for r in (22, 26, 37, 45, 73, 94, 122)))
    assert all(_verified(r, n) for r in (22, 26, 37, 73, 94, 122) for n in range(3, top + 1))
    assert [n for n in range(8, top + 1) if not _verified(45, n)] == [25, 27, 29]
    assert all(_bijection_on_odd_rings_45(n) for n in (9, 11, 13)) and not _bijection_on_odd_rings_45(8)
    # rule 26, Section 5.2: the ranges of the tests, from the files in verify_26_all/out/
    def last(name, good):
        with open(os.path.join(ROOT, "verify_26_all/out", name)) as fh:
            lines = [l for l in fh.read().split("\n") if re.match(r"n=\d", l)]
        assert [int(re.match(r"n=(\d+)", l).group(1)) for l in lines] == list(range(3, 3 + len(lines))), name
        assert all(good in l for l in lines), name
        return len(lines) + 2
    with open(os.path.join(ROOT, "verify_26_all/out/waves_own.txt")) as fh:
        waves = re.search(r"all \d+ admissible \(n, a, p\) with n <= (\d)(\d{3});", fh.readline())
    # the versions of Lean and Mathlib: from the README of lean/ and from the resolved manifest (make_numbers.py reads
    # lean-toolchain and lakefile.lean)
    with open(os.path.join(ROOT, "lean/README.md"), encoding="utf-8") as fh:
        lean_version = re.search(r"^\| Lean \| ([0-9.]+), commit", fh.read(), flags=re.M).group(1)
    with open(os.path.join(ROOT, "lean/lake-manifest.json")) as fh:
        mathlib = {p["name"]: p for p in json.load(fh)["packages"]}["mathlib"]
    expected = {
        "TableNmin": "4", "TableNmax": "22", "TableSweepNmax": "7",
        "TableMechNmin": str(min(int(r["n"]) for r in mech)),
        "NumSwitching": str(len({r["rule"] for r in mech})),
        "OpenNmin": str(min(int(r["n"]) for r in mech)), "OpenNmax": str(max(int(r["n"]) for r in mech)),
        "TwentySixFourCycles": str(g26[4]["cycles"]),
        "TwentySixFourKv": ", ".join(map(str, g26[4]["k_c_from_the_definition"])),
        "KstarTwentySixAtFour": str(k[(26, 4)]),
        "KsevenTwentySixAtSixteen": str(g26[16]["k_c_from_the_definition"][7]),
        "KstarTwentySixAtSixteen": str(k[(26, 16)]),
        "TwentySixSixteenWith": str(g26[16]["cycles_by_kind"]["with_111"]),
        "TwentySixSixteenReach": g26[16]["cycles_with_111_reachable_from_T2"].split(" of ")[0],
        "WLemmaTop": str(last("lemmas_all.txt", "failures 0")),
        "WCycleTop": str(last("cycles.txt", "failures 0")),
        "WDefTop": str(last("kv.txt", " ok; k* = k_111: yes;")),
        "WWaveTop": r"%s\,%s" % waves.groups(), "WLowTop": str(_low_top()),
        "WListTop": "130", "WNotTwoModThree": _join(n for n in range(3, 131) if _in_W(n) and n % 3 != 2),
        "ExtNmax": str(top),
        "NinetyFourFourClosed": str(len(g94[4]["closed_classes"])),
        "NinetyFourFourClassSize": str(g94[4]["closed_classes"][0]),
        "NinetyFourFourCodes": " and ".join(r"$\code{%s}$" % codes[c] for c in g94[4]["codes_on_K"]),
        "KstarNinetyFourAtFour": str(k[(94, 4)]),
        "NinetyFourDoubledInK": ", ".join(doubled[:-1]) + " and " + doubled[-1],
        "KposThirtyFive": _ns(lambda v, n: v >= 1, 35),
        "KposFortyFive": _join(n for n in range(8, top + 1) if _verified(45, n) and not _covers(45, n)),
        "FortyFiveNotComputed": _join(n for n in range(8, top + 1) if not os.path.exists(
            os.path.join(ROOT, f"proofs_open_c/out/g1/g1_45_{n}.txt"))),
        "KposSeventyThree": _join(n for n in range(8, top + 1) if not _covers(73, n)),
        "KposTwentyTwo": _join(n for n in range(3, top + 1) if not _covers(22, n)),
        "KposSixty": _ns(lambda v, n: v >= 1, 60), "KposNinety": _ns(lambda v, n: v >= 1, 90),
        "KstarSixtyPos": str(k[(60, 8)]), "KstarNinetyPos": str(k[(90, 8)]),
        "CyclesSixtyNinetyPos": "1",
        "NumOtherSwitching": str(len({r["rule"] for r in mech} - {"154", "43", "142", "94", "26"})),
        "KzeroThirtySeven": _join(n for n in range(8, top + 1) if _covers(37, n)),
        "KzeroOneTwentyTwo": _join(n for n in range(4, top + 1, 2) if _covers(122, n)),
        "KoneOneTwentyTwo": _join(n for n in range(4, top + 1, 2) if not _covers(122, n)),      # k* <= 1: Theorem 6.10
        "CheckerboardNotSelected": _join(n for n in range(4, top + 1, 2) if not _verified(122, n)["closed"][0]["cb"]),
        "ZeroOnlyOneTwentyTwo": _join(n for n in range(5, top + 1, 2) if _verified(122, n)["closed"][0]["size"] == 1
                                      and _verified(122, n)["closed"][0]["zero"]),
        "SeedOneTwentyTwoTop": _seed_122(),
        "LeanVersion": lean_version, "MathlibRelease": mathlib["inputRev"],
    }
    with open(os.path.join(ROOT, "verify_26_all/out/cycles.txt")) as fh:             # one range for both in the text
        flips = [int(v) for v in re.findall(r"flips that end on a cycle with 111: (\d+)", fh.read())]
    assert [v > 0 for v in flips] == [_in_W(n) for n in range(3, int(m["WCycleTop"]) + 1)]
    derived = {"TableAgree",                                            # checked in test_table_against_data_files
               "ZRValues", "ZRBound", "ZRNmin", "ZRNmax"}               # checked in test_numbers_of_the_cited_text
    assert set(m) == set(expected) | derived, set(m) ^ (set(expected) | derived)
    for name, value in expected.items():
        assert m[name] == value, (name, m[name], value)
    # the same values in the second file that has them
    assert max(g26[4]["k_c_from_the_definition"]) == k[(26, 4)]
    assert max(g26[16]["k_c_from_the_definition"]) == k[(26, 16)]
    # what the text says in words about these numbers
    assert m["KposThirtyFive"] == ", ".join(str(n) for n in range(8, 23) if n % 3 == 0)    # "the multiples of 3"
    # the study's file (n <= 22) and the verification agree on "k* = 0 or not"; k* of rule 122 is 0 or 1
    for r in (22, 26, 37, 45, 73, 122):
        assert all((k[(r, n)] == 0) == _covers(r, n) for n in range(8, 23)), r
    assert {k[(122, n)] for n in range(4, 23)} == {0, 1}
    # rule 22: "at the ring sizes with k* >= 1, and only there, the zero state is selected alone"
    for n in range(3, top + 1):
        K = _verified(22, n)["closed"][0]
        assert (K["size"] == 1 and K["zero"] == 1) == (not _covers(22, n)), n
    assert int(m["TwentySixSixteenReach"]) == 0 and int(m["KstarTwentySixAtSixteen"]) == 2
    # classes 60 and 90: "the powers of two of the range", one value of k* and one cycle at each of them
    for rule in (60, 90):
        pos = [n for n in range(8, 23) if k[(rule, n)] >= 1]
        assert pos == [8, 16] and len({k[(rule, n)] for n in pos}) == 1
        assert all(r["cycles"] == "1" for r in mech if r["rule"] == str(rule) and int(r["n"]) in pos)
    assert (m["KstarTwentySixAtFour"], m["KstarTwentySixAtSixteen"], m["KstarNinetyFourAtFour"]) == ("2", "2", "1")


def test_numbers_of_the_cited_text():
    """Zhu and Richard, arXiv:2610.10967: the numbers quoted from it, against the record of its reading."""
    m = _macros()
    with open(os.path.join(ROOT, "literature_addendum.md"), encoding="utf-8") as fh:
        text = " ".join(fh.read().split())
    a1 = text[text.index("### A1. Zhu and Richard"):text.index("### A2.")]
    upd = text[text.index("## Update of 20 November 2026"):text.index("## Search queries")]
    quote = "is always below %s for n∈{%s,…,%s}" % (m["ZRBound"], m["ZRNmin"], m["ZRNmax"])
    assert quote in a1 and "read in full on 20 November 2026" in upd
    assert m["ZRValues"] == "0.00048828 at $n=22$ and 0.00045776 at $n=24$"
    assert 'ratio: 0.00048828" for n = 22 and "0.00045776" for n = 24' in upd
    # the same two values in the table of section A1 (column "value quoted"), next to the counted fractions
    rows = {c[1].strip(): [x.strip() for x in c] for c in (l.split("|") for l in open(
        os.path.join(ROOT, "literature_addendum.md"), encoding="utf-8") if l.startswith("| ")) if len(c) > 9}
    assert rows["22"][9] == "0.00048828" and rows["22"][6] == "1/2048" and rows["22"][10] == "True"
    assert rows["24"][9] == "0.00045776" and rows["24"][6] == "15/32768" and rows["24"][10] == "True"
    # "E u O has 2^(n/2+1) - 1 of the 2^n states": the count of the states of E u O in the data file of that table
    zr = json.load(open(os.path.join(ROOT, "proofs_43_142/out/zhu_richard_154.json")))
    assert all(r["states_EO"] == 2 ** (r["n"] // 2 + 1) - 1 for r in zr["rows"])


# ---------------------------------------------------------------- 4. claims without a number

def test_claims_against_data_files():
    claims = {c["key"]: c for c in json.loads(_read("numbers.json"))["claims"]}
    g94 = _jsonl("proofs_94_26/out/g1_classes_94.jsonl")
    crystal = [r for r in _csv("data/ring_size/crystal_radius.csv") if r["rule"] == "94" and r["n"] == "3"]
    mech = _csv("data/ring_size/mechanisms.csv")
    k = _kstar()
    zr = json.load(open(os.path.join(ROOT, "proofs_43_142/out/zhu_richard_154.json")))
    with open(os.path.join(ROOT, "literature_addendum.md"), encoding="utf-8") as fh:
        addendum = " ".join(fh.read().split())

    def only_zero(rule):
        rows = [r for r in mech if r["rule"] == str(rule) and k[(rule, int(r["n"]))] >= 1]
        return bool(rows) and all((r["cycles"], r["n_selected"], r["selected_cover"], r["selected_spatial_periods"],
                                   r["selected_temporal_periods"]) == ("1", "1", "0", "1", "1") for r in rows)

    def pow2_only(rule):
        return [n for n in range(8, 23) if k[(rule, n)] >= 1] == [8, 16]

    checks = {
        "60_only_cycle_is_zero_state": only_zero(60), "90_only_cycle_is_zero_state": only_zero(90),
        "60_kpos_are_the_powers_of_two": pow2_only(60), "90_kpos_are_the_powers_of_two": pow2_only(90),
        "zr_values_printed_in_the_text":
            'Figure 13, p. 14, prints "Zero eigenvalue ratio: 0.00048828" for n = 22 and "0.00045776" for n = 24'
            in addendum,
        "zr_values_agree_with_the_count": zr["quoted_values_agree"] is True and zr["all_lemma6_equal_direct"] is True
            and {int(n): str(v) for n, v in zr["quoted"].items()} == {22: "0.00048828", 24: "0.00045776"},
        "94_n4_class_is_block_words":
            g94[4]["block_words"] == g94[4]["closed_classes"][0] == 2 and g94[4]["block_words_all_in_K"],
        "94_n3_flip_leaves_crystal": len(crystal) == 1 and crystal[0]["radius_ge2"] == "0",
        "94_doubled_in_K_as_the_theorem_says":
            {n: g94[n]["cycles_without_101_in_K"] - int(g94[n]["zero_state_in_K"]) for n in (10, 14, 20, 22)}
            == {10: 0, 14: 7, 20: 10, 22: 0},
        # the next ones from the files of the verification of 15 December 2026
        "26_theorem_and_one_flip_graph": all(_covers(26, n) == (_kstar_26(n) == 0) for n in range(3, 31)),
        "22_R_holds": all(_verified(22, n)["not_reaching_zero"] == 0 for n in range(3, 31)),
        "22_returns_outside_the_families": _orbit_reaches_zero(22, 5),
        "37_residues": {n for n in range(8, 31) if _covers(37, n)} == {n for n in range(8, 31) if n % 6 in (0, 5)},
        "122_checkerboard_not_sufficient":
            any(_verified(122, n)["closed"][0]["cb"] and not _covers(122, n) for n in range(4, 31, 2))
            and all(_verified(122, n)["closed"][0]["cb"] for n in range(4, 31, 2) if _covers(122, n)),
        "122_n3_zero_is_the_only_cycle": _verified(122, 3)["cycles"] == 1 == _verified(122, 3)["closed"][0]["zero"],
        "one_closed_class_everywhere": all(
            len(_verified(r, n)["closed"]) == 1 for r in (22, 26, 37, 45, 73, 122)
            for n in range(3 if r in (22, 122) else 6 if r == 26 else 8, 31) if _verified(r, n)),
    }
    assert set(claims) == set(checks)
    for key, ok in checks.items():
        assert ok and claims[key]["holds"], key


# ---------------------------------------------------------------- 5. the text uses the macros, all of them

def _body():
    tex = re.sub(r"(?<!\\)%.*", "", _read("ring_size_paper.tex"))
    return tex[tex.index(r"\begin{document}"):]


def test_macros_used_and_defined():
    m = _macros()
    body = _body() + _read("table_kstar.tex")
    for name in m:
        assert re.search(r"\\%s(?![A-Za-z])" % name, body), f"\\{name} is defined but not used"
    assert r"\input{numbers.tex}" in _read("ring_size_paper.tex") and r"\input{table_kstar.tex}" in body
    for marker in ("\\GAP", "\\SOURCEERR", "\\DATA", "TODO", "??"):
        assert marker not in body, marker


def test_other_classes_are_those_of_the_data_file():
    """The paragraph "Other classes that change with n" names exactly the classes of mechanisms.csv that the
    theorems do not treat, and its count is the macro derived from the file."""
    body = _body()
    start = body.index(r"\emph{Other classes that change with $n$.}")
    par = body[start:body.index(r"\emph{Rule 26.}", start)]
    named = re.findall(r"Class (\d+):", par)
    assert len(named) == len(set(named)), named
    classes = {int(r["rule"]) for r in _csv("data/ring_size/mechanisms.csv")}
    treated = {154, 43, 142, 94, 26}
    assert treated <= classes
    assert {int(c) for c in named} == classes - treated, sorted(classes - treated)
    m = _macros()
    assert int(m["NumOtherSwitching"]) == len(named) == int(m["NumSwitching"]) - len(treated)
    # "it depends on n whether k* = 0", and the two classes whose index is positive and changes, from the sweep over all 88 classes
    sweep = {}
    for r in _csv("data/fw_sweep.csv"):
        sweep.setdefault(int(r["rule"]), {})[int(r["n"])] = int(r["kstar"])
    late = {r: {v for n, v in k.items() if n >= 8} for r, k in sweep.items()}
    assert len(sweep) == 88 and {r for r, v in late.items() if 0 in v and len(v) > 1} == classes
    assert {r for r, v in late.items() if 0 not in v and len(v) > 1} == {18, 146}
    assert all(sweep[r] == {n: 2 if n in (4, 7, 8, 15, 16) else 1 for n in range(4, 21)} for r in (18, 146))
    assert (r"those of rules 18 and 146, $\kst\ge1$ at every computed $n$, but the value changes: it is $2$ at $n=4$, $7$, $8$, $15$ and $16$ and $1$ at the "
            r"other $n$ with $4\le n\le20$") in " ".join(par.split())
    assert r"\NumOtherSwitching{}" in par
    assert not re.search(r"\b(five|six|seven|eight|nine)\b", par.replace("For five of them it is settled", ""))    # that one is counted below
    # the settled classes and the open ones, as the section says
    settled, still_open = par.split("The others are open, wholly or in part.")
    assert re.findall(r"Class (\d+):", settled) == ["35", "60", "90", "73", "37"]
    assert "For five of them it is settled at which $n$ the index is $0$." in settled
    assert re.findall(r"Class (\d+):", still_open) == ["22", "45", "122"]
    # every class of the paragraph has its computed values through a macro of its own
    for word in ("ThirtyFive", "ThirtySeven", "FortyFive", "SeventyThree", "OneTwentyTwo", "TwentyTwo", "Sixty",
                 "Ninety"):
        assert re.search(r"\\K(pos|zero)%s(?![A-Za-z])" % word, par), word


def test_ranges_of_the_reader_checks():
    """The ranges that the statement on the use of AI quotes from reader_checks/README.md stand there."""
    body = _body()
    st = body[body.index(r"\section*{Statement on the use of AI}"):body.index(r"\section*{Code and data}")]
    with open(os.path.join(ROOT, "reader_checks/README.md"), encoding="utf-8") as fh:
        readme = fh.read()
    quoted = {
        r"rules 43 and 142, $n=4,\dots,16$": "rules 43 and 142; G_1 for n = 4..16",
        r"rule 94, $n=4,\dots,17$ with $3\ndiv n$": "rule 94, n = 4..17 with 3 not dividing n",
        r"$n=3,4,6,9,12$": "rule 94: n = 3, 4, 6, 9, 12",
        r"rule 26, even $n=4,\dots,18$": "rule 26, even n = 4..18",
        r"rule 154, $n=3,\dots,14$": "rule 154: n = 3..14",
        r"$n=4,8,12,16,20$": "healing time, n = 4, 8, 12, 16, 20",
    }
    for in_paper, in_readme in quoted.items():
        assert in_paper in " ".join(st.split()), in_paper
        assert in_readme in readme, in_readme
    assert "Not an independent verification" in readme and "not independent of the planning" in " ".join(st.split())


# ---------------------------------------------------------------- 6. no number typed by hand

# Numerals of the source that are not data (kind (b) of the module docstring), with the reason.
ALLOWED = {
    # rule numbers
    "18", "22", "26", "30", "35", "37", "43", "45", "60", "73", "90", "94", "122", "142", "146", "154", "184", "226",
    # the other rules of class 35 (Corollary 6.2; test_rules_conjugate_to_rule_35 recomputes them from rule 35) and the other rule of
    # class 73 (Corollary 6.12; test_rule_73), of class 37 (Corollary 6.14; test_rule_37), of class 45 (Corollary 6.16; test_rule_45) and of
    # class 30 (Corollary 6.18; test_rule_30)
    "49", "59", "115", "109", "91", "75", "89", "101", "86", "135", "149",
    # ring sizes and constants in statements, proofs and captions (12, 16, 24, 31, 42: the simulated rings of the figures;
    # 12, 14, 16, 17, 18, 20 also: ring sizes quoted from reader_checks/README.md in the statement on the use of AI,
    # which test_ranges_of_the_reader_checks compares with that file; 11, 20, 72, 137, 272 and 65 792: the moduli and
    # residues of the set W of Theorem 5.16, recomputed in test_rule_26_the_set_W)
    "10", "11", "12", "14", "16", "17", "20", "24", "31", "42", "64", "72", "137", "272", "65", "792",
    # the code 111 in the title of Section 5.2, as the bookmark of the PDF has it
    "111",
    # rule 73: the bound n >= 36 in the outline (test_rule_73); rule 45: the powers of two in Section 6.2 (test_rule_45; also 16 and 64)
    "36", "32", "128",
    # rule 30: the ring sizes 3 * 2^k and 5 * 2^k (test_rule_30; also 10, 12, 20, 24); 15: a ring size of classes 18 and 146 in Section 6.2
    # (test_other_classes_are_those_of_the_data_file)
    "40", "48", "80", "15",
    # the simulated run that Aguiar and Severino report (Section 6.1): 100 cells, period 200; Complex Systems 24 (2015)
    "100", "200", "2015",
    # bibliographic: pages, sections, statement and equation numbers of references, volumes (24: also the volume of
    # Complex Systems named in Section 6.1)
    "28", "29", "38", "3.3", "3.4", "3.5", "3.7", "6.2",
    # the lemma of Freidlin and Wentzell (Chapter 6, Lemma 3.1) as Young (1993) cites it, in Section 6.1
    "3.1",
    # version numbers of the repository: the one that contains the ring-size study (tag v0.3) and the one that
    # contains the other proof documents and the folder paper/ (tag v0.4), both in "Code and data"; 0.5: the version
    # that contains version 2 of the paper, named there too
    "0.3", "0.4", "0.5",
}

# Numerals that are not in the allowlist above and may occur only inside these phrases (exact text of the paper, white
# space normalised, each exactly once): the numbers that statements have in the proof documents of 15 December 2026,
# and the version of the repository that this version of the paper belongs to.
# test_quoted_phrases_against_their_sources compares each phrase with the file it speaks of, and
# test_no_number_typed_by_hand fails if one of the numerals occurs anywhere else in the paper.
SCOPED = {"122.1", "122.2", "122.3", "0.7"}
QUOTED_PHRASES = {
    "122_document": r"\texttt{proofs\_open\_c/\allowbreak PROOF\_122.md} (there Theorem 122.3, with Lemmas 122.1 and 122.2)",
    "version": r"and the Lean files are in version 0.7.",
}

# Every date of the text (title line included), in the order of its first occurrence, with the number of occurrences.
# The dates up to 24 November 2026 are those of version 2 (git log, headers of the reports, literature_addendum.md).
# For the later ones: a document that carries the date, and the words with which it does.
DATES = {
    "23 December 2026": (2, "paper/TRACE.md", "Part O. After the second readings (23 December 2026)"),  # this version; the second readings
    "24 November 2026": (3, "literature_addendum.md", "## Update of 24 November 2026"),
    "20 November 2026": (3, "literature_addendum.md", "## Update of 20 November 2026"),
    "21 December 2026": (2, "VERIFICATION_paper_v3.md", "in the state of 21 December 2026, 22:08 CET"),
    "22 December 2026": (1, "paper/TRACE.md", "Part I. Version 3 (22 December 2026)"),            # the searches for rules 73, 37, 45 and 30
    "13 and 14 November 2026": (1, "VERIFICATION_ring_size.md", "8d68e54 (2026-11-13 23:19:23)"),
    "14 November 2026": (1, "VERIFICATION_ring_size.md", "Date: 2026-11-14."),
    "17 November 2026": (1, None, None),                                                         # git log, c5dd793
    "18 November 2026": (1, None, None),                                                         # git log, 67287d7
    "25 November": (1, "lean/README.md", "## Independent build (25 November 2026)"),
    "8 December 2026": (2, "lean/README.md", "## Rules 43 and 142: Section 3.2 (8 December 2026)"),
    "14 December 2026": (1, "VERIFICATION_paper_update.md", "the paper update of 14 December 2026"),
    "15 December 2026": (1, "VERIFICATION_open_c.md", "Branch `open-cases-c`, 15 December 2026"),
    "15 December": (1, "proofs_open_c/PROOF_94.md", "Date: 2026-12-15."),
    "21 and 22 December 2026": (1, "proofs_26_all/PROOF_26_all.md", "Written on 21 and 22 December 2026"),
}
_DATE = r"(?<!\d)\d{1,2}(?: and \d{1,2})? (?:November|December)(?: 2026)?(?!\d)"


def _numerals(body=None):
    body = _body() if body is None else body
    body = re.sub(_DATE, " ", body)                                   # dates: test_dates_of_the_text
    body = re.sub(r"\\(label|ref|eqref|cite|input|includegraphics|bibliography|bibliographystyle)(\[[^\]]*\])?\{[^}]*\}",
                  " ", body)
    body = re.sub(r"\\code\{[01]+\}", " ", body)                      # codes and words of cells
    body = re.sub(r"\\texttt\{[^}]*\}", " ", body)                    # file names
    body = re.sub(r"\\href\{[^}]*\}\{[^}]*\}|\\url\{[^}]*\}", " ", body)  # links (ORCID, DOI, repository)
    body = re.sub(r"p\{[0-9.]+\\textwidth\}|width=[0-9.]+\\textwidth|[0-9.]+(pt|em|ex|cm)", " ", body)
    body = re.sub(r"\\[A-Za-z]+\*?", " ", body)                        # remaining commands, e.g. the \ge of \ge10
    # a numeral: not part of a word or identifier (A070886, 4a), dots only between digits
    return set(re.findall(r"(?<![\w.])\d+(?:\.\d+)*(?!\w)", body))


def _without_quoted_phrases():
    """The body, white space normalised, without the phrases of QUOTED_PHRASES (each must occur exactly once)."""
    rest = " ".join(_body().split())
    for key, phrase in QUOTED_PHRASES.items():
        assert rest.count(phrase) == 1, f"phrase {key!r} of QUOTED_PHRASES occurs {rest.count(phrase)} times"
        rest = rest.replace(phrase, " ")
    return rest


def test_no_number_typed_by_hand():
    found = _numerals()
    stray = sorted(x for x in found if not (x.isdigit() and int(x) <= 9) and x not in ALLOWED and x not in SCOPED)
    assert not stray, f"numerals in the text that are neither macros nor allowlisted: {stray}"
    unused = sorted((ALLOWED | SCOPED) - found)
    assert not unused, f"allowlist entries that no longer occur in the text: {unused}"
    # the scoped numerals occur in the checked phrases only
    assert not ALLOWED & SCOPED
    leaked = sorted(SCOPED & _numerals(_without_quoted_phrases()))
    assert not leaked, f"numerals outside the phrases of QUOTED_PHRASES that are not allowlisted: {leaked}"


def _source(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
        return " ".join(fh.read().split())


def test_dates_of_the_text():
    text = " ".join(re.sub(r"(?<!\\)%.*", "", _read("ring_size_paper.tex")).split())
    found = re.findall(_DATE, text)
    assert list(dict.fromkeys(found)) == list(DATES), list(dict.fromkeys(found))
    for date, n in collections.Counter(found).items():
        assert n == DATES[date][0], (date, n)
        if DATES[date][1]:
            assert DATES[date][2] in _source(DATES[date][1]), date
    assert r"\date{Version 3, 23 December 2026\\" in text
    # the two sets of proof documents of 8 December and their verification on the same day
    for rel, words in (("proofs_open_35_22/PROOF_35.md", "Date: 2026-12-08."),
                       ("proofs_open_35_22/PROOF_22.md", "Date: 2026-12-08."),
                       ("proofs_open_94_122/PROOF_94_zero_8.md", "Written 8 December 2026."),
                       ("proofs_open_94_122/PROOF_122.md", "Written 8 December 2026"),
                       ("VERIFICATION_open_35_22.md", "branch `open-cases-a`, 8 December 2026"),
                       ("VERIFICATION_open_94_122.md", "8 December 2026, 14:10-14:45")):
        assert words in _source(rel), rel


def test_quoted_phrases_against_their_sources():
    p122 = _source("proofs_open_c/PROOF_122.md")
    for words in ("**Lemma 122.1. PROVED, n >= 3.**", "**Lemma 122.2. PROVED, n >= 3.**", "**Theorem 122.3. PROVED.**"):
        assert words in p122, words
    assert "## Version 0.7" in _source("README.md")


def test_values_of_the_proof_documents_of_8_december():
    """Rules 22 and 122: the values that Section 6.2 quotes for small rings are also those of the output files of the
    proof documents of 8 December 2026, whose ranges (n <= 25 and n <= 21) end below the range of the paper."""
    m = _macros()
    rows = {}
    with open(os.path.join(ROOT, "proofs_open_35_22/out/check22_graph.txt")) as fh:
        head = fh.readline().split()
        assert head[:10] == ["n", "m", "periodic_states", "seed_returns", "closed_classes", "|K|", "all_reach_0",
                             "max_dist_to_0", "codes_on_K", "kstar_ge1"]
        for line in fh:
            c = line.split()
            if c and c[0].isdigit():
                assert c[-1] == "OK", line
                rows[int(c[0])] = dict(zip(head[:10], c[:10]))
    assert sorted(rows) == list(range(3, 26))
    alone = {n for n in map(int, m["KposTwentyTwo"].split(", ")) if n <= 25}
    assert all(r["all_reach_0"] == "1" and r["closed_classes"] == "1" for r in rows.values())     # R(n), one class
    assert {n for n, r in rows.items() if r["|K|"] == "1" and r["codes_on_K"] == "0"} == alone    # the class is {0}
    assert {n for n, r in rows.items() if r["seed_returns"] == "1"} == alone
    assert {n for n, r in rows.items() if r["kstar_ge1"] == "1"} == alone
    assert all(r["codes_on_K"] == "01234567" for n, r in rows.items() if n not in alone)

    with open(os.path.join(ROOT, "proofs_open_94_122/out/06_check_122.json")) as fh:
        c122 = json.load(fh)
    assert c122["_all_pass"] is True
    g1 = {int(r["n"]): r for r in c122["TD"]["g1"]}
    assert c122["TC"]["per_n"]["3"]["periodic_states"] == 1                               # n = 3: 0 is the only one
    only_zero = {n for n, r in g1.items() if r["codes_missing_on_closed"] == [1, 2, 3, 4, 5, 6, 7]}
    assert only_zero == set(map(int, m["ZeroOnlyOneTwentyTwo"].split(", ")))
    assert all(g1[n]["closed_classes"] == 1 and g1[n]["zero_in_closed"] is True for n in only_zero)
    k = _kstar()                                                      # Theorem 6.10(b) at the odd n of the study
    assert all(k[(122, n)] == 1 for n in range(9, 23, 2))


def test_every_statement_is_in_the_trace():
    """Every numbered statement of the paper has a row in one of the tables of TRACE.md (by its label)."""
    env = r"\\begin\{(theorem|lemma|proposition|corollary|remark|definition)\}(?:\[[^\]]*\])?\s*\\label\{([^}]*)\}"
    found = re.findall(env, _body())
    assert len(found) == len(re.findall(r"\\begin\{(?:theorem|lemma|proposition|corollary|remark|definition)\}", _body()))
    rows = [l for l in _read("TRACE.md").splitlines() if l.startswith("|")]
    for kind, label in found:
        assert any(f"| `{label}` |" in l for l in rows), label


def test_rules_conjugate_to_rule_35():
    """Corollary 6.2: the rules conjugate to rule 35 by reflection, complement and both."""
    def number(g):
        return sum(g(a, b, c) << (4 * a + 2 * b + c) for a in (0, 1) for b in (0, 1) for c in (0, 1))
    f = lambda a, b, c: (35 >> (4 * a + 2 * b + c)) & 1
    conj = [number(lambda a, b, c: f(c, b, a)), number(lambda a, b, c: 1 - f(1 - a, 1 - b, 1 - c)),
            number(lambda a, b, c: 1 - f(1 - c, 1 - b, 1 - a))]
    assert conj == [49, 59, 115]
    body = " ".join(_body().split())
    assert r"\begin{corollary}[rules 49, 59 and 115]" in body and "for rules 59 and 115 the code" in body


# ---------------------------------------------------------------- 7. the statements that are new in version 3

# Own code from the definitions of Section 2.  A state is an integer, cell i = bit i; the code abc is 4a + 2b + c.

def _code(x, i, n):
    return 4 * (x >> (i - 1) % n & 1) + 2 * (x >> i % n & 1) + (x >> (i + 1) % n & 1)


def _codes(x, n):
    return {_code(x, i, n) for i in range(n)}


def _word(x, n):
    return "".join(str(x >> i & 1) for i in range(n))


def _image(rule, x, n):
    return sum((rule >> _code(x, i, n) & 1) << i for i in range(n))


def _step(rule, n):
    return [_image(rule, x, n) for x in range(1 << n)]


def _orbit_reaches_zero(rule, n):
    x, seen = 1, set()
    while x not in seen:
        seen.add(x)
        x = _image(rule, x, n)
    return 0 in seen


def _cycles(F):
    """The cycles, and for every state the number of the cycle on which its orbit ends."""
    ends, cycles = [None] * len(F), []
    for s in range(len(F)):
        path, on_path, x = [], set(), s
        while ends[x] is None and x not in on_path:
            path.append(x)
            on_path.add(x)
            x = F[x]
        if ends[x] is None:
            cycles.append(path[path.index(x):])
            c = len(cycles) - 1
        else:
            c = ends[x]
        for y in path:
            ends[y] = c
    return cycles, ends


def _one_flip_graph(cycles, ends, n):
    """The edges of G_1 by Lemma 2.3."""
    return [{ends[x ^ 1 << j] for x in C for j in range(n)} - {c} for c, C in enumerate(cycles)]


def _closed_classes(E):
    def reach(c):
        seen, todo = {c}, [c]
        while todo:
            for d in E[todo.pop()] - seen:
                seen.add(d)
                todo.append(d)
        return frozenset(seen)
    R = [reach(c) for c in range(len(E))]
    return {R[c] for c in range(len(E)) if all(c in R[d] for d in R[c])}


def _from_the_definitions(rule, n):
    """Cycles, gamma and the k_v by equation (1), without Theorem 2.8 and without G_1: least resistances by a 0-1 search
    over all paths (a step from x to y costs H(Fx, y): first F at no cost, then flips at cost 1 each), in-trees by
    enumeration of all parent maps (at most 6 cycles)."""
    F = _step(rule, n)
    cycles, _ = _cycles(F)
    m = len(cycles)
    assert m <= 6

    def resistances(C):
        whole, half = dict.fromkeys(C, 0), {}          # after a complete step; after F and some of the flips of a step
        queue = collections.deque((0, True, x) for x in C)
        while queue:
            cost, complete, x = queue.popleft()
            if complete:
                if half.get(F[x], cost + 1) > cost:
                    half[F[x]] = cost
                    queue.appendleft((cost, False, F[x]))
            else:
                if whole.get(x, cost + 1) > cost:
                    whole[x] = cost
                    queue.appendleft((cost, True, x))
                for y in (x ^ 1 << j for j in range(n)):
                    if half.get(y, cost + 2) > cost + 1:
                        half[y] = cost + 1
                        queue.append((cost + 1, False, y))
        return whole
    R = [resistances(C) for C in cycles]
    V = [[min(R[c][x] for x in D) for D in cycles] for c in range(m)]

    def gamma(root):
        others, weights = [c for c in range(m) if c != root], []
        for parents in itertools.product(range(m), repeat=m - 1):
            p = dict(zip(others, parents))
            for c in others:
                for _ in range(m):
                    c = p.get(c, root)
                if c != root:
                    break
            else:
                weights.append(sum(V[c][p[c]] for c in others))
        return min(weights) if others else 0
    g = [gamma(c) for c in range(m)]
    k = [min(g[c] + min(r for x, r in R[c].items() if v in _codes(x, n)) for c in range(m)) - min(g) for v in range(8)]
    return cycles, g, k


def _statement(label):
    """The text of the numbered statement with this label, white space normalised."""
    for m in re.finditer(r"\\begin\{(theorem|lemma|proposition|corollary|remark|definition)\}.*?\\end\{\1\}", _body(),
                         flags=re.S):
        if r"\label{%s}" % label in m.group(0):
            return " ".join(m.group(0).split())
    raise AssertionError(label)


def _says(label, *phrases):
    """The statement with this label contains each of the phrases.  A test that computes a claim calls this with the words
    of the claim, so that the text cannot be changed without the test."""
    text = _statement(label)
    for w in phrases:
        assert w in text, (label, w)


def test_rule_94_on_three_and_four_cells():
    """Propositions 3.45 and 3.46: every value from the definitions, the edges by Lemma 2.3."""
    for n, label, fixed, edges, sel, g, k, words in (
            (3, "94:prop:three", {"000", "110", "011", "101"}, {("110", "000"), ("011", "000"), ("101", "000")},
             {"000"}, {"000": 3, "110": 4, "011": 4, "101": 4}, [0, 1, 1, 1, 1, 1, 1, 1],
             (r"so $m=4$", r"$\gmin=m-1=3$", r"$k_{\code{000}}=0$, $k_v=1$ for the seven other codes $v$, and $\kst=1$")),
            (4, "94:prop:four", {"0000", "0101", "1010"},
             {("0000", "0101"), ("0000", "1010"), ("0101", "1010"), ("1010", "0101")}, {"0101", "1010"},
             {"0000": 3, "0101": 2, "1010": 2}, [1, 1, 0, 1, 1, 0, 1, 1],
             (r"so $m=3$", r"$\gmin=m-1=2$",
              r"$k_{\code{010}}=k_{\code{101}}=0$, $k_v=1$ for the six other codes $v$, and $\kst=1$"))):
        cycles, gam, kv = _from_the_definitions(94, n)
        names = [_word(C[0], n) for C in cycles]
        assert all(len(C) == 1 for C in cycles) and set(names) == fixed
        assert dict(zip(names, gam)) == g and min(g.values()) == len(cycles) - 1
        assert {w for w in names if g[w] == min(g.values())} == sel and kv == k
        F = _step(94, n)
        cyc, ends = _cycles(F)
        E = _one_flip_graph(cyc, ends, n)
        nm = [_word(C[0], n) for C in cyc]
        assert {(nm[a], nm[b]) for a in range(len(cyc)) for b in E[a]} == edges
        assert [{nm[c] for c in K} for K in _closed_classes(E)] == [sel]
        for w in words:
            assert w in _statement(label), (label, w)


def test_rule_94_every_ring_size():
    """Corollary 3.47 (and Theorem 3.1(c)) against the data files (n = 4..22) and the verified one-flip graphs
    (n = 3..30)."""
    assert r"every $n\ge3$: $\kst=1$ if $3\mid n$ or $n=4$, and $\kst=0$ otherwise" in _statement("94:cor:all")
    assert r"For every $n\ge3$: $\kst=1$ if $3\mid n$ or $n=4$, and $\kst=0$ otherwise" in _statement("thm:main")
    k = _kstar()
    for n in range(3, 31):
        one = n % 3 == 0 or n == 4
        assert n not in range(4, 23) or k[(94, n)] == int(one), n
        closed = _verified(94, n)["closed"]
        if n % 3 == 0 and n >= 6:                                             # the three rotations of the crystal
            assert [(c["size"], c["codes"]) for c in closed] == [(1, {3, 5, 6})] * 3, n
        else:
            assert len(closed) == 1 and (closed[0]["codes"] == ALL_CODES) == (not one), n


def test_rule_94_cycles_with_empty_frozen_set():
    """Theorem 6.6(c): the rotations of C_Z, by simulation.  Theorem 6.6(d): the numbers, on the whole one-flip graph
    for n <= 14 with the code of this file, for n <= 29 from the output of the verification."""
    _says("94:thm:emptyK", r"If $n\equiv2\pmod 6$, a cycle with empty frozen set lies in $K$ iff it is $\sigma^iC_Z$ for some $i$",
          r"Moreover $C_Z=\{\zero\}$ iff $n$ is a power of two",
          r"If $n\equiv2\pmod 6$ and $n$ is not a power of two, then $\sigma^iC_Z=C_Z$ iff $n/2$ divides $i$; so $C_Z$ has "
          r"exactly $n/2$ distinct rotations, the cycles $\sigma^iC_Z$ with $0\le i<n/2$",
          r"in $K$ is $n/2$ if $n\equiv2\pmod 6$ and $n$ is not a power of two",
          r"it is $1$ if $n=2^k$ with $k$ odd, and this is the cycle $\{\zero\}$; it is $0$ otherwise")
    for n in range(8, 69, 6):
        x = int(("111111" + "00" + "111100" * ((n - 8) // 6))[::-1], 2)                       # Z, cell 0 first
        assert x.bit_length() <= n
        seen = {}
        while x not in seen:
            seen[x] = len(seen)
            x = _image(94, x, n)
        cycle = {y for y, t in seen.items() if t >= seen[x]}
        rot = lambda y, i: (y << i | y >> n - i) & (1 << n) - 1
        fixing = {i for i in range(n) if rot(x, i) in cycle}
        if n & (n - 1) == 0:
            assert cycle == {0}, n
        else:
            assert fixing == {0, n // 2} and all(5 not in _codes(y, n) for y in cycle), n
    for n in (5, 7):                                      # the sentence after the theorem: {0} is the only one, in K
        cycles, ends = _cycles(_step(94, n))
        (K,) = _closed_classes(_one_flip_graph(cycles, ends, n))
        assert [C for C in cycles if not any(5 in _codes(x, n) for x in C)] == [[0]] and ends[0] in K, n
    number = lambda n: (0 if n % 6 != 2 else 1 if n & (n - 1) == 0 else n // 2)
    for n in (8, 10, 11, 13, 14):
        cycles, ends = _cycles(_step(94, n))
        (K,) = _closed_classes(_one_flip_graph(cycles, ends, n))
        empty = [c for c in K if not any(5 in _codes(x, n) for x in cycles[c])]
        assert len(empty) == number(n) and (n != 8 or cycles[empty[0]] == [0]), n
        assert n != 14 or all(0 not in cycles[c] for c in empty)
    checks = _source("verify_open_c/out/g1_checks.txt")
    counted = {int(n): int(c) for n, c in re.findall(r"PASS 94 n=(\d+): cycles without 101 in K = (\d+),", checks)}
    assert counted == {n: number(n) for n in range(8, 30) if n % 3}


def test_rule_122_values():
    """Theorem 6.10: k_v from the definitions, for n <= 7 with the code of this file, for n <= 16 from the output of the
    verification; the parity of n against the verified one-flip graphs, n <= 30."""
    _says("122:thm:kst", r"$k_v\le1$ for every $n\ge3$ and every code $v$; hence $\kst\le1$",
          r"If $n\ge3$ is odd, then $k_{\code{010}}=1$ and $\kst=1$",
          r"If $n\ge4$ is even, then $\kst$ is $0$ or $1$, and $\kst=0$ iff the states of the noise-selected cycles jointly "
          r"contain all eight codes")
    kv = {n: _from_the_definitions(122, n)[2] for n in range(3, 8)}
    for name in ("direct_small", "direct_more"):
        with open(os.path.join(ROOT, f"verify_open_c/out/{name}.jsonl")) as fh:
            for r in map(json.loads, fh):
                if r.get("rule") == 122:
                    assert r["n"] not in kv or r["n"] > 7 or kv[r["n"]] == r["kv"], r["n"]
                    kv[r["n"]] = r["kv"]
    assert sorted(kv) == list(range(3, 17)) and all(max(k) <= 1 for k in kv.values())
    for n, k in kv.items():
        assert (k[2], max(k)) == (1, 1) if n % 2 else (max(k) == 0) == _covers(122, n), n
    assert all(2 not in _verified(122, n)["closed"][0]["codes"] for n in range(3, 31, 2))
    # the first fact of the outline: which cycles have no state that contains both 011 and 100
    for n in range(3, 13):
        cycles, _ = _cycles(_step(122, n))
        left = {_word(min(C), n) for C in cycles if not any({3, 4} <= _codes(x, n) for x in C)}
        W = int("0111" * (n // 4), 2) if n % 4 == 0 else None                                  # (1110)^(n/4)
        named = [{0}] + ([{int("01" * (n // 2), 2), int("10" * (n // 2), 2)}] if n % 2 == 0 else [])
        if W:
            s = lambda i: (W << i | W >> n - i) & (1 << n) - 1
            named += [{W, s(2)}, {s(1), s(3)}]
        assert left == {_word(min(C), n) for C in named} and all(set(C) in named or _word(min(C), n) not in left
                                                                 for C in cycles), n


def _ones(x, n):
    return [i for i in range(n) if x >> i & 1]


def _sources(x, n):
    """Definition 5.10: the ones whose distance from the preceding one is odd (n for a single one)."""
    p = _ones(x, n)
    return [b for a, b in zip(p[-1:] + p, p) if ((b - a - 1) % n + 1) % 2]


def _lengths(x, n):
    """The lengths of the domains, in the order of the sources; empty if there is no source."""
    s = _sources(x, n)
    return [(b - a - 1) % n + 1 for a, b in zip(s, s[1:] + s[:1])]


def _wave(n, a, p):
    """The state y of Proposition 5.15, with the binomial coefficients from math.comb."""
    r, d = 2 ** a, 2 ** (a + 1) + 1
    M = (n - p) // d
    y = 2 ** p - 1
    for i in range(1, M + 1):
        s = p + (i - 1) * d
        y |= 1 << s
        for k in range(1, r + 1):
            y |= (math.comb((M - i) * (r + 1), k) % 2) << (s + 2 * k)
    return y


def _rotate(x, k, n):                                                        # cell i -> i + k
    k %= n
    return (x << k | x >> (n - k)) & (1 << n) - 1


def test_rule_26_statements():
    """What the tests below compute is what the statements say."""
    _says("26:def:gaps", r"A one with an odd gap is a \emph{source}, and $\chi(x)$ is the number of sources; $\chi(\zero)=0$",
          r"$D_i$ is \emph{short} if $d_i=1$ and \emph{long} if $d_i\ge3$. $p(x)$ is the number of short domains",
          r"A state with $\chi(x)\ge1$ and $p(x)=0$ is a \emph{domain state}")
    _says("26:lem:step", r"For $1\le k\le r_i$, $(Uu)_{s_i+2k}=u_{s_i+2k}+u_{s_i+2k-2}$. At the odd offsets of $D_i$, $Uu$ carries $0$",
          r"$(Uu)_{s_{i+1}}=0$ iff $D_i$ is short and $u_{s_i-1}=1$", r"every domain state is periodic. A domain state does not contain $\code{111}$")
    _says("26:lem:noincrease", r"$\chi(Fx)\le\chi(x)$ and $p(Fx)\le p(x)$ for every state $x$",
          r"If moreover $p(Uu)=p(u)$ and $D_i$ is a short domain of $u$ such that $s_{i+1}$ is killed, then $D_{i+1}$ is long, and the "
          r"only one of $Uu$ in $D_{i+1}$ is its last cell")
    _says("26:lem:flips", r"Let $p(x)=0$ and let $j$ be a cell. Then $p\le2$ on the cycle on which the orbit of $x+e_j$ ends. If $n\ge4$ is "
          r"even and $\chi(x)=0$, then $p\le1$ on this cycle")
    _says("26:thm:waves", r"A cycle contains $\code{111}$ iff $p\ge1$ on it", r"Then $\ell\ge1$",
          r"every long domain has length $2^{a+1}+1$. So $n=p+\ell(2^{a+1}+1)$",
          r"If $a=0$, then $p$ is even. If $a\ge1$, then $2^a\mid \ell$ and $\ell/2^a\equiv p\pmod 2$",
          r"$F^{2^a+1}x=\sigma^{2^a}x$ for every state $x$ of $C$")
    _says("26:prop:exist", r"Suppose that $a=0$ and $p=2$, or that $a\ge1$, $2^a\mid \ell$ and $\ell/2^a\equiv p\pmod2$",
          r"$X_i$ begins at the cell $p+(i-1)d$ and its $k$-th free cell carries $\binom{(\ell-i)(r+1)}k$ mod $2$",
          r"Then $U^{r+1}y=\sigma^dy$, so $y$ is periodic; its cycle contains $\code{111}$; and $y+e_{p-1}$ is a domain state")
    _says("26:thm:all", r"$n\equiv2\pmod3$ and $n\ge5$", r"$n\equiv2\pmod B$ and $n>2$, for some $B=2^b(2^b+1)$ with $b\ge2$",
          r"$n\equiv1+B/2\pmod B$, for some $B=2^b(2^b+1)$ with $b\ge2$",
          r"\kst=\begin{cases}2&\text{if $n$ is a power of $4$,}\\0&\text{if $n\in W$ and $n$ is not a power of two,}\\1&\text{otherwise.}\end{cases}",
          r"it contains every cycle that does not contain $\code{111}$, and $k_v=0$ for every code $v\ne\code{111}$. If $n=2^k\ge8$, then "
          r"$\kst=k_{\code{111}}$ is $1$ for odd $k$ and $2$ for even $k$")
    _says("26:lem:arith", r"for some Fermat number $f=2^{2^e}+1$, $e\ge0$. For $n=2^k$, $k\ge2$, it holds iff $k$ is odd")
    _says("26:lem:edges111", r"If $n\in W$, $\Gone$ has an edge from the cycle of a domain state to a cycle that contains $\code{111}$. If "
          r"$n\notin W$, $\Gone$ has no edge from a cycle that does not contain $\code{111}$ to a cycle that contains it")
    _says("26:lem:odd", r"Let $n\ge3$ be odd. $\Gone$ has exactly one closed class $K$", r"Every code other than $\code{111}$ occurs")


def test_rule_26_on_all_states():
    """Section 5.2 on the whole state space, 3 <= n <= 13: one step, chi and p, flips, all cycles, the one-flip graph."""
    text = " ".join(_body().split())
    assert (r"The conditions in (a) and (b) are necessary, not sufficient: $a=0$, $\ell=2$, $p=6$ are the only values that satisfy them at $n=12$, "
            r"but~\eqref{26:eq:lap} also gives $p\,2^a\le\ell(2^a+1)$, which they violate; so no cycle contains $\code{111}$ there") in text
    assert "not every cycle of this kind passes through a carrier word: at $n=11$ one of two does" in text
    carrier = lambda w: any(re.fullmatch(r"(?:11100|100)*11100", w[i:] + w[:i]) for i in range(len(w)))     # Section 5.1
    for n in range(3, 14):
        F = _step(26, n)
        cycles, ends = _cycles(F)
        lengths = [_lengths(x, n) for x in range(1 << n)]
        p = [l.count(1) for l in lengths]
        for x in range(1 << n):
            Ux = _rotate(F[x], 1, n)
            assert len(lengths[Ux]) <= len(lengths[x]) and p[Ux] <= p[x], (n, x)                 # Lemma 5.12
            if lengths[x] and len(lengths[Ux]) == len(lengths[x]):                                # its case of equality
                new = _sources(Ux, n)
                ones = [[(a + o) % n for o in range(d) if Ux >> (a + o) % n & 1] for a, d in zip(_sources(x, n), lengths[x])]
                assert all([c for c in o if c in new] == o[:1] and o for o in ones), (n, x)
                if p[Ux] == p[x]:
                    for i, (a, d) in enumerate(zip(_sources(x, n), lengths[x])):
                        j = (i + 1) % len(ones)
                        b, e = _sources(x, n)[j], lengths[x][j]
                        assert d > 1 or Ux >> b & 1 or (e > 1 and ones[j] == [(b + e - 1) % n]), (n, x)
            assert x == 0 or (len(lengths[x]) - n) % 2 == 0                                       # equation (4)
            s = _sources(x, n)                                                                    # Lemma 5.11
            for i, (a, d) in enumerate(zip(s, lengths[x])):
                assert all(x >> (a + o) % n & 1 == 0 == Ux >> (a + o) % n & 1 for o in range(1, d, 2))
                assert all(Ux >> (a + 2 * k) % n & 1 == (x >> (a + 2 * k) % n ^ x >> (a + 2 * k - 2) % n) & 1
                           for k in range(1, (d + 1) // 2))
                killed = d == 1 and x >> (a - 1) % n & 1
                assert Ux >> s[(i + 1) % len(s)] & 1 == (not killed) and (not killed or 7 in _codes(x, n))
        with111 = {c for c, C in enumerate(cycles) if any(7 in _codes(x, n) for x in C)}
        assert with111 == {c for c, C in enumerate(cycles) if p[C[0]] >= 1}                       # Theorem 5.14
        if n == 11:
            of_kind_0 = [C for C in (cycles[c] for c in with111) if set(lengths[C[0]]) == {1, 3}]
            assert [len(of_kind_0), sum(any(carrier(_word(x, n)) for x in C) for C in of_kind_0)] == [2, 1]
        assert n != 12 or not with111
        for c in with111:
            for x in cycles[c]:
                M = len(lengths[x]) - p[x]                                                        # the letter ell of the paper
                (d,) = set(lengths[x]) - {1}
                a = (d - 1).bit_length() - 2
                assert d == 2 ** (a + 1) + 1 and n == p[x] + M * d and M % 2 ** a == 0
                assert p[x] % 2 == 0 if a == 0 else (M // 2 ** a - p[x]) % 2 == 0
                if n % 2 == 0:                                                                    # the last sentence of 5.14
                    assert p[x] % 2 == 0 == M % 2 ** (a + 1)
                else:
                    assert (a == 0 and p[x] % 2 == 0 and M % 2) or (a >= 1 and p[x] % 2 and M // 2 ** a % 2)
                u, s, jumps = x, _sources(x, n)[lengths[x].index(d)], []                          # Section 4: follow one long domain
                for t in range(4 * M * (2 ** a + 1)):
                    u = _rotate(F[u], 1, n)
                    if not u >> s & 1:                                                            # its source is killed: a jump over it
                        s, jumps = (s - 1) % n, jumps + [t]
                assert len(jumps) == 4 * p[x] and {(j - i) % 2 ** (a + 1) for i, j in zip(jumps, jumps[1:])} == {2 ** a}, (n, x)
                y = x
                for _ in range(2 ** a + 1):
                    y = F[y]
                assert y == _rotate(x, 2 ** a, n)
        for x in range(1 << n):                                                                   # Lemma 5.13
            if p[x] == 0:
                assert all(p[cycles[ends[x ^ 1 << j]][0]] <= (1 if n >= 4 and not lengths[x] else 2) for j in range(n))
        E = _one_flip_graph(cycles, ends, n)                                                      # Lemma B.9, Theorem 5.16
        assert _in_W(n) == any(E[c] & with111 for c in range(len(E)) if c not in with111), n
        (K,) = _closed_classes(E)
        if n & (n - 1):
            assert set(range(len(E))) - with111 <= K and bool(K & with111) == _in_W(n)            # also Lemma B.10
            assert set.union(*(_codes(x, n) for c in K for x in cycles[c])) >= set(range(7))
        else:
            assert [cycles[c] for c in K] == [[0]]
        domain = {c for c, C in enumerate(cycles) if lengths[C[0]] and p[C[0]] == 0}
        assert all(lengths[x] and p[x] == 0 for c in domain for x in cycles[c])
        assert all(x in cycles[ends[x]] for x in range(1 << n) if lengths[x] and p[x] == 0)       # domain states are periodic


def test_rule_26_waves():
    """Proposition 5.15 for all admissible n, a, p with n <= 130, and Figure 3 for n = 31 and 42."""
    assert (r"the flip of Proposition~\ref{26:prop:exist}, from a domain state into a cycle that contains $\code{111}$: $\chi+2$"
            in " ".join(_body().split()))
    seen = set()
    for n in range(3, 131):
        for a in range(0, 7):
            for p in (1, 2):
                M, rest = divmod(n - p, 2 ** (a + 1) + 1)
                if rest or M < 1 or not (a == 0 and p == 2 or a >= 1 and M % 2 ** a == 0 and (M // 2 ** a - p) % 2 == 0):
                    continue
                y, r, d = _wave(n, a, p), 2 ** a, 2 ** (a + 1) + 1
                u, with111 = y, False
                for _ in range(r + 1):
                    with111 |= 7 in _codes(u, n)
                    u = _rotate(_image(26, u, n), 1, n)
                assert u == _rotate(y, d, n) and with111, (n, a, p)
                x = y ^ 1 << (p - 1)
                assert sorted(_lengths(y, n))[:p + 1] == [1] * p + [d] and min(_lengths(x, n)) >= 3, (n, a, p)
                assert len(_lengths(y, n)) == len(_lengths(x, n)) + 2, (n, a, p)                  # Table 2, row 26, column (3)
                seen.add(n)
    assert seen == {n for n in range(3, 131) if _in_W(n)} and {31, 42} <= seen


def test_rule_26_the_set_W():
    """Lemma B.8 and the numbers that the text gives for W; k* from the definitions and in the data files."""
    moduli = [2 ** b * (2 ** b + 1) for b in range(2, 9)]
    by_congruences = lambda n: n % 3 == 2 and n >= 5 or any(n % B == 2 and n > 2 or n % B == 1 + B // 2 for B in moduli)
    fermat = [2 ** 2 ** e + 1 for e in range(4)]
    for n in range(3, 20000):
        assert _in_W(n) == by_congruences(n), n
        assert n % 2 or _in_W(n) == (n > 2 and any((n - 2) % (f * (f - 1)) == 0 for f in fermat)), n
    assert moduli[:3] == [20, 72, 272] and [f * (f - 1) for f in fermat] == [6, 20, 272, 65792]
    assert all(_in_W(2 ** k) == (k % 2 == 1) for k in range(2, 40))
    text = " ".join(_body().split())
    for words in (r"The first moduli are $B=20$, $72$ and $272$: (W2) and (W3) give $n\equiv2,11\pmod{20}$, $n\equiv2,37\pmod{72}$ and "
                  r"$n\equiv2,137\pmod{272}$", r"that is, of $6$, $20$, $272$, $65\,792$ or a later one of these numbers",
                  r"$W$ is a union of residue classes: $n\equiv2\pmod3$, $n\equiv2$ or $11\pmod{20}$, $n\equiv37\pmod{72}$, and further ones"):
        assert words in text, words
    assert (1 + 20 // 2, 1 + 72 // 2, 1 + 272 // 2) == (11, 37, 137)
    assert 72 % 3 == 0 and 37 % 3 != 2                                        # 2 mod 72 is contained in 2 mod 3, 37 mod 72 is not
    k = _kstar()
    assert all(k[(26, n)] == _kstar_26(n) for n in range(4, 23))
    assert all(_covers(26, n) == (_kstar_26(n) == 0) for n in range(3, 31))
    for n in (3, 4, 5, 7, 9):                                                                    # at most 6 cycles
        assert _from_the_definitions(26, n)[2] == ([0] * 7 + [_kstar_26(n)] if n != 4 else [0, 1, 1, 2, 1, 1, 2, 2]), n
    assert sorted(_lengths(_wave(22, 1, 2), 22)) == [1, 1, 5, 5, 5, 5]        # "At n = 22 there are cycles with a = 1, ell = 4, p = 2"
    assert 6 in _jsonl("proofs_94_26/out/g1_26.jsonl")[22]["c_of_cycles_with_111"]


def test_rule_26_in_words():
    """Sentences on rule 26 outside the numbered statements, and parts of statements that the tests above compute but do not read.
    What they say is computed in test_table_against_data_files (the values), test_rule_26_on_all_states, test_rule_26_waves and
    test_rule_26_the_set_W; what is computed only here stands next to the sentence."""
    text = " ".join(_body().split())
    rules = re.findall(r"\\item \\emph\{Rules? ([0-9]+)(?: and ([0-9]+))?\.\}", _statement("thm:main"))
    assert [int(r) for pair in rules for r in pair if r] == [154, 43, 142, 94, 26]                     # five rules
    assert 5 + 3 + 1 + 2 + 2 == int(_macros()["NumSwitching"])                     # treated here; 35, 73, 37; 45; 122, 22; and 60, 90 in the note
    _says("thm:main", r"\emph{Rule 154.} For every $n\ge3$: $\kst=1$ if $n$ is a power of two, and $\kst=0$ otherwise",
          r"\emph{Rules 43 and 142.} For every $n\ge4$: $\kst=1$ if $4\mid n$, and $\kst=0$ otherwise",
          r"\emph{Rule 94.} For every $n\ge3$: $\kst=1$ if $3\mid n$ or $n=4$, and $\kst=0$ otherwise",
          r"\emph{Rule 26.} For every $n\ge3$: $\kst=2$ if $n$ is a power of $4$; $\kst=0$ if $n$ is not a power of two and lies in the set "
          r"$W$ of Theorem~\ref{26:thm:all}, a union of residue classes; and $\kst=1$ otherwise")
    _says("26:def:gaps", r"if $x$ has a single one, its gap is $n$")
    _says("26:thm:waves", r"Consequently, if $n$ is even, then $p$ is even and $2^{a+1}\mid \ell$; if $n$ is odd, then either $a=0$, $p$ is even "
          r"and $\ell$ is odd, or $a\ge1$ and $p$ and $\ell/2^a$ are odd")
    _says("26:prop:exist", r"$p\in\{1,2\}$, $\ell\ge1$ and $n=p+\ell d$")
    _says("26:lem:arith", r"with $n=p+\ell(2^{a+1}+1)$ iff $n\in W$", r"iff $n-2$ is a positive multiple of $f(f-1)$ for some Fermat number")
    for words in (
            # abstract, introduction, Section 3
            r"We determine $\kst$ for five rules", r"on the arithmetic of $n$, for three reasons",
            r"The present paper proves the dependence on $n$ for five of these classes",
            r"For three further classes it states the dependence on $n$ (for one of them from $n=10$ on, for another one from $n=11$ on), for a fourth one "
            r"it does so at every $n\ge4$ that is not a power of two, and for two more in part",
            r"A single flip leads from a cycle without $\code{111}$ into one with $\code{111}$ only if the latter carries one or two of these "
            r"patterns, and such cycles exist for certain $n$ only",
            r"for even $n$, $n\in W$ iff $n-2$ is a positive multiple of $f(f-1)$ for some Fermat number $f$",
            r"For the other $n$ every cycle that does not contain $\code{111}$ is noise-selected, and $\kst=0$ iff some cycle that contains "
            r"$\code{111}$ is noise-selected as well",
            r"long domains that all have the same length $2^b+1$, and the short domains move through the long ones",
            r"version~2 had it for $n=2^k$ with $k=2$, $k=4$ and odd $k$", r"Parts~H to~O of \texttt{paper/TRACE.md}",
            r"the question which of the cycles that contain $\code{111}$ belong to it",
            # Section 4
            r"is entered by one flip from a cycle that does not contain it has one or two short domains",
            r"the time between two consecutive jumps of short domains over the same long domain is an odd multiple of $2^{b-1}$",
            # Section 5
            r"For even $k$ the value of $\kst$ is $2$; this is proved in Theorem~\ref{26:thm:all}",
            r"\chi(x)\equiv n\pmod 2\qquad\text{for every }x\ne\zero",
            r"every short domain jumps over one of them every three steps", r"Left, $n=42=2+8\cdot5$; right, $n=31=1+6\cdot5$",
            r"$k_v$ was computed for $3\le n\le\WDefTop$ and all codes",
            r"some of their orbits end on a cycle that contains $\code{111}$ exactly if $n\in W$",
            # Section 6
            r"(vi)~for any of the five rules and for rules 73, 37, 45 and 30, which cycles small noise selects as a function of $n$",
            r"It is not determined which of the cycles that contain $\code{111}$ lie in the closed class if $n\in W$ is not a power of two",
            r"This subsection states further results on rules 35, 22, 94, 122, 73, 37, 45 and 30"):
        assert words in text, words
    # "At n = 22 there are cycles with ..."
    assert (r"At $n=22$ there are cycles with $a=1$, $\ell=4$ and $p=2$, that is, with $\chi=6$, four long domains, of length $5$, and "
            r"$F^3=\sigma^2$") in text
    y = z = _wave(22, 1, 2)
    for _ in range(3):
        z = _image(26, z, 22)
    assert sorted(_lengths(y, 22)) == [1, 1, 5, 5, 5, 5] and z == _rotate(y, 2, 22)
    # "only a <= 1 occurs; a = 2 begins at n = 37"
    assert r"In these ranges only $a\le1$ occurs in Theorem~\ref{26:thm:waves}; $a=2$ begins at $n=37$" in text
    smallest = {a: min(p + l * (2 ** (a + 1) + 1) for l in range(2 ** a, 2 ** (a + 2), 2 ** a) for p in range(1, 9)
                       if (l // 2 ** a - p) % 2 == 0) for a in range(1, 6)}
    assert smallest[1] == 11 and smallest[2] == 37 and all(smallest[a] > 37 for a in range(3, 6))
    with open(os.path.join(ROOT, "verify_26_all/out/cycles.txt")) as fh:
        assert set(re.findall(r"^ +a=(\d+) M=", fh.read(), flags=re.M)) == {"0", "1"}
    # what the statement on the use of AI says about the verification of the document, in the words of the report
    report = _source("VERIFICATION_26_all.md")
    for in_paper, in_report in (
            ("It found no false statement in a theorem, proposition or lemma", "found no false statement on the way to it"),
            ("found one false sentence in a remark that no proof uses", "**ERROR: one, in a remark that no proof uses**"),
            (r"two places in the proof of Theorem~\ref{26:thm:waves} where a reason of one line was missing",
             "**GAP: two, both in the proof of Theorem 4, each closed by one line**")):
        assert in_paper in text and in_report in report, in_paper


def test_rule_73():
    """Theorem 6.11 and Corollary 6.12: walls on all states, the closed class and its codes from the one-flip graph for n <= 13 and from the
    verified graphs of 15 December up to n = 30; and the numbers of steps that the outline gives for the states all of whose runs have odd length
    (the eight steps from tree73.txt, for states that i -> -i fixes and that have the cell 0 in the class of the ones)."""
    _says("73:thm:main", r"on a ring of $n\ge3$ cells", r"Every wall of a non-constant state $x$ is a wall of $Fx$, on the same cells. "
          r"Hence all states of a cycle have the same walls",
          r"If $n\ge10$, then $\Gone$ has a unique closed class $K$, and the states of the cycles in $K$ jointly contain all eight codes. "
          r"Hence $\Sel=K$, $\gmin=m-1$, and $k_v=0$ for every code $v$", r"Consequently, $\kst=0$ for every $n\ge10$")
    _says("73:cor:class", r"[rule 109]", r"Theorem~\ref{73:thm:main}(b) and its consequence hold for rule 109 as well")
    text = " ".join(_body().split())
    f = lambda a, b, c: 73 >> (4 * a + 2 * b + c) & 1
    assert r"Rule 73 has $f(a,b,c)=1$ exactly for $abc\in\{\code{000},\code{011},\code{110}\}$" in text
    assert [v for v in range(8) if 73 >> v & 1] == [0, 3, 6]
    number = lambda g: sum(g(a, b, c) << (4 * a + 2 * b + c) for a in (0, 1) for b in (0, 1) for c in (0, 1))
    assert number(lambda a, b, c: f(c, b, a)) == 73 and number(lambda a, b, c: 1 - f(1 - a, 1 - b, 1 - c)) == 109

    def walls(x, n):
        c = [x >> i & 1 for i in range(n)]
        return {i for i in range(n) if (c[i - 1], c[i], c[(i + 1) % n], c[(i + 2) % n]) == (0, 1, 1, 0)}
    for n in range(3, 14):
        F = _step(73, n)
        full = (1 << n) - 1
        assert F[0] == full and F[full] == 0 and all(F[x] != full for x in range(1, full))
        assert all(walls(x, n) <= walls(F[x], n) for x in range(1, full))
        if n >= 10:
            cycles, ends = _cycles(F)
            closed = _closed_classes(_one_flip_graph(cycles, ends, n))
            assert len(closed) == 1
            K = next(iter(closed))
            assert set().union(*(_codes(x, n) for c in K for x in cycles[c])) == set(range(8))
            for c, C in enumerate(cycles):                      # the cycles with at most one window of more than one cell lie in K
                w = sorted(walls(C[0], n))
                gaps = [(b - a - 1) % n + 1 - 2 for a, b in zip(w, w[1:] + w[:1])]
                if w and max(gaps) <= 3 and sum(g > 1 for g in gaps) <= 1:
                    assert c in K
            seed = {ends[1], ends[full - 1]}                    # an edge from {0, 1}
            assert seed != {ends[0]}
    assert all(_covers(73, n) and len(_verified(73, n)["closed"]) == 1 for n in range(10, 31))
    # the outline: how far from 0 a state is that has only runs of odd length and whose orbit reaches 0
    for words in (r"does so in at most two steps if $3\ndiv n$ and in at most five if $n\equiv6\pmod{12}$",
                  r"if $n\equiv12\pmod{24}$ and $n\ge36$, one that is fixed by the reflection $i\mapsto-i$ and whose runs of ones begin and end on even "
                  r"cells, like the states on the orbit of $e_0$, does so in at most eight",
                  r"But the orbit of $e_0$ could reach $\zero$ only after $n/2$ steps or more"):
        assert words in text, words
    for n in (8, 10, 14, 16, 18):
        steps = {0: 0}

        def odd(x):
            c = [x >> i & 1 for i in range(n)]
            b = [i for i in range(n) if c[i] != c[i - 1]]
            return bool(b) and all((q - p) % 2 for p, q in zip(b, b[1:] + [b[0] + n]))
        states, images = {x for x in range(1, (1 << n) - 1) if odd(x)}, {}
        for x in states:
            images.setdefault(_image(73, x, n), []).append(x)
        level = [0]
        while level:
            level = [x for y in level for x in images.get(y, []) if x not in steps]
            steps.update(dict.fromkeys(level, len(steps) and max(steps.values()) + 1))
        assert max(steps.values()) == (5 if n % 12 == 6 else 2) and 1 not in steps, n
    tree = _source("proofs_73/out/tree73.txt")
    assert re.findall(r"n=(\d+) symmetric odd states by depth: [\d ]+; largest depth (\d+); e_0 has a depth: no", tree) == [
        (str(n), "8") for n in (36, 60, 84, 108, 132)]
    x = [int(c) for c in "000000010111011100000111011101000000"]     # the condition on the even cells is needed: this state takes twelve steps
    b = [i for i in range(36) if x[i] != x[i - 1]]
    assert all(x[i] == x[-i % 36] for i in range(36)) and all((q - p) % 2 for p, q in zip(b, b[1:] + [b[0] + 36])) and x[b[0]] == 1 and b[0] % 2
    x, t = sum(c << i for i, c in enumerate(x)), 0
    while x:
        x, t = _image(73, x, 36), t + 1
    assert t == 12
    for words in (r"leads to a cycle that has walls and whose windows all have one, two or three cells",
                  r"it contains every cycle of this kind in which at most one window has more than one cell"):
        assert words in text, words


def _runs(x, n):
    """The maximal runs of a state that is not constant, in cyclic order: (symbol, length)."""
    c = [x >> i & 1 for i in range(n)]
    b = [i for i in range(n) if c[i] != c[i - 1]]
    return [(c[i], j - i) for i, j in zip(b, b[1:] + [b[0] + n])]


def test_rule_37():
    """Theorem 6.13 and Corollary 6.14: part (a) on all states for n <= 14, (b) to (d) from the one-flip graph for n = 11..14 and from the verified
    graphs of 15 December up to n = 30; k_v = 1 by the flips of the selected states."""
    _says("37:thm:main", r"on a ring of $n\ge11$ cells",
          r"If $x$ is quiet, then $Fx$ is quiet and $F^2x=x$. A non-constant quiet state has at most $n/6$ runs of ones",
          r"$\Gone$ has a unique closed class $K$, and $K$ contains the cycle of every quiet state with $\lfloor n/6\rfloor$ runs of ones. Hence "
          r"$\Sel=K$ and $\gmin=m-1$",
          r"If $n\not\equiv0$ and $n\not\equiv5\pmod6$, then all states of the cycles in $K$ are quiet, $k_{\code{010}}=k_{\code{101}}=1$, and "
          r"$k_v=0$ for the six other codes $v$",
          r"If $n\equiv0$ or $n\equiv5\pmod6$, then the states of the cycles in $K$ jointly contain all eight codes, so $k_v=0$ for every code $v$",
          r"Consequently, for every $n\ge11$: $\kst=0$ if $n\equiv0$ or $n\equiv5\pmod6$, and $\kst=1$ otherwise")
    _says("37:cor:class", r"[rule 91]", r"The same values of all $k_v$ and of $\kst$ hold for rule 91 at every $n\ge11$")
    text = " ".join(_body().split())
    for words in (r"One step turns a run of $b\ge3$ zeros into $b-2$ ones on its inner cells, a run of at least two ones into zeros, and an isolated one "
                  r"into a one", r"a run of $a$ ones has the length $a+1$ and a run of $b$ zeros the length $b-1$",
                  r"some two neighbouring borders stand still at a distance of at least $4$",
                  r"the disturbance passes one run in three steps, on both sides",
                  r"if at least seven cells are spare, one flip leads to a cycle of quiet states with $k+1$ runs of ones",
                  r"Quiet states contain neither $\code{010}$ nor $\code{101}$, but single flips of them do"):       # computed in test_37.py
        assert words in text, words
    f = lambda a, b, c: 37 >> (4 * a + 2 * b + c) & 1
    assert r"Rule 37 has $f(a,b,c)=1$ exactly for $abc\in\{\code{000},\code{010},\code{101}\}$" in text
    assert [v for v in range(8) if 37 >> v & 1] == [0, 2, 5]
    number = lambda g: sum(g(a, b, c) << (4 * a + 2 * b + c) for a in (0, 1) for b in (0, 1) for c in (0, 1))
    assert number(lambda a, b, c: f(c, b, a)) == 37 and number(lambda a, b, c: 1 - f(1 - a, 1 - b, 1 - c)) == 91
    assert (r"if it is constant, or if each of its maximal runs of zeros has at least four cells and each of its maximal runs of ones at "
            r"least two") in text
    quiet = lambda x, n: x in (0, (1 << n) - 1) or all(l >= (2 if s else 4) for s, l in _runs(x, n))
    ones = lambda x, n: 0 if x in (0, (1 << n) - 1) else sum(s for s, _ in _runs(x, n))
    for n in range(3, 15):
        F = _step(37, n)
        calm = [x for x in range(1 << n) if quiet(x, n)]
        assert all(quiet(F[x], n) and F[F[x]] == x and 6 * ones(x, n) <= n for x in calm)
        for x in range(1, (1 << n) - 1):                        # the first sentence of the outline: runs of F x inside the runs of x
            c, y = [x >> i & 1 for i in range(n)], [F[x] >> i & 1 for i in range(n)]
            for i in range(n):
                a, b = c[i - 1], c[(i + 1) % n]
                assert y[i] == (int(a == b == 0) if c[i] else int(a == b))
        if n >= 11:
            cycles, ends = _cycles(F)
            closed = _closed_classes(_one_flip_graph(cycles, ends, n))
            assert len(closed) == 1
            K = next(iter(closed))
            have = set().union(*(_codes(x, n) for c in K for x in cycles[c]))
            assert all(ends[x] in K for x in calm if ones(x, n) == n // 6)
            if n % 6 in (0, 5):
                assert have == set(range(8))
            else:
                assert have == set(range(8)) - {2, 5} and all(quiet(x, n) for c in K for x in cycles[c])
                assert {2, 5} <= set().union(*(_codes(x ^ 1 << j, n) for c in K for x in cycles[c] for j in range(n)))
    for n in range(11, 31):
        v = _verified(37, n)["closed"]
        assert len(v) == 1 and v[0]["codes"] == (set(range(8)) if n % 6 in (0, 5) else set(range(8)) - {2, 5}), n


def test_rule_45():
    """Theorem 6.15 and Corollary 6.16: (a) and (b) on all states and cycles for n <= 14, (c) and (d) from the one-flip graph for n <= 13 and
    from the verified graphs of 15 December; the orbits of e_0 and 1 + e_0 for powers of two (n = 32 and 64 from the outputs of the document)."""
    _says("45:thm:main", r"on a ring of $n\ge4$ cells", r"For every state $x$ the period of $Fx$ is that of $x$ or half of it",
          r"The states of a cycle jointly contain all eight codes, with these exceptions: the cycle $\{\zero,\one\}$ and, if $3\mid n$, the three "
          r"rotations of $(\code{001})^{n/3}$, which are fixed points, and the cycle of the three rotations of $(\code{011})^{n/3}$. No state outside "
          r"the last four cycles has an orbit that ends on one of them",
          r"If $n$ is not a power of two, every closed class of $\Gone$ contains a cycle whose states jointly contain all eight codes. Hence $k_v=0$ "
          r"for every code $v$, and $\kst=0$",
          r"If $n$ is a power of two, then either $k_v=0$ for every code $v$ and $\kst=0$, or $\Sel=\{\{\zero,\one\}\}$ and $\kst=1$. The second case "
          r"can only occur if the orbits of $e_0$ and of $\one+e_0$ both end on $\{\zero,\one\}$")
    _says("45:cor:class", r"[rules 75, 89 and 101]", r"Parts (c) and (d) of Theorem~\ref{45:thm:main} hold for rules 75, 89 and 101 as well")
    text = " ".join(_body().split())
    f = lambda a, b, c: 45 >> (4 * a + 2 * b + c) & 1
    assert r"Rule 45 has $f(a,b,c)=1$ exactly for $abc\in\{\code{000},\code{010},\code{011},\code{101}\}$" in text
    assert [v for v in range(8) if 45 >> v & 1] == [0, 2, 3, 5]
    number = lambda g: sum(g(a, b, c) << (4 * a + 2 * b + c) for a in (0, 1) for b in (0, 1) for c in (0, 1))
    assert {number(lambda a, b, c: f(c, b, a)), number(lambda a, b, c: 1 - f(1 - a, 1 - b, 1 - c)), number(lambda a, b, c: 1 - f(1 - c, 1 - b, 1 - a))} == {
        75, 89, 101}
    period = lambda x, n: next(p for p in range(1, n + 1) if n % p == 0 and _rotate(x, p, n) == x)
    for n in range(4, 15):
        F, full = _step(45, n), (1 << n) - 1
        P = [period(x, n) for x in range(1 << n)]
        assert all(P[F[x]] in (P[x], P[x] / 2) for x in range(1 << n))
        cycles, ends = _cycles(F)
        special = {frozenset({0, full})}
        if n % 3 == 0:
            third = sum(1 << i for i in range(0, n, 3))
            special |= {frozenset({_rotate(third, k, n)}) for k in range(3)} | {frozenset(full ^ _rotate(third, k, n) for k in range(3))}
        lacking = {frozenset(c) for c in cycles if set().union(*(_codes(x, n) for x in c)) != set(range(8))}
        assert lacking == special, n
        for c, C in enumerate(cycles):
            if frozenset(C) in special and 0 not in C:
                assert [x for x in range(1 << n) if ends[x] == c] == sorted(C)
        if n <= 13:
            closed = _closed_classes(_one_flip_graph(cycles, ends, n))
            if n & n - 1:
                assert all(any(frozenset(cycles[c]) not in special for c in K) for K in closed)
            else:
                assert {ends[1], ends[full ^ 1]} == {ends[0]} and closed == {frozenset({ends[0]})}
    for n in range(8, 31):
        assert _verified(45, n) is None or _covers(45, n) == (n != 8), n

    def ends_on_uniform(x, n):
        seen, full = set(), (1 << n) - 1
        while x not in seen:
            seen.add(x)
            x = ((x << 1 | x >> n - 1) ^ (x | ~(x >> 1 | x << n - 1))) & full
        return x in (0, full)
    assert [[ends_on_uniform(s, n) for s in (1, (1 << n) - 2)] for n in (4, 8, 16)] == [[True] * 2, [True] * 2, [False] * 2]
    orbits = re.findall(r"n = 32, orbit of (e_0|1 \+ e_0): cycle of length \d+ after \d+ steps, period of its states (\d+)(?= n =)",
                        _source("proofs_45/out/orbit45.txt"))
    assert orbits == [("e_0", "32"), ("1 + e_0", "32")]
    assert "VERIFIED: F^5720088039686(x0) is the rotation by 26 cells of F^113385433745(x0), and not constant" in _source("proofs_45/out/n64/verify.txt")    # n = 64


def test_rule_30():
    """Theorem 6.17 and Corollary 6.18: (a) and (b) on all states and cycles for n <= 14, (c) from the one-flip graph for n <= 13; the values that the
    text gives for the ring sizes 3 * 2^k and 5 * 2^k from the outputs of the document."""
    _says("30:thm:main", r"on a ring of $n\ge4$ cells", r"If $Fx$ is not constant, its period is that of $x$ or half of it. If $Fx=\one$, then $3\mid n$ "
          r"and $x$ is a rotation of $(\code{001})^{n/3}$. If $Fx=\zero$, then $x$ is constant",
          r"The states of a cycle jointly contain all eight codes, with these exceptions: the cycle $\{\zero\}$; if $2\mid n$, the two checkerboard states, "
          r"which are fixed points and have no other preimage than themselves; if $5\mid n$, the cycle of the five rotations of $(\code{11100})^{n/5}$; and "
          r"if $12\mid n$, the four cycles of the rotations of $(\code{111110000100})^{n/12}$",
          r"If $n$ has neither the form $3\cdot2^k$ nor the form $5\cdot2^k$ with $k\ge0$, every closed class of $\Gone$ contains a cycle whose states "
          r"jointly contain all eight codes. Hence $k_v=0$ for every code $v$, and $\kst=0$")
    _says("30:cor:class", r"[rules 86, 135 and 149]", r"Part (c) of Theorem~\ref{30:thm:main} holds for rules 86, 135 and 149 as well")
    text = " ".join(_body().split())
    f = lambda a, b, c: 30 >> (4 * a + 2 * b + c) & 1
    assert r"Rule 30 has $f(a,b,c)=1$ exactly for $abc\in\{\code{001},\code{010},\code{011},\code{100}\}$" in text
    assert [v for v in range(8) if 30 >> v & 1] == [1, 2, 3, 4] and all(f(a, b, c) == a ^ (b | c) for a in (0, 1) for b in (0, 1) for c in (0, 1))
    number = lambda g: sum(g(a, b, c) << (4 * a + 2 * b + c) for a in (0, 1) for b in (0, 1) for c in (0, 1))
    assert {number(lambda a, b, c: f(c, b, a)), number(lambda a, b, c: 1 - f(1 - a, 1 - b, 1 - c)), number(lambda a, b, c: 1 - f(1 - c, 1 - b, 1 - a))} == {
        86, 135, 149}
    period = lambda x, n: next(p for p in range(1, n + 1) if n % p == 0 and _rotate(x, p, n) == x)
    word = lambda w, n: sum(1 << i for i in range(n) if w[i % len(w)] == "1")

    def left_out(n):
        while n % 2 == 0:
            n //= 2
        return n in (3, 5)
    for n in range(4, 15):
        F, full = _step(30, n), (1 << n) - 1
        P = [period(x, n) for x in range(1 << n)]
        thirds = {_rotate(word("001", n), k, n) for k in range(3)} if n % 3 == 0 else set()
        assert all(x in (0, full) if F[x] == 0 else x in thirds if F[x] == full else P[F[x]] in (P[x], P[x] / 2) for x in range(1 << n))
        cycles, ends = _cycles(F)
        special = {frozenset({0})}
        if n % 2 == 0:
            special |= {frozenset({word(w, n)}) for w in ("01", "10")}
            assert all(F.count(word(w, n)) == 1 and F[word(w, n)] == word(w, n) for w in ("01", "10"))
        for w, count in (("11100", 1), ("111110000100", 4)):
            if n % len(w) == 0:
                turns = {_rotate(word(w, n), k, n) for k in range(len(w))}
                found = {frozenset(C) for C in cycles if set(C) & turns}
                assert len(found) == count and set().union(*found) == turns
                special |= found
        lacking = {frozenset(c) for c in cycles if set().union(*(_codes(x, n) for x in c)) != set(range(8))}
        assert lacking == special, n
        if n <= 13:
            closed = _closed_classes(_one_flip_graph(cycles, ends, n))
            good = all(any(frozenset(cycles[c]) not in special for c in K) for K in closed)
            assert good or left_out(n)
            assert good == (n not in (5, 6)), n
    # the ring sizes that (c) leaves out, and the range of the study
    for words in (r"$\kst=0$ for $n=10$, $20$, $40$ and for $n=12$, $24$, $48$", r"$\kst=2$ for $n=3$ and $\kst=1$ for $n=5$ and $n=6$",
                  r"For the larger ring sizes of these two forms, from $n=80$ on, the value is open",
                  r"$\kst$ is not known for the ring sizes of the forms $3\cdot2^k$ and $5\cdot2^k$ from $n=80$ on",
                  r"By computation its index is $0$ at every $n$ with $7\le n\le24$"):
        assert words in text, words
    assert min(n for n in range(49, 200) if left_out(n)) == 80 and {n for n in range(7, 80) if left_out(n)} == {10, 20, 40, 12, 24, 48}
    graphs = dict(re.findall(r"rule=30 n=(\d+) cycles=\d+ closed_classes=1 closed_class_0: scc=\d+ size=\d+ codes=(\d+)", _source("proofs_30/out/g1_30.txt")))
    assert {int(n) for n, c in graphs.items() if c == "01234567"} == set(range(3, 25)) - {3, 5, 6}
    assert {int(r["n"]): int(r["kstar"]) for r in _csv("data/fw_sweep.csv") if r["rule"] == "30"} == {n: int(n in (5, 6)) for n in range(4, 21)}
    orbits = _source("proofs_30/out/orbit30.txt")
    for start in (r"n = 48, orbit of e_0:", r"n = 48, orbit of (111110000100)^4 + e_0:", r"n = 40, orbit of (11100)^8 + e_0:"):
        rest = orbits[orbits.index(start) + len(start):]
        assert re.match(r" cycle of length \d+ after \d+ steps, period of its states (40|48), all eight codes", rest), start
    assert re.findall(r"rule=30 n=(3|5|6) .*?k\*=(\d+)", _source("proofs_30/out/direct30.txt")) == [("3", "2"), ("5", "1"), ("6", "1")]


def _between(start, end):
    """The text from one string to the next occurrence of the other, white space normalised."""
    body = _body()
    i = body.index(start)
    return " ".join(body[i:body.index(end, i + len(start))].split())


def test_results_in_the_abstract_and_the_introduction():
    """The sentences of the abstract and of the paragraph "Results" that give k*, in the words of the paper, each next to the
    same claim on the computed values (n <= 22 from the data files, n <= 30 from the verified graphs)."""
    k = _kstar()
    pow2 = lambda n: n & (n - 1) == 0
    claims = [
        (154, 3, lambda n: int(pow2(n)), r"For rule 154, $\kst=1$ if $n$ is a power of two and $\kst=0$ otherwise ($n\ge3$)",
         r"For rule 154, $\kst=1$ if $n$ is a power of two and $\kst=0$ otherwise, for every $n\ge3$"),
        (43, 4, lambda n: int(n % 4 == 0),
         r"For rules 43 and 142, $\kst=1$ if $4$ divides $n$ and $\kst=0$ otherwise ($n\ge4$)",
         r"For rules 43 and 142, $\kst=1$ if $4\mid n$ and $\kst=0$ otherwise, for every $n\ge4$"),
        (142, 4, lambda n: int(n % 4 == 0), "", ""),
        (94, 3, lambda n: int(n % 3 == 0 or n == 4),
         r"For rule 94, $\kst=1$ if $3$ divides $n$ or $n=4$, and $\kst=0$ otherwise ($n\ge3$)",
         r"For rule 94, $\kst=1$ if $3\mid n$ or $n=4$, and $\kst=0$ otherwise, for every $n\ge3$"),
        (35, 3, lambda n: int(n % 3 == 0), r"For rule 35, $\kst=1$ if $3$ divides $n$ and $\kst=0$ otherwise ($n\ge3$)",
         r"For rule 35, $\kst=1$ if $3\mid n$ and $\kst=0$ otherwise, for every $n\ge3$"),
        (73, 10, lambda n: 0, r"for rule 73, $\kst=0$ for every $n\ge10$",
         r"For rules 73 and 109, which form a class, $\kst=0$ for every $n\ge10$"),
        (37, 11, lambda n: int(n % 6 not in (0, 5)), r"for rule 37, $\kst=0$ if $n$ is $0$ or $5$ mod $6$ and $\kst=1$ otherwise ($n\ge11$)",
         r"For rules 37 and 91, which form a class, $\kst=0$ if $n\equiv0$ or $n\equiv5\pmod6$ and $\kst=1$ otherwise, for every $n\ge11$"),
        (45, 4, lambda n: 0 if n & n - 1 else None, r"for rule 45, $\kst=0$ for every $n\ge4$ that is not a power of two",
         r"For rules 45, 75, 89 and 101, which form a class, $\kst=0$ for every $n\ge4$ that is not a power of two"),
        (30, 4, lambda n: None if n in (5, 6) else 0,
         r"and for rule 30, $\kst=0$ for every $n\ge4$ that has neither the form $3\cdot2^k$ nor the form $5\cdot2^k$",
         r"$\kst=0$ for every $n\ge4$ that has neither the form $3\cdot2^k$ nor the form $5\cdot2^k$ with $k\ge0$"),
        (122, 3, lambda n: 1 if n % 2 else None, "",
         r"For rule 122, $\kst\le1$ for every $n\ge3$, and $\kst=1$ for every odd $n$"),
        (26, 3, _kstar_26,
         r"For rule 26 ($n\ge3$), $\kst=2$ if $n$ is a power of $4$; $\kst=0$ if $n$ is not a power of two and lies in an explicit union of "
         r"residue classes, the first of which are $2$ mod $3$ and $2$ and $11$ mod $20$; and $\kst=1$ otherwise",
         r"For rule 26, $\kst=2$ if $n$ is a power of $4$, $\kst=0$ if $n$ is not a power of two and lies in the set $W$ of "
         r"Theorem~\ref{26:thm:all}, and $\kst=1$ otherwise, for every $n\ge3$"),
    ]
    abstract = _between(r"\begin{abstract}", r"\end{abstract}")
    results = _between(r"\paragraph{Results.}", r"\paragraph{What was known.}")
    for rule, start, value, in_abstract, in_results in claims:
        assert in_abstract in abstract and in_results in results, rule
        for n in range(max(start, 4), 23):
            if (rule, n) in k and value(n) is not None:
                assert k[(rule, n)] == value(n), (rule, n)
    assert all(k[(122, n)] <= 1 for n in range(4, 23))


def test_section_on_open_cases():
    """The statements of Section 6.2 that have a ring size, a residue or a bound typed by hand: words and values."""
    text = _between(r"\subsection{Open cases}", r"\subsection{Further statements, with proofs in the repository}")
    top = int(_macros()["ExtNmax"])
    covers = lambda rule: {n for n in range(8, top + 1) if not (rule == 45 and n % 2 and not _verified(45, n))
                           and _covers(rule, n)}
    for words, holds in (
            (r"Class 37: $\kst=0$ if $n\equiv0$ or $n\equiv5\pmod6$, and $\kst=1$ otherwise, for every $n\ge8$; this is "
             r"Theorem~\ref{37:thm:main} with Corollary~\ref{37:cor:class} for $n\ge11$ and a computed value at the smaller $n$",
             covers(37) == {n for n in range(8, top + 1) if n % 6 in (0, 5)} and _covers(37, 7)                   # false at n = 7
             and all(_kstar()[(37, n)] == int(n % 6 not in (0, 5)) for n in range(8, 23))),
            (r"Class 45: $\kst=0$ for every $n\ge4$ that is not a power of two (Theorem~\ref{45:thm:main} and Corollary~\ref{45:cor:class})",
             {n for n in range(8, top + 1) if n & n - 1 and _verified(45, n)} <= covers(45)),
            (r"$\kst\ge1$ at $n=\KposFortyFive$ and $\kst=0$ at the other $n$ with $\OpenNmin\le n\le\ExtNmax$ ($n=\FortyFiveNotComputed$ was "
             r"computed only in the verification of the proof, \texttt{verify\_45/out/graph45.txt})",
             {n for n in range(8, top + 1) if _verified(45, n)} - covers(45) == {int(_macros()["KposFortyFive"])}
             and re.search(r" n=%s \(mod rotation\): [^\[]*closed classes 1: \[[^\]]*codes together all\]" % _macros()["FortyFiveNotComputed"],
                           _source("verify_45/out/graph45.txt"))),
            (r"For $n=2^k$ the index is $0$ or $1$; it is $0$ if one of the orbits of $e_0$ and of $\one+e_0$ does not end on the cycle "
             r"$\{\zero,\one\}$. By computation both end on it for $n=4$ and $n=8$, and there $\kst=1$; neither does for $n=16$ and $n=32$, and the orbit "
             r"of $\one+e_0$ does not for $n=64$, so at these three ring sizes $\kst=0$ (the orbits are in \texttt{proofs\_45/out/}; at $n=64$ the orbit was "
             r"followed until a state that is not constant recurred up to a rotation, as the document on rule 45 describes). For $n=2^k\ge128$ the value is open",
             _kstar()[(45, 4)] == _kstar()[(45, 8)] == 1 and _covers(45, 16)),   # the orbits: test_rule_45
            (r"Class 73: $\kst=0$ for every $n\ge10$ (Theorem~\ref{73:thm:main} and Corollary~\ref{73:cor:class}); in the range of the study, "
             r"$\kst\ge1$ at $n=\KposSeventyThree$ only",
             set(range(10, top + 1)) <= covers(73) and set(range(8, 23)) - covers(73) == {int(_macros()["KposSeventyThree"])}),
            (r"for rule 122 itself, $\kst=1$ for every odd $n\ge3$, and $\kst$ is $0$ or $1$ for every even $n\ge4$",
             all(not _covers(122, n) for n in range(3, top + 1, 2))),
            (r"In this range $\kst=1$ exactly at $n=4$ and at the $n$ of the form $2^k\pm2$ with $k\ge3$",
             {int(n) for n in _macros()["KoneOneTwentyTwo"].split(",")} == {n for n in range(4, top + 1, 2) if n == 4 or n in {
                 2 ** k + s for k in range(3, 9) for s in (-2, 2)}} and {int(n) for n in _macros()["KzeroOneTwentyTwo"].split(",")} | {
                 int(n) for n in _macros()["KoneOneTwentyTwo"].split(",")} == set(range(4, top + 1, 2))),
            (r"at $n=3$ the zero state is the only cycle; at $n={}$\ZeroOnlyOneTwentyTwo{} it is computed that there is no other "
             r"closed class; for larger $k$ it is open", len(_cycles(_step(122, 3))[0]) == 1),
            (r"$\kst$ is known for every $n\ge3$ (Theorem~\ref{26:thm:all})", True),                 # test_rule_26_the_set_W
            (r"it is not proved whether the orbit of $e_0$ reaches $\zero$; at every such $n\le\SeedOneTwentyTwoTop$ the orbit was "
             r"computed, and it does not", _seed_122() == _macros()["SeedOneTwentyTwoTop"]),
            (r"For larger $n$ both are open, except that the zero state is not selected alone where the orbit of a single one "
             r"does not reach $\zero$, in particular if $4\mid n$ and $n$ is not a power of two "
             r"(Proposition~\ref{22:prop:seed}(c), (d))",
             all(_orbit_reaches_zero(22, n) == (n & (n - 1) == 0) for n in range(4, 41, 4))),
            (r"Where it was computed, this graph has exactly one closed class",
             all(len(_verified(r, n)["closed"]) == 1 for r in (22, 45, 122) for n in range(8, top + 1)
                 if _verified(r, n))),
            (r"Class 35: $\kst=1$ if $3\mid n$ and $\kst=0$ otherwise, for every $n\ge3$", True),
            (r"Class 60: $\kst\ge1$ iff $n$ is a power of two, for every $n\ge4$", True)):       # values: _kstar, above
        assert words in text and holds, words
    k = _kstar()
    assert all((k[(35, n)] == 1) == (n % 3 == 0) and k[(35, n)] <= 1 for n in range(4, 23))
    assert all((k[(r, n)] >= 1) == (n & (n - 1) == 0) for r in (60, 90) for n in range(4, 23))
    # "what is open": the numbered statements that Section 6.2 names must say what it takes from them
    _says("22:prop:seed", r"If $n$ is not a power of two, the states of $C_{\mathrm{seed}}$ jointly contain all eight codes, and "
          r"$\Sel\ne\{\{\zero\}\}$", r"If $\Sel=\{\{\zero\}\}$, the seed returns")


# The numbered statements of Sections 2, 3.1 and 3.2 and the Lean theorems on them.  Not in the list: Proposition 2.1,
# which has no Lean proof, and Theorem 3.1, whose parts (a) and (b) are Theorem 3.11 and Theorem 43:thm:main.
LEAN = {
    "lem:kzero": ["lemma_2_2"], "lem:edge": ["lemma_2_3"], "lem:sym": ["lemma_2_4"], "lem:reroot": ["lemma_2_5"],
    "lem:closure": ["lemma_2_6"], "lem:inclosed": ["lemma_2_7"], "thm:A": ["theorem_2_8"],
    "154:lem:local": ["rule154_local"], "154:lem:rule90": ["lemma_3_3"],
    "154:lem:nilpotent": ["lemma_3_4_a", "lemma_3_4_b_zero"], "154:lem:invariant": ["lemma_3_5"],
    "154:lem:collisions": ["lemma_3_6_in_particular"], "154:lem:periodic": ["lemma_3_7"],
    "154:lem:moves": ["lemma_3_8_a", "lemma_3_8_b"], "154:thm:pow2": ["theorem_3_9"], "154:thm:other": ["theorem_3_10"],
    "154:thm:main": ["theorem_3_11"],
    "43:lem:R": ["lemma_R"], "43:lem:wall": ["lemma_wall"], "43:lem:cons": ["lemma_cons"], "43:lem:flip": ["lemma_flip"],
    "43:lem:pairs": ["lemma_pairs"], "43:lem:pww": ["lemma_pww"], "43:lem:per": ["lemma_per_ab", "lemma_per_c"],
    "43:lem:half": ["lemma_half"], "43:thm:crystal": ["theorem_crystal"], "43:cor:div": ["corollary_div"],
    "43:prop:heal": ["proposition_heal"], "43:lem:levels": ["lemma_levels"], "43:lem:slides": ["lemma_slides"],
    "43:lem:Z": ["lemma_Z"], "43:thm:levels": ["theorem_levels"], "43:cor:ndiv": ["corollary_ndiv"],
    "43:thm:main": ["theorem_main"],
}


def test_lean_paragraph():
    """The paragraph on Lean in "Status of the proofs" against the files of lean/.  Lean itself is not run here."""
    body = _body()
    par = " ".join(body[body.index(r"Part of the paper is also checked by the proof assistant"):
                        body.index(r"\paragraph{Changes since version 2.}")].split())
    # "Lemmas 2.2 to 2.7 and Theorem 2.8", ..., "all numbered statements on rules 43 and 142": the statements with a Lean
    # proof are all numbered statements between the beginning of Section 2 and Section 3.3, two excepted
    part = body[body.index(r"\section{Setting}"):body.index(r"\subsection{Rule 94}")]
    env = r"\\begin\{(?:theorem|lemma|proposition|corollary|remark|definition)\}(?:\[[^\]]*\])?\\label\{([^}]*)\}"
    labels = re.findall(env, part)
    assert len(labels) == len(re.findall(r"\\begin\{(?:theorem|lemma|proposition|corollary|remark|definition)\}", part))
    assert [l for l in labels if l not in ("prop:order", "thm:main")] == list(LEAN)
    for words in (r"Lemmas~\ref{lem:kzero} to~\ref{lem:inclosed} and Theorem~\ref{thm:A}",
                  r"Lemmas~\ref{154:lem:local} to~\ref{154:lem:moves} and Theorems~\ref{154:thm:pow2} to~\ref{154:thm:main}",
                  r"all numbered statements on rules 43 and 142, Lemma~\ref{43:lem:R} to Theorem~\ref{43:thm:main}",
                  r"parts (a) and (b) of Theorem~\ref{thm:main}", r"There is no Lean proof of Proposition~\ref{prop:order}"):
        assert words in par, words
    # the numbers in the Lean names are the numbers of the paper (one counter in each section)
    for section, (start, end) in {2: (r"\section{Setting}", r"\section{The main theorem}"),
                                  3: (r"\section{The main theorem}", r"\subsection{Rules 43 and 142}")}.items():
        for i, l in enumerate(re.findall(env, body[body.index(start):body.index(end)]), 1):
            assert l in ("prop:order", "thm:main", "154:lem:local") or all(f"_{section}_{i}" in t for t in LEAN[l]), l
    # every theorem has its type and its axioms checked by one of the three files
    check = "\n".join(_read(f"../lean/AxiomCheck{x}.lean") for x in ("TheoremA", "Rule154", "Rule43_142"))
    for t in (t for ts in LEAN.values() for t in ts):
        assert f"#check ({t} : {t[0].upper()}{t[1:]})" in check and f"#print axioms {t}\n" in check, t
    log = _read("../verify_lean_43_142/axiom_check.log")
    printed = re.findall(r"depends on axioms: \[([^\]]*)\]", log)
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    assert len(printed) == 27 and all(set(a.split(", ")) <= allowed for a in printed)
    readme = _source("lean/README.md")
    assert "checks 14 theorems on rule 154, all depending on `propext`, `Classical.choice`, `Quot.sound`" in readme
    assert "now checks 25 theorems (23 depend on `propext`, `Classical.choice`, `Quot.sound`;" in readme
    for a in allowed:
        assert r"\texttt{%s}" % a in par, a
    for folder, _, files in os.walk(os.path.join(ROOT, "lean")):
        for f in files:
            if f.endswith(".lean") and ".lake" not in folder:
                with open(os.path.join(folder, f), encoding="utf-8") as fh:
                    assert not re.search(r"\b(sorry|admit|native_decide)\b|^\s*(axiom|unsafe)\b", fh.read(), flags=re.M), f
    # the differences that the paragraph names, in the words of the README
    for in_paper, in_readme in (
            (r"is stated for the cell $j=0$ only", "**Lemma 3.4(b).** Stated for the cell 0 only."),
            ("without the list of the three kinds of pairs", "The list of the three forms of a pair"),
            ("without its second sentence and without the list of the periodic states",
             'its other clause, "the periodic states are exactly the states of `M ∪ {0}`", is not stated'),
            (r"without the clause that the paths run through cycles contained in $M$",
             'The clause "through cycles contained in `M`" is not stated'),
            ("without the bound on the length of the path", "the bound is not stated"),
            ("speak of interior and isolated cells instead of the lengths of runs",
             "the Lean statements speak of interior and isolated cells and of every state of the lower level"),
            ("leave out the states that have neither, which need no slide",
             "a state without isolated and without interior cell, which the paper's (a) covers, is not covered and "
             "needs no slide"),
            (r"that $z$ has no isolated cell and $w$ walls is not proved in Lean",
             'the clause "`z` has no isolated cell and `w` walls"'),
            ("one clause that was added afterwards to the Lean form of",
             "One clause was added to `Lemma_2_4_general` and `Lemma_2_4` afterwards")):
        assert in_paper in par and in_readme in readme, in_paper
    for r in ("theorem_a", "rule154", "rule154_full", "43_142"):
        assert os.path.exists(os.path.join(ROOT, f"VERIFICATION_lean_{r}.md")), r


# ---------------------------------------------------------------- 8. figures

def test_figures_are_reproduced(tmp_path):
    """make_figures.py asserts the statements of its panel titles; here it runs into a temporary folder."""
    code = ("import sys; sys.dont_write_bytecode = True; sys.path.insert(0, %r); import make_figures as f; "
            "f.OUT = %r; print(f.fig_crystal_43()); print(f.fig_zero_154()); print(f.fig_wave_26())") % (HERE, str(tmp_path))
    out = subprocess.run([sys.executable, "-c", code], check=True, capture_output=True, text=True,
                         env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}).stdout
    assert "'tau_left': 1, 'tau_right': 11" in out and "16: {'transient': 8, 'period': 1}" in out
    assert "42: {'short': 2, 'long': 8, 'steps shown': 24}, 31: {'short': 1, 'long': 6, 'steps shown': 18}" in out
    for name in ("fig_crystal_43.pdf", "fig_zero_154.pdf", "fig_wave_26.pdf"):
        assert (tmp_path / name).stat().st_size > 1000
        assert os.path.exists(os.path.join(HERE, "figures", name)), f"figures/{name} is missing: run make_figures.py"


# ---------------------------------------------------------------- 9. the PDF builds

def test_pdf_builds(tmp_path):
    tex = os.environ.get("PDFLATEX", "pdflatex")
    if shutil.which(tex) is None:
        if os.environ.get("PAPER_ALLOW_NO_TEX") == "1":
            pytest.skip("no pdflatex on PATH (PAPER_ALLOW_NO_TEX=1)")
        pytest.fail("no pdflatex on PATH: the build of the PDF cannot be checked")
    r = subprocess.run(["bash", os.path.join(HERE, "build.sh"), str(tmp_path)], capture_output=True, text=True,
                       env={**os.environ, "PYTHON": sys.executable})
    assert r.returncode == 0, r.stdout[-2000:] + r.stderr[-4000:]
    pdf = tmp_path / "ring_size_paper.pdf"
    assert pdf.stat().st_size > 50_000
    log = (tmp_path / "ring_size_paper.log").read_text(errors="replace")
    assert "undefined" not in log.lower().replace("undefined control sequence", "X") or \
        not re.search(r"(Reference|Citation) `[^']*' .* undefined", log), "undefined reference or citation"
    assert not re.search(r"^! ", log, flags=re.M), "LaTeX error"
    try:
        from pypdf import PdfReader
    except ImportError:
        return
    text = "\n".join((p.extract_text() or "") for p in PdfReader(str(pdf)).pages)
    assert "??" not in text, "unresolved reference in the PDF"
    for needle in ("Theorem A", "Rule 154", "Rules 43 and 142", "Rule 94", "Rule 26", "References",
                   "Proofs of the lemmas for rule 94", "Proofs for rule 26"):
        assert needle in text, needle
    # the committed PDF has the same number of pages as a fresh build
    committed = os.path.join(HERE, "ring_size_paper.pdf")
    if os.path.exists(committed):
        assert len(PdfReader(committed).pages) == len(PdfReader(str(pdf)).pages), "paper/ring_size_paper.pdf is stale"


def test_sentences_changed_after_the_second_readings():
    """The four sentences of the text that were changed on 23 December 2026 (paper/TRACE.md, Part O), and the two values of
    data/fw_sweep.csv that made two of the old sentences false as they were written; then four of the places that were changed
    after the second readings of Sections 3.3 and 5.1 of the paper and after the reading of these changes, with the examples for the sentence of
    Section 4 and for the entry of Table 2 on rule 154; last the three places that were changed after the readings of Section 5.2 and of Sections 6.2 and 6.3,
    with the triples that pass (a) and (b) of the theorem on the cycles with 111 at n = 12."""
    text = " ".join(re.sub(r"(?<!\\)%.*", "", _read("ring_size_paper.tex")).split())
    for new in (r"Computed for $8\le n\le\ExtNmax$, $\kst=0$ at $n={}$\KzeroThirtySeven.",
                r"\item If $4\mid n$ and $n\ge8$: $\kst=1$ if $n$ is a power of two, and $\kst=0$ otherwise.",
                r"The cells between two consecutive walls (all cells outside the wall, if there is only one), a \emph{window},",
                r"For the ring sizes $n\ge10$ that (c) leaves out, the document reduces"):
        assert new in text, new
    for old in (r"Computed up to $n=\ExtNmax$, $\kst=0$", r"($n\ge8$), and $\kst=0$ otherwise",
                r"The cells between two consecutive walls, a \emph{window}", r"For the ring sizes that (c) leaves out"):
        assert old not in text, old
    sweep = {(int(r["rule"]), int(r["n"])): int(r["kstar"]) for r in _csv("data/fw_sweep.csv")}
    assert sweep[37, 6] == 0 and sweep[37, 7] == 0      # class 37: k* = 0 below n = 8 as well, so the sentence needs its lower end
    assert sweep[22, 4] == 1                            # rule 22: k* = 1 at n = 4, so part (iii) of Proposition 22:prop:cond starts at n = 8
    for new in (r"a flip of (3) that leads to another cycle gives an edge of $\Gone$, in both directions when both states are periodic; a flip that leaves the quantity unchanged can also stay on its cycle.",
                r"(for rule 94, where it is the set of the block words with $a=0$ and consists of three closed classes, together with Lemma~\ref{lem:sym})",
                r"inside $M$ a flip stays on its cycle or joins two cycles in both directions",
                r"\paragraph{Idea.} Let $n\ge5$. An occurrence of",
                r"$\chi(x)$ is the number of ones of $x$ whose next one in cyclic order lies on a cell of the other parity"):
        assert new in text, new
    for old in (r"the moves of (3) are edges of $\Gone$", r"\paragraph{Idea.} An occurrence of",
                r"is the number of cyclically consecutive pairs of ones", r"inside $M$ every flip joins two cycles"):
        assert old not in text, old
    step = lambda x, rule=26: tuple((rule >> (x[i - 1] << 2 | x[i] << 1 | x[(i + 1) % len(x)])) & 1 for i in range(len(x)))
    x = (1, 0, 0, 1, 0, 0, 0, 0, 0, 0)                  # a domain state on ten cells with the sources 0 and 3; cell 7 is a free cell
    orbit = [x]
    for _ in range(20):
        orbit.append(step(orbit[-1]))
    assert orbit[20] == x and x not in orbit[1:20]      # its cycle has length 20,
    assert orbit[10] == tuple(b ^ (i == 7) for i, b in enumerate(x))   # and the flip of cell 7 is a state of that cycle: this move is no edge of G_1
    for new in (r"are the only values that satisfy them at $n=12$, but~\eqref{26:eq:lap} also gives $p\,2^a\le\ell(2^a+1)$, which they violate; so no cycle contains $\code{111}$ there.",
                r"If $n=6m$, a quiet state with $m-1$ runs of ones has only six spare cells and one with $m$ runs has none.",
                r"(the orbits are in \texttt{proofs\_45/out/}; at $n=64$ the orbit was followed until a state that is not constant recurred up to a rotation,",
                r"one flip leads from every quiet state with $m$ runs to the cycle of a rotation of the explicit state of the preceding paragraph",
                r"one flip of $\zero$ leads to a cycle of quiet states with one run of ones."):
        assert new in text, new
    for old in (r"satisfy them at $n=12$, where no cycle contains", r"runs of ones. So there is a cycle that can be reached from every cycle"):
        assert old not in text, old
    triples = [(a, l, p) for a in range(4) for l in range(1, 13) for p in range(1, 13) if p + l * (2 ** (a + 1) + 1) == 12
               and (p % 2 == 0 if a == 0 else l % 2 ** a == 0 and (l // 2 ** a - p) % 2 == 0)]
    assert triples == [(0, 2, 6)] and 6 * 2 ** 0 > 2 * (2 ** 0 + 1)   # n = 12: one triple passes (a) and (b) of the theorem on the cycles with 111, and it violates p 2^a <= l (2^a + 1)
    y = (1, 1, 0, 0)                                    # rule 154 on four cells: 1100 and its flip 1110 have ones on both parity classes
    cyc = [y]
    for _ in range(3):
        cyc.append(step(cyc[-1], 154))
    assert step(cyc[-1], 154) == y and (1, 1, 1, 0) in cyc    # and lie on one cycle of length 4: a flip inside M that stays on its cycle
