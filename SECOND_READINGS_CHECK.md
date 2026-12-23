# Check of the changes after the second readings (worktree `/home/claude/wt/r73`, uncommitted state on 7d4f635)

> **Handling of the points.** Added on 23 December 2026 by Claude, in the conversation that started the second readings. The report below is unchanged. Its line numbers are those of the files as they stood when
> it was read, before the changes listed here and before the commit. The paths that begin with `/home/claude/` are those of the machine on which the work of that night ran: `/home/claude/wt/r73` is this repository on the
> branch `rules-73-37-45-30`, `/home/claude/nacht/opus/*/REPORT.md` are the ten reports `SECOND_READING_*.md` without their heads, and the scratch files under `/home/claude/nacht/check/` are not kept. Where it says "your task",
> it speaks to that conversation.
>
> * C1, C2, C3, C5, C7, C9, C10, C12 are applied as proposed: C3 in the seven documents and in the paper; C7 with one more sentence each in the heads of `SECOND_READING_22.md` and `SECOND_READING_122.md`, on the folders
>   of unfinished work that those two reports name; C10 also in the head of `SECOND_READING_35.md`.
> * C4 is confirmed and applied: the changes for the second set of readings were made by a copy of the conversation (`paper/TRACE.md`, Part O, and the statement on the use of AI in the paper).
> * C6: `date-released` in `CITATION.cff` is 2026-12-23 now. The release is not made yet; the date has to be looked at again when it is.
> * C8: the run is finished and entered at the four places (03:20 to 05:21 CET; all 2621 stretches in one start of `proofs_45/scripts/verify64r.c`, no stretch differs, the link is verified again). The placeholder that the report names is gone;
>   Section 4 of the report says what each place needed.
> * C11: `paper/build.sh` now runs LaTeX once more as long as LaTeX asks for another run (at most three more passes; the build fails if it still asks). The build after these changes (commit 57aeb00) had 50 pages, no overfull line, no undefined reference and no
>   request for another run. The PDF in `paper/` is from the last build of that day, after the second readings of two parts of the paper itself (51 pages; `paper/TRACE.md`, Part O).
> * Section 5 says that no test reads the changed sentences of the paper. One new test in `paper/test_paper.py` now reads the four changed sentences of the text, not the two new paragraphs of the statement on the use of AI.
> * What was changed after this reading (the points above, the texts on the run at n = 64, the two new tests, the change of `paper/build.sh`, the words "statement by statement" for three of the second readings, this head) was read by no separate session. The program of the run at n = 64 was read by a further
>   session (`second_reading_45/verify64r_check/REPORT.md`).

23 December 2026, 02:22 to about 02:32 (Europe/Berlin). Reader: Claude Opus 5.6 (`claude-opus-5-6`), a separate session that made none of the changes. Nothing in the worktree was changed. Line numbers are those of the worktree as it stood.

## Verdict

No wrong mathematics in any changed place. All 30 findings are handled; 28 as their blocks say. Finding 22-O5 is handled incompletely although its block says otherwise (C1), and 45-O2 waits for `@@RUN3@@`. The rest of the findings below concern the record and unfinished places.

| seriousness | findings |
|---|---|
| wrong mathematics | none |
| false or unsupported sentence of the record | C2, C3, C4 |
| handling block that does not match the files | C1 |
| change beyond the finding | none |
| unfinished | C5, C6, C7, C8 |
| minor | C9, C10, C11, C12 |

## Findings

**C1. The corrected row still names more than the script asserts.** `proofs_open_35_22/PROOF_22.md:250`, with `:288` and `SECOND_READING_22.md:12`. Handling block that does not match the files.
The row still lists 22.10 without a restriction. 22.10 says that zero is selected alone iff the seed returns iff n is in a given set, and that `k* >= 1` exactly at these n. `scripts/check22_direct.py` asserts the first equivalence. It does not assert the list of n, and it asserts `k* = 0` only for 4 | n, n not a power of two (in this range n = 12); at n = 9, 10, 11 the value 0 is only printed. It is right in the stored output. So "the row now says what the script asserts" is not true. The report (O5) did not name 22.10 either.
*Correction in the row:* "22.10 (asserted: zero is selected alone iff the seed returns; `k* >= 1` there; `k* = 0` at n = 12. The list of the n, and `k* = 0` at n = 9, 10, 11, are printed, not asserted)".

**C2. "None of the five found a false statement."** `paper/ring_size_paper.tex:2655`; the same claim in `paper/TRACE.md:1028` and, as "none of the five found a wrong statement", in `README.md:243`. False or unsupported sentence of the record.
O1 of `SECOND_READING_37.md` is headed "wording that is false as written, without consequence for the theorem" and concerns a sentence of this paper (class 37 in Section 6.2). That report counts "wrong statement 0", so the claim holds for theorems, lemmas and proofs, not for every sentence.
*Correction (paper):* "None of the five found a false statement in a theorem, proposition or lemma, or a gap in a proof." And for the findings: "... inexact wording in the documents on rules 73, 37 and 45 and in three sentences of this paper, one of them false as it was written, ...". The same addition in TRACE and README. The last sections of the five documents say "no wrong statement" about their own document; that is supported.

**C3. "With programs of its own, before it opened the report" claims more than six reports say.** `paper/ring_size_paper.tex:2653-2654`; `proofs_26_all/PROOF_26_all.md:451`, `proofs_73/PROOF_73.md:357`, `proofs_37/PROOF_37.md:340`, `proofs_30/PROOF_30.md:251`, `proofs_open_35_22/PROOF_22.md:277`, `proofs_open_94_122/PROOF_122.md:370`, `proofs_open_c/PROOF_122.md:181`. False or unsupported sentence of the record.
The reading came before the report in every case. For the programs the reports say:
* 26: all "except `readdata26.py` and the mutations"; some runs ended later.
* 37: written and first run before; the controls and the largest runs came later.
* 73, 30, 22, 122: only that the document was read (or a verdict formed) before; nothing on whether the programs were written before.
* 45 and 94_zero_8: the order is stated, and the sentence is right. `PROOF_35.md:448-449` states the order exactly and is right.
*Correction:* "read this document a second time before it opened `VERIFICATION_...md`, and tested it with programs of its own". In the paper: "line by line, before it opened the report of the verification, and with programs of its own".

**C4. Who made the changes.** `SECOND_READING_*.md` (first bullet paragraph of each block), the sentence "The changes were made by Claude in the conversation that started the reading" in the eleven proof documents, `paper/TRACE.md` (Part O, "Claude, in the conversation in which the readings were started, made the changes"), `paper/ring_size_paper.tex:2666`. Incomplete record.
My task says that the findings were worked in "by Claude in the conversation that started the readings and by a copy of that conversation". No text mentions the copy.
*Correction:* once in TRACE, Part O, and in the paper: "in the conversation in which these readings were started and in a copy of it". I know this only from the task, so the coordinator has to confirm it.

**C5. A list of Parts that was not carried along.** `README.md:193`: "`paper/TRACE.md`, Parts H to N, lists every change". Unfinished. The paper itself now says "Parts H to O".
*Correction:* "Parts H to O".

**C6. Date in `CITATION.cff:9`.** `date-released: "2026-12-22"`. Unfinished. README and `.zenodo.json` now give version 0.7 as "25 November to 23 December 2026", and the paper is dated 23 December. TRACE, Part O, "Other files", does not mention the file.
*Correction:* "2026-12-23", or the day of the release, and the file named in Part O.

**C7. A new text refers to tonight's unfinished work.** `SECOND_READING_22.md:8`: "It was passed, as an unverified hint, to the session that works on rule 22 in the night of 23 December 2026." Unfinished, should not be archived in this form. No file that belongs to this change shows such a session.
*Correction:* delete the sentence. No other text written for this change cites `proofs_122_even/`, `proofs_22_all/` or `proofs_18_146/`. Two reports name folders in their own, unchanged text (`SECOND_READING_22.md:142`: `proofs_22_all/`; `SECOND_READING_122.md:143`: `proofs_122_even/`), each only to say that it was not opened, and `SECOND_READING_122.md:53` says "tonight". If these folders are not in the archive, one sentence in the blocks could say so.

**C8. Three sentences already state the end of finding 45-O2.** Unfinished; they carry no placeholder and are easy to miss.
* `README.md:243`: "their eight minor findings are worked in".
* `paper/TRACE.md:1052`: "S45, Section 5 (rule 45, O1 and O2)". So far Section 5 has only the change for O1.
* `paper/ring_size_paper.tex:2666`: "worked the findings of both sets in".
They become true only when the run is finished and entered in Section 5 of `PROOF_45.md` and in `out/n64/verify.txt`.

**C9. "Three of their twenty-two findings concern statements or proofs."** `paper/ring_size_paper.tex:2661-2662`. Minor. The three are named correctly. But 35-O1 also led to a change inside a proof (`PROOF_35.md`, Section 4, Part 4: the reason why the cycle of `e_0` is selected), although the proof was complete without it.
*Correction:* "Three of their twenty-two findings concern a statement or a step that was missing in a proof", or add after the three: "In the proof of Theorem 6.1 [`35:thm:main`] a more direct reason was written out for one step."

**C10. The README of the folder now disagrees with the corrected document.** `proofs_open_35_22/README.md:14` ("lemmas checked exhaustively for n <= 18"), `:32` ("Lemmas 1-7 of `PROOF_35.md` on all states"), `:35` ("sampled checks of Lemmas 1, 4, 6, 11"). Minor. `PROOF_35.md` now says that the equality clause of Lemma 4 and Lemma 6(d) are not evaluated on all states. The block of `SECOND_READING_35.md` discloses that these lines were left, so it is not false; the same README was edited for class 22.
*Correction:* line 14 "lemmas (except the equality clause of Lemma 4 and Lemma 6(d))"; line 32 "Lemmas 1-7 ..., without the equality clause of Lemma 4 and Lemma 6(d)"; line 35 "Lemmas 1 (number of runs), 4 (c does not increase), 6(d), 11".

**C11. The build ends while LaTeX still asks for a rerun.** `paper/build.sh` with the present text: "Label(s) may have changed. Rerun to get cross-references right" in the last pass. Minor. The committed text (HEAD), built in the same way, does not have this. In a copy a fourth pass removed the warning, and the text of the PDF after passes 3 and 4 is identical, so no printed number is wrong now. It has to be looked at again after the placeholders are filled.
*Correction:* a further `run_tex` in `build.sh` if the warning remains in the final build.

**C12. The summary of the 22 findings in the README leaves some out.** `README.md:244-247`: "the others concern remarks, entries that later documents had overtaken, and the description of tests". Minor. Not covered: a quotation with the wrong source (122-O4), pointers to an earlier form of the paper (94_zero-O2, 94_c-O2), the record of who had read R2 to R4 (122-O6), and the table of dependencies (94_zero-O5). The paper and TRACE name most of these.
*Correction:* "the others concern remarks, summaries, references, entries that later documents had overtaken, and the record of tests and checks".

## 1. The 30 findings one by one

"Right" means: done as the block says, and correct.

| finding | result |
|---|---|
| 26-O1 | right. f (f - 1) = 2^b (2^b + 1) with b = 2^e >= 1, so the converse follows from "n in W iff some 2^b (2^b + 1) divides n - 2 > 0". Both forms agree for all even n < 200000 (own program) |
| 73-O1 | right. Two windows of length 2 or 3 with only windows of length 1 between them exist whenever there are at least two such windows; Lemma 3(a), (b) moves past windows of length 1 in both directions; each of (c), (d), (e) lowers the number |
| 73-O2 | right, in the table and in the paper |
| 37-O1 | right. The block's remark that the sentences on the other classes name their range is true |
| 37-O2 | right |
| 45-O1 | right; the two alternating states vanish on different parity classes |
| 45-O2 | open: `@@RUN3@@`; see C8 |
| 30-O1 | right; Theorem 1(b), (c) start at n = 10 and n = 12 |
| 35-O1 | right. `lem:edge` gives the edge from `C_0` to the cycle of `e_0`, different cycles for n >= 4; `C_0` is in K and no edge leaves K. "Of the inclusion L in K" is needed in Section 7 and is there, since Part 4 also uses K in L at 3 \| n. See C9 |
| 35-O2 | right; floor(b/2) + 1 cycles with b = (n - 4)/3 |
| 35-O3 | right; both scripts read. The extra restriction for Lemma 4 is also right (`c2 > c` is the only test) and is disclosed. See C10 |
| 22-O1 | right, in all four places |
| 22-O2 | right; see below |
| 22-O3 | right. `COMPUTED_22_37_45_73.md` has R(n) for n = 3..30, k* = 0 at 26..29, zero alone and k* = 1 at 30 |
| 22-O4 | right; the six rows are marked capped in `seed_orbits.csv` |
| 22-O5 | incomplete: C1 |
| 94_zero-O1 | right. Theorem R, S3 and S4 say what the note says |
| 94_zero-O2 | right. Commit b458abc added the file, and lines 1682-1690 of the paper there are the paragraph "Rule 94" |
| 94_zero-O3 | right. The quoted words are in Section 3 of the report, and the note adds four lines (three and an empty one) |
| 94_zero-O4 | right. Recomputed: transient 1, period 2046 (n = 50) and 174762 (n = 74), below the cap of 200000 steps |
| 94_zero-O5 | right |
| 122-O1 | right; see below |
| 122-O2 | right |
| 122-O3 | right; see below |
| 122-O4 | right; the quoted words are in `report_ring_size.md`, Section 5.8 |
| 122-O5 | right. Theorem 122.3 and C122.4, C122.5 say what the note says; one closed class at n = 23..30 is in the table there |
| 122-O6 | right. `VERIFICATION_ring_size.md`, D4, says "read by the lead"; `VERIFICATION_open_c.md` re-derives R1 only |
| 94_c-O1 | right. I ran both calls again: the outputs are identical to the stored files |
| 94_c-O2 | right. The numbers 3.35, 3.43 to 3.47, 6.5 to 6.7 agree with the PDF that I built |
| 94_c-O3 | right, in the other form that the block describes |

*Corollary R5.* By Lemma R4 the pair { {0}, CB } is a closed class at n = 2^k - 2, k >= 3. The selected set is a union of closed classes and consists of those of least gamma. So it contains both cycles iff this class has minimum gamma, and it equals the pair iff no other closed class has the same minimum. The new statement is proved by what stands there. By grep, the paper cites `PROOF_154.md` only for "partial results", `proofs_open_94_122/PROOF_122.md` uses R5 only for "{0} selected implies CB selected", and `proofs_open_c/PROOF_122.md` uses R1 and not R5. No other document of the repository uses the removed direction; `report_ring_size.md`, Section 5.8, and D4 do not state it.

*Cells of a chain (122-O3).* Two candidates differ by 2s with 1 <= s <= m. Odd n: n divides s, but the cell with index (n - 1)/2 in the chain would be j0 - 1, a zero, so m <= (n - 1)/2. Even n: m >= n/2, all cells of one parity are isolated ones, and y is a checkerboard, which the definition of a chain excludes. Complete, also for n = 3 and 4.

*Theorem 22.9(iii) and Proposition 6.4(iii).* For a power of two n >= 8, Proposition 22.5 and (ii) give k* = 1, where (ii) needs n >= 7. For the other multiples of 4 (all >= 12), Lemma 22.6 gives k* = 0. So "n >= 8" is exactly the range of the proof. The paper prints an outline, not a proof; it says "(ii) to (iv) follow with Proposition 6.3, in (iii) because ...", and is still in step. The item "Class 22" in Section 6.2 already had "4 | n, n >= 8".

## 2. Changes that belong to no finding

All had to follow: the date and "Parts H to O" in the paper; the two paragraphs and the changed sentence in the statement on the use of AI; TRACE, Part O; README and `.zenodo.json`; the dates and the phrase in `test_paper.py`; the last sections of the documents; the two calls in `run_all.sh` and the two output files (94_c-O1). I found nothing that nobody asked for. Missing consequences: C5, C6.

## 3. The record

* Counts from the reports: 1 (26), 2 (73), 2 (37), 2 (45), 1 (30) = 8; 3 (35), 5 (22), 5 (94_zero_8), 3 (94_c), 6 (122) = 22; together 30. "Eight", "22", "twenty-two" and "(3, 5, 5, 3 and 6 in the order above)" are right. "Three sentences of this paper" is right (37-O1, 73-O2, 30-O1). "Six older proof documents" is right.
* The ten reports are copied unchanged but for the inserted block (diff), and the ten folders are identical to the readers' folders but for `REPORT.md`, which is at the root (diff). The hashes that reports 37 and 45 give for the files they read agree with commit 7d4f635.
* The dated notes name the right later documents and say what these prove or compute. No error found there.
* The commit holds no mention of a model name (grep for Opus, Fable, Sonnet, Haiku), so "the repository does not record" is right for the state before this change.

## 4. The placeholders

`@@RUN3@@`, four places:

| place | what the sentence needs |
|---|---|
| `SECOND_READING_45.md:7` | one or more full sentences with a full stop: what was run (program, all 2621 stretches or not), result, stored where. "Section 11 of the document lists both" follows |
| `proofs_45/PROOF_45.md:214` | a table cell: no line break, no bare vertical bar. The place column already names Section 5 and `out/n64/verify.txt`, so both need the new run. Section 5 now says that the full recomputation was made with the first version and only the link with the archived one; this needs a sentence on the third run |
| `paper/TRACE.md:1058` | a sentence after "Rule 45, O2:"; it should name the changed files, so that `:1052` becomes true |
| `paper/ring_size_paper.tex:2657` | a clause in small letters after "was not kept;", ending with a full stop, because "On the same day" follows directly; LaTeX escapes for file names |

`@@BUILD@@`, one place: `paper/TRACE.md:1067`. Pages, overfull lines, undefined references, and the rerun message (C11). The PDF in the worktree is still the one of 22 December (its title page says so). `README.md:193` says "50 pages", which has to agree with the final build.

`@@CHECK@@`, 23 places:

| place | what it needs |
|---|---|
| the ten `SECOND_READING_*.md` (26_all:10, 73:11, 37:12, 45:11, 30:10, 35:13, 22:14, 94_zero_8:14, 122:15, open_c_94:13) | the whole text of a bullet: a separate session read the changes that belong to this report; what it found here; how that was handled |
| the eleven last sections (`PROOF_26_all.md:458`, `PROOF_73.md:365`, `PROOF_37.md:348`, `PROOF_45.md:216`, `PROOF_30.md:258`, `PROOF_35.md:459`, `PROOF_22.md:293`, `proofs_open_94_122/PROOF_122.md:384`, `PROOF_94_zero_8.md:580`, `proofs_open_c/PROOF_122.md:193`, `proofs_open_c/PROOF_94.md:307`) | one sentence after "not by the reading session(s)": a separate session read the changes; for `PROOF_22.md` with C1; for `PROOF_45.md` not covering the third run, unless someone reads that |
| `paper/TRACE.md:1065` | a paragraph: who, what, number of findings, handling, name of the report if this file is archived |
| `paper/ring_size_paper.tex:2667` | one or two sentences at the end of the paragraph. It must say that the text put in after this check (the placeholders themselves, the corrections of C1 to C12) was not read, unless it is |

Nothing else that looks unfinished was found by a search for "@@", apart from the known strings in `VERIFICATION_45.md:348`.

## 5. Tests and build

* `paper/test_paper.py`: 33 passed. `test_26_all.py` 10, `test_73.py` 15, `test_37.py` 15, `test_45.py` 14, `test_30.py` 14 passed.
* `paper/build.sh` into `/home/claude/nacht/check/out`: 50 pages with the placeholders in the text, no overfull line, no undefined reference in the last pass, rerun message: C11.
* Sentences of the paper that no test reads. In a copy I falsified eleven new or changed places at once, and all 33 tests still passed. So no test reads: "Computed for 8 <= n <= 30" (class 37); "and n >= 8" in Proposition 6.4(iii); the parenthesis on a single wall (rule 73); "n >= 10" after Corollary 6.18; the changed sentence "was read by no session before ..."; and in the two new paragraphs "None of the five", "eight", "Three of their twenty-two", "it now requires n >= 8", "which nothing in this paper", "two arguments". The tests read only the title date, the number of occurrences of the dates, and "Parts H to O". The number in Proposition 6.4(iii) is the one that I would put under a test.

## What I did not check

* The mathematics outside the changed places; the theorems themselves were not refereed again.
* The readers' programs were not run again and not read, and their claims about their own runs were taken from the reports.
* That the readings ran as Opus 5.6 and the starting conversation as Fable 5.2, that the conversation is not the one in which the documents were written, and the times. Nothing in the repository shows it.
* The long run for n = 64, and any text that will replace a placeholder.
* The PDF by eye; only its text, its numbering and the log.
* The table and the outline for rule 73 beyond the changed words, and the comparison of every older line of README and `.zenodo.json` with the files.
