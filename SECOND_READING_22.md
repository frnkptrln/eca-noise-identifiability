# Second reading of `proofs_open_35_22/PROOF_22.md` (class 22, partial results)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session, and not the session in which the document was
> written. The report below is unchanged; its line numbers are those of commit 7d4f635. The programs and outputs of the reading session are in `second_reading_22/`, as it left them.
>
> * O1 is applied as proposed, in the summary, in the last row of the table of Section 1 and the paragraph after it (`proofs_open_35_22/PROOF_22.md`) and in the `README.md` of the folder.
>   The supplement of the reader in O1 (if R(n) holds and n >= 7, then k* <= 1; the computation of the seed for n = 3..300) is not taken over, in no document and not in the paper: no other session has read
>   it.
> * O2 is applied as proposed, in row 22.9 of the table of Section 1, in Theorem 22.9(iii) and in Proposition 6.4(iii) of the paper (`22:prop:cond`; `paper/TRACE.md`, Part O).
> * O3 is applied as a dated note in the header of the document and of the `README.md`; the entries themselves are unchanged.
> * O4 is applied as proposed (Section 3, row "22.4, 22.5 against the repository").
> * O5 is applied in the second form that the report proposes: the last row of the table of Section 3 now says what `scripts/check22_direct.py` asserts; for 22.10 this was completed after the reading of the changes (`SECOND_READINGS_CHECK.md`, C1). The script and its stored output are unchanged.
> * The folder `proofs_22_all/`, which the report names as not opened, held unfinished work of the same night. It is not part of this change.
> * Section 5 of the document lists the changes.
> * A separate session read all changes afterwards (`SECOND_READINGS_CHECK.md`) and found no wrong mathematics in a changed place. Its points are handled as the head of that report says. What was changed after that was not read again.

Date: 23 December 2026, 01:28 to 01:33 (Europe/Berlin). Model: Claude Opus 5.6 (`claude-opus-5-6`).
Commit: `7d4f6351ade1c4927179d8e984e655b946e345a5`, branch `night-base`.

"P22" is `proofs_open_35_22/PROOF_22.md`; "paper" is `paper/ring_size_paper.tex`. P22 was read in full, and a verdict
formed, before `VERIFICATION_open_35_22.md` was opened.

## Verdict

No statement tagged PROVED is wrong and no proof has a gap. The five findings concern wording, the stated range of a
computation, and the check table.

| statement | verdict | what was looked at in particular |
|---|---|---|
| 22.1 | complete | `{0}` as the only cycle (n = 3, 5); rotation; a closed class with one node |
| 22.2 | complete | both parity cases; condition (*); explicit forms (a) to (c), with `T/2 - 1` odd exactly because j >= 2 |
| 22.3 | complete | the case n = 2t + 3, where the ends of the window are neighbours; cells just outside the window |
| 22.4 | complete | n = 3, 4, 6 by hand; n = 2T - 1: the ends are neighbours of each other; n = 2T: cell T; n = 2T - 2: seam between `c_L` and `c_0`, L = 1; `2t + 1 <= n` at the time used, in each family; non-zero at every earlier time |
| 22.5 | complete | n = 4, where the half ring has 2 cells and i - 2 = i + 2; the state at odd t vanishes only if both terms do; m = 1 and m > 1 |
| 22.6 | complete | the choice of j; n - D >= 8; the six cells at D = 4 and the twelve cells at D >= 8, on both sides of the ring; each of the eight codes |
| 22.7 (a), (b), (c) | complete | only the first sentence of Theorem A is used; no use of R(n) |
| 22.8 | complete | n = 7 is the smallest n with 2*3 + 1 <= n; `eq:kv` with C = {0} |
| 22.9 (i) to (iv) | complete as a conditional statement | wording of (iii) at n = 4: O2 |
| remark after 22.9 ("Without R(n) ...") | complete | rests on `lem:closure`; unconditional |
| R(n), 22.10 | computed, n = 3..25, as stated; not proved, and not presented as proved | recomputed here for n = 3..14 from the definitions |
| rule 151 | the transfer argument is complete; confirmed here for n = 3..14 | number 151, codes complemented |

*Conditional statements.* No PROVED statement uses R(n). Wherever P22 or the paper quotes a consequence of R(n), the
condition is named. The problem in O1 is a different one: R(n) is credited with more than follows from it.

*Results cited as given.* Theorem A, `lem:kzero`, `lem:edge`, `lem:sym`, `lem:closure`, Part 3 of `PROOF_35.md` (first
paragraph) and the conjugation argument for Corollary 35 say what P22 uses. Proposition R22 of `report_ring_size.md` gives
the equivalence and no return time, as P22 states.

*The paper.* Propositions `22:prop:seed` and `22:prop:cond`, the outline of their proofs, and the item "Class 22" in
`sec:open` say no more than P22 proves and the repository computes, apart from the wording O2, which the paper shares. The
item in `sec:open` says "reduced in part", which is correct where P22 is not (O1). Its range 3 <= n <= 30 for R(n) comes
from `proofs_open_c/out/r22/dist22.txt`, not from P22. The stored `g1_22_26.txt` to `g1_22_30.txt` agree with it: one closed
class, and it contains {0}, which is equivalent to R(n).

## Findings

**O1. P22 lines 11-13 and 61; also line 65 and `proofs_open_35_22/README.md` lines 16-17. Wording that claims more than is
proved.**
P22 says that it "reduces everything else to one statement about the one-flip graph, `R(n)`"; the table says "`k*` for
n >= 26: OPEN unless R(n) is known; then 22.9"; the README says "Everything else is reduced to the statement R(n)". This is
not so. Given R(n), Theorem 22.9 determines `k*` only if the seed returns or 4 | n. For n not divisible by 4 at which the
seed does not return (n = 26, 27, 29, 33, ...), 22.9 gives `C_seed in K = Sel` but not that the cycles of K contain all
eight codes. The set of n at which the seed returns is a second open question, independent of R(n); the summary does list
it as open, but the word "everything" contradicts that. Line 65 ("for all n it depends on R(n)") omits it too.
*Proposed correction.* Summary: "reduces a part of the rest to one statement ...". Table: "**OPEN**. If R(n) is known, 22.9
gives it when the seed returns and when 4 | n; for the other n one also needs the codes on K". Line 65: "it depends on
R(n) and on the return set". README: "A part of the rest is reduced to ...".
*A supplement that narrows the gap* (my own; short proof, not needed for the correction): if R(n) holds and n >= 7, then
`k* <= 1`. Proof: {0} is selected by 22.9(i), and the path in the proof of 22.8 leads with resistance 1 from {0} to
states with all codes other than 000; so `k_000 = 0` and `k_v <= 1` by `eq:kv`. If moreover the seed does not return and
`C_seed` contains all eight codes, then `k* = 0`, because `C_seed in Sel`. Computed here for n = 3..300
(`seed_returns.txt`; at most 3,000,000 steps for each n): 26 n return, 44 are undecided, and at each of the other 228 the
cycle `C_seed` contains all eight codes. At these 228 ring sizes `k* = 0` therefore follows from R(n).

**O2. P22 lines 57 and 206; paper line 2167 (`22:prop:cond`(iii)). Minor: ambiguous, and false at n = 4 in one reading.**
"If 4 | n: `k* = 1` if n is a power of two (n >= 8), and `k* = 0` otherwise." Read literally, "otherwise" includes n = 4,
where R(4) holds and `k* = 1` (P22 line 56, `out/check22_direct.txt`, `brute.txt`). The proof treats "otherwise" as "not a
power of two", which is correct.
*Proposed correction.* "If 4 | n and n >= 8: `k* = 1` if n is a power of two, and `k* = 0` otherwise" (n = 4: `k* = 1`,
computed). The item in `sec:open` already has "4 | n, n >= 8".

**O3. P22 lines 12-13, 58-61, 246-247, 253; README line 17. Minor: status overtaken inside the same archive.**
P22 gives R(n) as OPEN for n >= 26, `k*` as OPEN for n >= 26, and says that the values at n = 23, 24, 25 "rest on this
computation alone". `proofs_open_c/COMPUTED_22_37_45_73.md` (lines 32-35) has R(n) computed for n = 3..30, with `k* = 0` at
n = 26..29 and `k* = 1` at n = 30, and agrees at n = 23..25; the paper states 3 <= n <= 30. P22 was correct on its date. In
the archived version a reader finds two different ranges and no pointer.
*Proposed correction.* A dated note at the head of P22 and of the README, as other documents of the repository have: "R(n)
has since been computed for n = 3..30, see `proofs_open_c/COMPUTED_22_37_45_73.md`; for n >= 31 it is open."

**O4. P22 line 238 (check table, row "22.4, 22.5 against the repository"). Minor: the computed range does not cover the
wording.**
The row gives the range n = 4..256 and the result "no multiple of 4 other than a power of two". In
`data/ring_size/seed_orbits.csv` the multiples of 4 n = 188, 196, 212, 220, 236, 244 are capped, that is, undetermined. The
script tests only that no return is flagged there (its output says so); P22 does not mention the six. No proof uses this
row, and 22.5 decides these n.
*Proposed correction.* Add "(n = 188, 196, 212, 220, 236, 244 are undetermined in that file)".

**O5. P22 line 244 with `scripts/check22_direct.py` lines 29-31. Minor: the table names more than the script tests.**
The row says that 22.8 and 22.9 were checked from the definitions for n = 3..12. The script asserts the k_v of 22.8 only for
n >= 8 (the value at n = 7 is printed, and is right), and of 22.9(i) only `gamma_min = m - 1`; it does not compare Sel with
the closed class. The comparison was made by the first verification (n = 3..12) and here (n = 3..14), without a deviation.
*Proposed correction.* Change `n >= 8` to `n >= 7` in the script, or write "22.9 (gamma_min, (ii), (iii))" in the row.

By seriousness: wrong statement 0; gap in a proof 0; computed range does not cover its use in a proof 0; wording that claims
more than is proved 1 (O1); minor 4 (O2 to O5).

## Comparison with `VERIFICATION_open_35_22.md`

| finding | in the first verification? |
|---|---|
| O1 | No. It confirms the conditional labelling and does not remark on "everything else" or on table line 61. The paper was corrected on this point later ("reduced in part", `paper/TRACE.md` line 761); P22 and the README were not. New for P22. |
| O2 | No; 22.9 is confirmed without a remark. New, for P22 and for the paper. |
| O3 | Could not be there: the longer computation is later. New. |
| O4 | No. New. |
| O5 | No. New. |

Its one finding on P22, W5 (R22 gives no return time), is worked into the present text of P22. Its verdicts on 22.1 to 22.10
agree with mine.

## Own programs (this folder; no code of the author or of the first verifier used)

* `seed.c`, `seed_identities.txt` (`./seed 0 520 200000`): 22.2 and 22.3 with `R_t` taken from binomial coefficients
  mod 2, n = 3..520, all t with 2t + 1 <= n; 22.4 for the 23 family members n <= 520; the ring identity of 22.5 for
  t < 6n, all multiples of 4 up to 520; the codes of `z`, `z_1`, `z_3` in 22.6 for all 122 such n. No deviation.
* `seed.c`, `seed_returns.txt` (`./seed 1 300 3000000`) and `seed_returns_92.txt` (last lines of `./seed 1 92 20000000`,
  nothing undecided): return set and codes of `C_seed`. The returns for n <= 256 are those named in P22, including
  n = 241 after 1,303,564 steps. For every decided multiple of 4 that is not a power of two, `C_seed` has all eight codes
  and a state `e_p + e_{p+D}`.
* `brute.cpp`, `brute.txt` (`./brute 14`): rules 22 and 151, n = 3..14, from the definitions (V by 0-1 search over all
  states, gamma by Edmonds, all k_v), with a separate G1 from `lem:edge`. Tested: `lem:edge`, 22.1, 22.5 to 22.9, R(n),
  uniqueness of K, Sel = K, and the transfer to rule 151. 0 violations.
* Build: `gcc -O3 -march=native -o seed seed.c`; `g++ -O3 -std=c++17 -o brute brute.cpp`.

## Not read or not checked

* R(n) and 22.10 were not recomputed for n >= 15; for these n I read the stored outputs only.
* The author's scripts for rule 22 were read, not run again. `eca.py` and `direct.py` were not read.
* `PROOF_35.md` was read only in Section 4 (Part 3 and the proof of Corollary 35); of the report `report_ring_size.md`
  only Section 5.3 and the parts on rule 22.
* n = 242 and 243 were run for 3,000,000 steps only; that they stayed open after 6*10^9 steps is the report's statement.
* The unstored exploration of flips at n = 9, 12, 16 (P22, Section 4, item 1) cannot be checked; nothing rests on it.
* The code of the first verification was not read. The folder `proofs_22_all/` was not opened.
