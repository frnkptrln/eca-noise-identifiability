# Second reading of `proofs_open_94_122/PROOF_94_zero_8.md` (rule 94, the zero cycle)

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading; it is not the reading session, and not the session in which the document was
> written. The report below is unchanged; its line numbers are those of commit 7d4f635. The programs and outputs of the reading session are in `second_reading_94_zero_8/`, as it left them.
>
> * O1 is applied as one dated note in the header of the document (`proofs_open_94_122/PROOF_94_zero_8.md`, before "Status tags") and one in the `README.md` of the folder; the entries COMPUTED ONLY and OPEN
>   are unchanged.
> * O2 is applied in the same note, not in the lines themselves: it names the version of the paper to which the pointer refers (that of commit b458abc, which added the document) and the present statements.
> * O3: the status of "no edge into {0} at n = 6" stays COMPUTED ONLY. The argument of the report that would make it PROVED has been read by no other session and is not taken over. For the reason that
>   does not hold, a dated note stands under the title of `VERIFICATION_open_94_122.md`; the text of that report is unchanged.
> * O4 is applied as proposed (`proofs_open_94_122/scripts/07_doubled_cycles_in_K.py`, docstring). The copy of the script in `verify_open_94_122/rerun_author/` is unchanged.
> * O5 is applied as proposed (Section 6, row "Theorem D").
> * Section 9 of the document lists the changes.
> * A separate session read all changes afterwards (`SECOND_READINGS_CHECK.md`) and found no wrong mathematics in a changed place. Its points are handled as the head of that report says. What was changed after that was not read again.

23 December 2026. Reader: Claude Opus 5.6 (`claude-opus-5-6`). Commit `7d4f6351ade1c4927179d8e984e655b946e345a5`, branch `night-base`.
Order kept: paper Section 2 and Section `sec:94`, the proof document, own programs, comparison with the paper, and only
then `VERIFICATION_open_94_122.md`. "Z94" is the proof document, line numbers refer to it unless a file is named.

## Verdicts

| statement | verdict |
|---|---|
| Lemma 1 (odd runs), n >= 3 | complete |
| Lemma 2 (flips of even-run states), even n >= 4 | complete |
| Lemma 3 (flips that remove every 101), n >= 5 | complete |
| Lemma 4 (entry pairs), n >= 8 | complete, given `94:lem:windows`(c), `94:lem:live`, `94:prop:periodic` |
| Lemma 5 (doubled words), even n >= 4 | complete |
| Lemma 6 (the words Z, Z'), n = 6k + 2, k >= 1 | complete |
| Theorem Z(a) and the precise form (4n pairs), n >= 8 | complete, given the same results of the paper and `94:lem:empty`, `94:lem:freeze`, `lem:edge` |
| Theorem Z(b), n >= 8, 3 not dividing n | complete, given in addition `94:thm:main`(ii) |
| Theorem Z(c), 3 dividing n | complete |
| Theorem D(a), (b), n >= 8, 3 not dividing n | complete, given `94:thm:main`(ii), `94:lem:growth`, `94:lem:empty` |
| Remark (reading in terms of the noise), line 319 | correct as a consequence of Theorem A and `prop:order` |
| Paper, `94:thm:zero` (a), (b), (c) | says what Z94 proves, not more |
| Paper, `94:thm:emptyK` (a), (b) | says what Z94 proves, not more |
| Paper, `94:thm:emptyK` (c), (d) | not proved in Z94, and the paper says so (it names `proofs_open_c/PROOF_94.md`); see "Comparison with the paper" |

No wrong statement, no gap in a proof, and no computed fact used inside a proof. The five findings below are all minor:
they concern statements that later work overtook, a pointer, a script comment, and one sentence of the first verification.

## Findings

**O1. Two status entries are out of date (minor).** Lines 28 and 337 (and `README.md` of the folder, lines 48-49): "number of
rotations of C_Z equals n/2: COMPUTED ONLY". Lines 30 and 339: "n = 3, 4: OPEN / not attempted". Both have since been
proved: Theorem R and Propositions S3, S4 of `proofs_open_c/PROOF_94.md`, in the paper `94:thm:emptyK`(c), (d),
`94:prop:three`, `94:prop:four`. In an archive that contains all of these, the same statement would carry two different
statuses. The entries claim too little, not too much.
*Correction:* add to the header one dated sentence: "Since 15 December 2026 the number of rotations of C_Z (n/2 when
n = 2 (mod 6) is not a power of two) and the rings n = 3, 4 are proved in `proofs_open_c/PROOF_94.md`; the entries
COMPUTED ONLY and OPEN below describe the state of 8 December 2026." The same sentence belongs in the README.

**O2. The pointer to the open case leads nowhere in the archived paper (minor).** Lines 3-4 and 32: "`sec:open`, paragraph
'Rule 94' (lines 1682-1690)". In `paper/ring_size_paper.tex` at this commit `sec:open` (line 2004) has no paragraph on
rule 94, and the lines 1682-1690 belong to rule 26. *Correction:* "in the version of the paper of 8 December 2026", or name
the commit, and add that the results are now `94:thm:zero` and `94:thm:emptyK`.

**O3. n = 6 is provable by the document's own argument, and the first verification gives a wrong reason for it (minor).**
Lines 29 and 338 give "no edge into {0} at n = 6" as COMPUTED ONLY; that is honest and true. `VERIFICATION_open_94_122.md`,
lines 191-192, says that it "also follows from `94:thm:main`(i)". It does not: that theorem says that {0} lies in no closed
class, and a cycle outside every closed class can still have incoming edges. A proof in the terms of Z94: let n = 6,
y != 0 periodic, and let the orbit of y + e_j end in 0. If Fz(y) is empty, Lemma 2 (even n >= 4) gives a 101. Otherwise
Lemma 3 (n >= 5) leaves two centres j-1, j+1, which gives the run 000 after the flip, or one centre, which gives one window
of width 3; `94:lem:live` has no live word of width 3. So there is no such pair. Theorem Z(c) and Lemma 4(i) therefore hold
at n = 6 as well. (At n = 5 and 7 the argument stops, as it must: widths 2 and 4 are live.)
*Correction:* optional in Z94 (change the status of n = 6 to PROVED with these lines); in the verification report replace the
reason. Checked in `n6.py`: at n = 6 there is no periodic state with exactly one 101 and no pair whose flip avoids 101.

**O4. A comment in `scripts/07_doubled_cycles_in_K.py` is false (minor).** Lines 5-6: "n = 50 and 74 have cycles of length >
200000 and are skipped by the step cap". The cycle of Z has length 2046 at n = 50 and 174762 at n = 74 (`n50.py`,
`n50.txt`). Both are below the cap; these ring sizes are absent only because the default list does not name them. No number in
Z94 is affected, and at both sizes C_Z has exactly n/2 rotations, as Theorem R says. *Correction:* "n = 50 and n = 74 are not in
the default list (period 2046 and 174762)".

**O5. The dependency table omits cited results (minor, bookkeeping).** Line 336, row "Theorem D": the proof (lines 307-317)
also uses `lem:edge` (what an edge is) and `94:lem:freeze` (no state of the orbit contains 101), which the row does not
list. The row for Theorem Z(a) lists both, and the paper lists both for the two theorems together.

### Which findings the earlier verification had

| finding | in `VERIFICATION_open_94_122.md`? |
|---|---|
| O1 | new; the entries were correct on 8 December, and the report confirms them for that date (lines 190-194) |
| O2 | new; the paper changed afterwards |
| O3 | new; the wrong reason is a sentence of that report |
| O4 | new; the report itself gives the period 2046 at n = 50 (line 88) but does not connect it with the comment |
| O5 | new |

Its points on Z94, V1 to V5, are applied in the present text. I checked V1 (the summary, lines 34-42) and V2 (the
distinctness of the 4n pairs, lines 255-260) as parts of the document; both are now right.

## What was checked in the reading

* **Lemma 1.** The run of length n - 1 (both neighbours are one cell) and L = 1, 3; the step count.
* **Lemma 2.** The ring with only two runs; p = 0 and q = 0; the new run of zeros really ends at j.
* **Lemma 4.** The reduction is exhaustive: the case Occ(y) = {} is excluded by the definition of an entry pair, a fully frozen y has
  more than one centre for n >= 8, and two centres are treated separately. Width 4 needs n = 7. All twelve words, and all
  named cell positions, for k = 1 (n = 8, n = 11) and in general.
* **Lemma 5.** The shift tau^(-1) for Delta_1; both directions of (b); the constant word 1^h; powers of two (q = 1).
* **Lemma 6.** k = 1; the cyclic junctions of v1 and v2; h divides 2^e forces h = 2^e; the residue of 2^m modulo 6.
* **Theorems Z and D.** The use of strong connectivity (K contains a block word, which is not in E); C != C0 for each edge
  used; rotations of Z' lead to rotations of C_Z; 2^m with m even falls under D(a).
* **Cited results.** `lem:edge`, `94:lem:freeze`, `94:lem:growth`, `94:lem:windows`(c), `94:lem:live`, `94:lem:empty`,
  `94:prop:periodic`, `94:thm:main`, and Proposition 3(i) of `PROOF_94_converse.md` (n = 5, 7) say what is used, in the
  range that is used.
* **Tables.** Section 8 is a verbatim copy of `out/tables_94.md`, and Section 2 a verbatim copy of `CONJECTURE_94_dated.md` (compared by
  program). The numbers of periodic states with empty frozen set (n = 10, 12, 14, 18, 24) and of periodic doubled words
  (n = 14, 20, 56) agree with the formula of `94:lem:empty`; the 46 ring sizes of Table 4 were counted by hand.

## Own computations (`check94.py`, output `check94.txt`; no code of the repository used)

* All 2^n states: Lemma 1 for n = 3..14, Lemma 2 and Lemma 5 for even n = 4..14, Lemma 3 for n = 5..14.
* n = 8..14: the set of entry pairs equals the list of Lemma 4 (32 at n = 8, 56 at n = 14, none at the others); the pairs into
  {0} equal the precise form of Theorem Z; the periodic states with a single 101 at the cell 0 are y_alpha and y_beta for
  n = 2 (mod 3), none otherwise. From the whole one-flip graph, for 3 not dividing n: K is strongly connected and contains
  every cycle with a 101, and its cycles without 101 are those of Theorem D (1, 0, 0, 0, 7 at n = 8, 10, 11, 13, 14).
* The twelve rows of Lemma 4 with the named cell positions of the witnesses, k = 1..40; the author's script does not test
  these positions (it says so).
* Z reaches 0 after n/2 steps at n = 8, 32, 128, 512, 2048, 8192. The stabiliser of C_Z has two elements at n = 14, 20, 26, 38,
  44, 50, 56, 62, 68 and, in `n50.txt`, 74.

Failures: 0.

## Comparison with the paper

`94:thm:zero` has the range n >= 8 and the three parts of Theorem Z; the sharper form with the 4n pairs is not stated, and the
paper says so. `94:thm:emptyK`(a), (b) are Theorem D(a), (b), with the same word Z. The printed outline agrees with the proof;
"a rotation of Z or of FZ" is right, since FZ = sigma Z'. The sentences on n = 5 and n = 7 are right. The numbers 0 of 5
(n = 10) and 7 of 9 (n = 14) agree with my computation; 10 of 45 and 0 of 33 (n = 20, 22) were compared with Table 2 only.
Subsection `sec:open` contains no sentence on rule 94 any more; for n >= 5 nothing about this question is open, so that is
correct. The sentence of the introduction (lines 143-145 of the paper) is covered by the theorems. I also read the proof of
Theorem R in `proofs_open_c/PROOF_94.md`, on which parts (c) and (d) rest, once, and saw no error; that was not the object of
this reading and does not count as a verification.

## Not read or not checked

* The proofs of the paper's lemmas in `app:94` were read once for what they state, not refereed. `94:lem:live` carries the most
  weight; I tested only its consequence for one window (widths 5 to 11).
* My runs over all states stop at n = 14. The entries of Tables 1 to 5 beyond that were not recomputed, and the author's
  scripts were read (01 to 05, 07 and `r94.py`) but not run.
* No independent backward search at n = 64. The statement there rests on the proof: 64 = 4 (mod 6), so Lemma 4(i) applies.
* `scripts/08_make_tables.py`, everything on rule 122, and the parts of the verification report on rule 122 were not reviewed.
