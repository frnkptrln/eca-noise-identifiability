# Check of the changes in `proofs_22_all/PROOF_22_all.md` after its two readings

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the session that wrote the proof. The report below is unchanged; its line numbers are those of the document as it stood when it was read (594 lines, sha256 c60962ef4d30e164...).
>
> * D1: followed as proposed. The status of Theorem 8 (row of Section 0 and status line) now has "the parts of (b) and, for n >= 44, of (c) for multiples of 11 also given Lemma II (with two programs)"; "two programs" in place of "a program" because of D2. The row "k*, 40 <= n <= 207" has "then Theorem 8(c), with its status (at multiples of 11 with Lemma II)". Section 13, item 1, has the proposed sentence. The sentence of the introduction ("the status of every statement that rests on them says so") is true with these corrections.
> * D2: followed. The status of Lemma II names `scripts/check_flip_u11.py` (eleven flips on 88 cells) for the consequence for n >= 44; "the consequence for n >= 44" in place of the proposed "the last sentence", because the row of Section 0 now states the consequence too and has the same status, so that row and status line stay the same. The introduction no longer counts "two steps" and names the three computations; "PROVED, with a program" is explained as "a finite search or computation"; Theorem 8 and Corollary 8.1 say "two programs" of Lemma II; Section 13, item 1, names the second program.
> * D3: followed, in both ways proposed. The paragraph on the status words says once that Lemma 0 and the lemmas of the paper listed in Section 1 are used without being named in every status. Named in addition (rows and status lines): Theorem 1, the statement of 22.5 of P22 for the return on 4q cells; Proposition 7(c), Theorem 1(c); Theorem 8, Theorem 1 (for n = 14) and Lemma 0. No status word changes.
> * D4: followed; no test was added. (a) The paragraph "What no test reads" of Section 12 begins: "No test opens this document; the tests compare programs, stored outputs and constants of the test file, so a wrong copy of a number in the text is not noticed by any of them." (b) The list has in addition the times of the returns at n = 1 (mod 4), the transients and periods of `seed22_3_320.txt`, the numbers of `out/basin_depth.txt` other than the four things read of the five lines of U11, and the cycle lengths of the table of Section 4. (c) "the largest distance (only that it is at most 2)". (d) Item 2 names the test of two functions of `check_restriction.py`. Item 3 also says exactly what is read of `seed22_3_320.txt`, which the list of the report implies.
> * D5: followed as proposed. Section 13, item 5: "no flip of a state of type U8a was found whose orbit ends in the zero state or on a rich cycle", with a pointer to Section 11, item 4, where the flip that closes after 13 steps on a cycle of type U8a is named.
> * D6: followed as proposed: "lists the values that the least distance of two ones takes on the states of the cycle", in the proof of Proposition 7(b), in the row V8 of Section 14 and in the docstring of `scripts/check_units.py`. Only the docstring of the script was changed; it was run again, and `out/check_units.txt` is the same file byte for byte.
> * D7: followed in the text, on the word of the coordinator of the night: the document now cites "`SECOND_READING_22.md` (the second reading of P22, on the branch `rules-73-37-45-30`)". I have not seen the file under that name; the report that I read is the one in the folder of the night.
> * D8: followed as proposed: "The following statements depend on Theorem 5:".
> * The head, Section 13, item 5, and the last sentences of Sections 14 and 15 now say that a separate session read the changes of Sections 14 and 15 without verifying the unchanged proofs again, that it and the second reading were both sessions of Claude Opus 5.6, and that what was changed after that reading was read by no separate session.
> * `python3 -m pytest proofs_22_all/test_22_all.py -q -p no:cacheprovider` after the changes: 16 passed. Section 16 of the document lists the changes. They were made by the session that wrote the proof, after this check, and were read by no separate session. So what this report quotes holds for the document as it stood (594 lines); of the other files of `proofs_22_all/` only `scripts/check_units.py` differs now, in its docstring.
> * Added by Claude in the conversation that started the sessions of that night. Paths that begin with `/home/claude/` are those of the machine of that night: `/home/claude/eca-noise-identifiability` is this repository, and
>   `/home/claude/nacht/check/new_22_all/` is this folder. The private copy of the proof folder in which the check ran the tests (`copy/`) and its scratch files are not kept. The check was started as a session of Claude Opus 5.6.

Started 23 December 2026, 04:52 CET; written 04:57 CET (`TZ=Europe/Berlin date`).
Reader: Claude, model Opus 5.6 (`claude-opus-5-6`), a separate session. I wrote none of the files that I read. The second reading was also made by a session of Opus 5.6, so this check is not independent of it as to the model.
Line numbers are those of the document as it stands (594 lines). "Snapshot" is `/home/claude/nacht/snap/proofs_22_all/`.

## Verdict

All thirteen findings are handled, and the two touched proofs are right. No numbered statement and no row of the table is wrong. The new status line of Theorem 8 is too narrow: it ties Lemma II, which rests on a program, to part (b) only, but part (c) uses it too (D1). This came in with the changes.
The new account of the tests in Section 12 does not say that no test reads the document, and its list of unread numbers is incomplete (D4).

Findings: wrong statement 0; gap in a proof 0; status that claims more than is shown 2 (D1, D2); wording 3 (D3, D4, D5); minor 3 (D6, D7, D8).

## 1. The thirteen findings

| finding | handled as stated | changed place right | new wording and remark |
|---|---|---|---|
| V1 | yes | yes | line 42: "For n >= 9: k* = 0 for every n = 3 (mod 4) ...". n = 4 is excluded; the last clause has lost its own "n >= 9", which now stands in front |
| V2 | yes, in all places named | in part | the status lines 113, 140, 202, 241, 251, 281, 308, 331, 356, 385, 402 agree with their rows. Line 356 is too narrow for Theorem 8(c) (D1); line 331 names one of two programs (D2); some lists are incomplete (D3) |
| V3 | yes | yes | line 52: "(all n that neither 8 nor 10 divides, other than 11 and 22, where it is computed)". 33 is 1 (mod 4) and does not belong there |
| V4 | yes | yes | line 132: "(the rows of n = 58, 59, 60 and of n = 66, 67, 68; ...)". I looked the six rows up: no return, transient 2, period 60 in each |
| V5 | yes | yes | lines 344 and 497: "at least 30 steps on 24 cells". It agrees with `out/basin_depth.txt`; the 77 of line 344 is in `verify_22_all/out/cycles_24.txt` (`tree_height=77`) |
| V6 | yes | yes | lines 67, 68: "all tagged PROVED there, Theorem 22.9 conditional on R(n)" and "Theorem 22.9(i), (ii)". The proof of Theorem 9(i) does use 22.9(ii) |
| V7 | yes | yes | line 263: "a supplement of its author, in its words "my own; short proof, not needed for the correction"". The quotation is exact. The file named there is not in the working tree yet (D7) |
| V8 | yes | yes | see question 5. Line 296 says "for every state"; the column holds the set of values (D6) |
| O1 | yes | yes | as V1 |
| O2 | yes | in part | as V2 |
| O3 | yes | yes | lines 255 to 260; every line checked, see question 2 |
| O4 | yes | yes | lines 132, 133: "Theorem 1 gives a part of this: ... its period divides the period there and its transient is not longer. That they are equal is not shown by this." This follows, because x_t is one fixed function of y_t |
| O5 | yes | yes | as V5 |

`diff -r` shows the four files named and no other.

## 2. The two touched proofs

**Theorem 6 (lines 253 to 261): right and complete.** I checked each line by hand and with `flips.py` (`flips.txt`). Each arrow is one flip. Each flipped word contains the codes named. Each unflipped word occurs in the state that the line names.
For each type the codes reached are exactly the codes that it lacks. The program made every such flip on the first rings of at least 7 cells for each word (up to five word lengths) and found no deviation. The sentence before the list is right: a code that is new after the flip is read at j - 1, j or j + 1, and these cells read only j - 2, ..., j + 2.
U8a, U8b and U10 have more than one word; the line names the word that carries the pattern, and one state is enough. The step rests on no program.

**Theorem 9 (line 404): each step is covered.** The first sentence and "K is the set of cycles that can be reached from {0}" are 22.9(i) of P22. (i) is 22.9(ii) with 22.8, which needs n >= 7.
(ii): the seed does not return, so C_seed is not {0}; `lem:edge` with x = 0 gives the edge; so C_seed is in K = Sel. Lemma 4 makes it rich, and `lem:kzero` gives k_v = 0. The last sentence is Theorem 1(c). Compared with the snapshot, only the two citations and the words that apply them are new.

## 3. The status lines and the rows

**Nothing that depends on R(n) is PROVED without the condition.** Theorem 9 has it (lines 43, 402). Rows 45 and 47 and line 486 are right on this point.

**"(with a program)" is missing at one place where it is needed, Theorem 8(c)** (D1). Lemma II is named with one program where its second part uses two (D2).
At Lemma 4, Theorem 6, Proposition 7(b), (c), Corollary 8.1 and Theorem 9 the words stand and are right. In particular Proposition 7(c) needs Theorem 5 only where 4 divides n, and Lemma 4 only where n = 1 (mod 4).

**Completeness of "given".** Lemma 3, Lemma 4, Theorem 6, Corollary 8.1 and Theorem 9 name what their proofs use. Theorem 1, Theorem 5, Proposition 7, Lemma I, Lemma II and Theorem 8 leave something out; none of it is conditional or rests on a program except as in D1, D2 (D3).

## 4. The other places, and Section 12

The head, the introduction, the paragraph after the table, 9.3, Section 10, Section 11 and Section 13 agree with the changes, except lines 19, 46 and 541 (D1) and line 547 (D5). The counts in Sections 14 and 15 agree with the two reports.

**The tests.** The unchanged copy: 16 passed. I then changed one place at a time (`mutate.sh`, `mutate.txt`) and restored it each time.

Five numbers of the document:

| line | change | Section 12 says | result |
|---|---|---|---|
| 227 | 12285 to 12286 | compared (constant in the test file) | 16 passed |
| 441 | return size 121 to 123 | compared | 16 passed |
| 431 | largest distance at n = 33, 2 to 3 | read | 16 passed |
| 336 | 47357267 to 47357268 | not read | 16 passed |
| 455 | 54 of 78 to 55 of 78 | not read | 16 passed |

This must be so: `test_22_all.py` never opens `PROOF_22_all.md`. The five changes therefore cannot tell read numbers from unread ones, so I changed stored outputs as well:

| stored output | change | Section 12 says | result |
|---|---|---|---|
| `seed22_3_320.txt` | time at n = 62, 32 to 33 | read | 1 failed |
| `sft_brute.txt` | exclusive-or | read | 1 failed |
| `g1neck22_33.txt` | largest distance 2 to 3 | read | 1 failed |
| `g1neck22_33.txt` | largest distance 2 to 1 | read | **16 passed** (the test asks only for "at most 2") |
| `seed22_3_320.txt` | time at n = 61, 78 to 79 | "all 318 lines" read; not in the unread list | **16 passed** |
| `basin_depth.txt` | U11 on 22 cells: depth 9 to 8, states 660 to 661 | "the five lines of U11" read | **16 passed** (the test asks for "at most 10", and 10 at n = 33) |
| `basin_depth.txt` | U10 on 20 cells, 45 to 46 | not in the unread list | **16 passed** |
| `g1neck22_33.txt` | cycles in K, 474 to 475 | not read | 16 passed |
| `depth22.txt` | 2403 to 2404 | not read | 16 passed |
| `check_units.txt` | a True to False | not read | 16 passed |

What Section 12 lists as unread is unread in the three cases that I tried on the outputs. The list is not complete (D4).

## 5. `check_units.py`

The new column (ii) tests both things that line 296 says: the least distance of two ones is at most 3, and no state has all its ones in one class mod 4 on a ring where 4 divides the number of cells (12, 12, 28, 28, 16, 16, 20, 44, 44 cells). Every row is True in the stored output, with "all checks passed: True". The script, run again in my copy, gives the stored file byte for byte.
My own count of the thirteen words gives least distances 2, 1, 1, 1, 1, 3, 1, 2, 1, 3, 1, 1, 1, in the order of the table of Section 4. The changed test does the same as the script.

## 6. R1, R2 and the argument of O4

None of them was taken into a statement. Theorem 8(b) and Corollary 8.1 keep the exceptions 11, 22, 33 (lines 350, 378). Line 449 keeps "not proved here". Line 133 says that the equality "is not a statement of this document".
Section 15 (lines 585 to 590) calls them leads, says that no separate session would read a proof added now, and uses "would". What it repeats from the reader's files agrees with `compare.txt`: at n = 11 three flips (j = 0, 6, 8) are on a cycle of the type after 10 steps, at n = 22 and 33 none. My `flips.txt` confirms the last two.

## Findings

**D1 (status that claims more than is shown; brought in by the changes).** Line 356: "the part of (b) for multiples of 11 also given Lemma II (with a program)". Part (c) uses Lemma II as well. Its hypothesis names U11 only for n < 44, and its proof (line 373) begins "By Claims 1 and 2"; Claim 2 is Lemma II.
This matters at n = 176 and n = 220: both are divisible by 11 and by 8 or 10, their k* = 0 comes from (c), and no flip of type U11 is stored for them. At n = 88 and 110 a stored U11 flip would replace Lemma II.
The snapshot said "the part for multiples of 11 with Lemma II", and V2 proposed "the part for multiples of 11 also Lemma II"; both cover (c). Line 41 states only (a) and (b) and is right as it stands. Line 461 has the general wording and is right.
Line 541, "Only the part of Theorem 8(b) for multiples of 11 depends on it", is wrong for the same reason; it stood in the snapshot. Line 19, "the status of every statement that rests on them says so", is not true until line 356 is corrected. Line 46 names Theorem 8(c) without its status.
*Correction.* Line 356: "the parts of (b) and, for n >= 44, of (c) for multiples of 11 also given Lemma II (with a program)". Line 541: "Only Theorem 8(b) and, for n >= 44, Theorem 8(c) depend on it, and only for multiples of 11; without Lemma II, (b) reads "if none of 8, 10, 11 divides n", and (c) needs a flip for U11 at every n that 11 divides". Line 46: "then Theorem 8(c), with its status (at multiples of 11 with Lemma II)".

**D2 (status that claims more than is shown).** Line 331: "PROVED, with a program (`scripts/depth22.c`)". The lemma as stated in lines 328 and 329 has a second part, on s + e_j for n >= 44. Its proof (line 339) takes from `out/check_flip_u11.txt` that each of eleven flips still differs from F^10(s) after 10 steps, inside j - 10, ..., j + 10. That is a second finite computation, by `scripts/check_flip_u11.py`, and Claim 2 of Theorem 8 uses it.
The result is right: I computed the eleven flips again (5 to 10 cells, all inside). The row in line 40 states the first part only and is right.
*Correction.* Line 331: "PROVED, with a program (`scripts/depth22.c`; the last sentence also with `scripts/check_flip_u11.py`, eleven flips on 88 cells)". Line 19 can stay if "(in Theorem 5 and in Lemma II)" is read as places; "Two steps" would become "Three steps".

**D3 (wording: lists after "given" that are not complete).** Line 559 says that "given" names what each proof uses. Not named:
* Proposition 7 (lines 38, 281): (c) uses `lem:edge` [2.3] and `lem:sym` [2.4] (lines 298, 299), and Theorem 1(c) for "{0} iff n = 2^k - 2". Theorems 8 and 9 do name such lemmas.
* Theorem 8 (lines 41, 356): Lemma 0 in Claim 2 (line 368); Theorem 1 or 22.4 of P22 for "n = 14, which is in the family" (line 364).
* Theorem 1 (lines 33, 113): 22.5 is named "(for (R1) to (R3))", but part (c) also uses its statement that the seed returns on 4q cells iff 4q is a power of two (line 128).
* Theorem 5(a), Lemma I and Lemma II use Lemma 0 for the mirror images (lines 206, 322, 337), while Lemma 4 names it.

All of these are proved without a condition and without a program, so no status word changes.
*Correction.* Add the names, or say once in Section 0 that Lemma 0 and the lemmas of the paper listed in Section 1 are used without being named each time.

**D4 (wording: the account of the tests).** Lines 520 to 534.
(a) No test reads `PROOF_22_all.md`, and Section 12 does not say so. The heading "What no test reads", followed by numbers of the document, suggests that the other numbers of the document are read.
(b) The unread list leaves out: the return times 5, 78, 4437, 142, 1303564, 270 at n = 1 (mod 4) (line 447), and transients and periods in general; the depths in `basin_depth.txt` other than 10 at n = 33 (9, 9, 9, 9 for U11; 2 for U8b; 30 and 45 for U8a and U10); the cycle lengths in the table of Section 4.
(c) "the largest distance" is read only as "at most 2".
(d) The test of two functions of `check_restriction.py` is not mentioned in item 2.
*Correction.* Begin the paragraph with "No test opens this document; the tests compare programs, stored outputs and constants of the test file, so a wrong copy of a number in the text is not noticed by any of them." Add (b) and (d), and write "the largest distance (only that it is at most 2)".

**D5 (wording: two places that disagree).** Line 547: "For n = 208 no flip of a state of type U8a was found whose orbit closes". Line 498, which is new, reports one that closes after 13 steps, on a cycle of type U8a (`verify_22_all/out/flips_208.txt`, word 00111111, cell 4).
*Correction.* Line 547: "no flip of a state of type U8a was found whose orbit ends in the zero state or on a rich cycle".

**D6 (minor).** Line 296, "lists the least distance of two ones for every state", also line 565 and the docstring of `check_units.py` ("per state"). The column lists the different values that occur on the cycle: for U8a it has "1/3" for three words.
*Correction.* "lists the values that the least distance of two ones takes on the states of the cycle".

**D7 (minor).** Line 263 cites `SECOND_READING_22.md`. The file is not in the working tree or in `night-base` at the time of this check; the report is at `/home/claude/nacht/opus/22/REPORT.md`. The path is right only if that file is added with or before this folder.
*Correction.* None in the text; make sure that the file is in the same or an earlier commit.

**D8 (minor; older than the changes).** Line 539: "Everything after Theorem 5 depends on it:". Lemma I, Lemma II and Theorem 9(i) come after Theorem 5 and do not depend on it; line 542 says so for Lemma I.
*Correction.* "The following statements depend on Theorem 5:".

## What I did not check

* The unchanged proofs, beyond what the status lines needed: I read them to list what they cite and did not verify them again.
* The searches of Theorem 5 and Lemma II, the runs of Section 9, the samples, `run_all.sh`, `summary22.py`.
* The arguments of R1, R2 and O4 as proofs.
* The two reports as such, beyond their findings, the blocks under their titles and the places that the document cites.
* P22 beyond 22.3 to 22.9; the numbers in brackets of the paper's lemmas against a compiled paper.
* Statements on what other sessions said to the author (line 263, the words of the coordinator).

Files here: `flips.py`, `flips.txt`, `mutate.sh`, `mutate.txt`, `check_units_rerun.txt`, `copy/` (private copy, restored after each change). No other file was changed.
