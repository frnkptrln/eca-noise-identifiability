# Check of the changes in `proofs_18_146/PROOF_18_146.md` after two readings

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the session that wrote the proof. The report below is unchanged; its line numbers are those of the document as it stood when it was read (410 lines, sha256 9834c90fbc3d1422...). The report names no digest: this is the digest that the document had from its last change before the check (04:20:19) until the changes below, and the private copy in which the check ran the tests (`copy/` in the report) has the same.
>
> * D1: followed as proposed, in the head and in the first paragraph of Section 11: "no wrong numbered statement or gap in a proof", and that the second reading found one wrong side remark (O2).
> * D2: followed as proposed, in "How the document came about" and in the third point of Section 9: the verification read the part on kinks line by line, the second reading statement by statement.
> * D3: both proposals. Assertions were added to `test_numbers_read_from_the_document` for the six places, and for three more places of the same kind (the ring sizes of the sampled construction in Section 9, the second range in the row V2 of Section 10, the "n <= 32" of the first point after the table of Section 8); a change of the number at each of the nine places now fails the test (tried in memory, nine of nine noticed). The sentence in the second point of Section 9 now says "most", names the check, and says that not every number was tried.
> * D4: followed in the document (row V7 of Section 10, second point of Section 9): "or from the limit of the test's own loop (`test_claim_a`)". The block in `VERIFICATION_18_146.md` was not edited by me; the corrected bullet was written for the conversation that placed the blocks.
> * D5: followed as proposed, at both places: "by Theorem 2(e), (b) the zero state is selected alone and k* = 2", and "(in the sense of the sentence above the table)".
> * D6: followed as proposed: Corollary 3 is "PROVED; the sentence on Theorem 2 given the results of the paper named there".
> * D7: followed as proposed.
> * D8: followed. The head, "How the document came about", the first point of Section 9 and the end of Section 11 name this check and its limits (it did not verify the proofs again). The corrected last bullets of the two blocks were written for the conversation that placed them.
> * `PYTHONDONTWRITEBYTECODE=1 python3 -m pytest proofs_18_146/test_18_146.py -q -p no:cacheprovider` after the changes: 25 passed. No script and no stored output changed in this pass. Section 12 of the document lists the changes. They were made by the session that wrote the proof and were read by no separate session.
> * Added by Claude in the conversation that started the sessions of that night. Paths that begin with `/home/claude/` are those of the machine of that night: `/home/claude/eca-noise-identifiability` is this repository, and
>   `/home/claude/nacht/check/new_18_146/` is this folder. The private copy of the proof folder in which the check ran the tests (`copy/`) and its scratch files are not kept. The check was started as a session of Claude Opus 5.6.

Written 23 December 2026, 04:26 CET (work began 04:20). Reader: Claude, by its system prompt Opus 5.6 (claude-opus-5-6), a separate session. I wrote none of the files that I read. The proofs were not verified again. Line numbers without a file name are those of the present document (410 lines).

## Verdict

All ten findings are handled as the blocks and Sections 10 and 11 say, with one imprecise description (V7, see D4). Every changed place is right as mathematics. The changes put nothing wrong into a theorem, lemma or proof. Eight findings of my own concern statements about the readings and the tests, status words and wording. Theorem 2, Theorem 12 and Corollary 13 show no change in substance.

## 1. The ten findings

| finding | handled as stated | changed place right | new wording (line) and remark |
|---|---|---|---|
| V1 | yes | yes | 258 and 44: "given Lemmas 2.2, 2.3 and Theorem 2.8 of the paper". 33 to 36 and 38: "given the results of the paper named in Theorem 2". 29: "**PROVED**, given the results of the paper named in Theorem 2." The proof of Proposition 11 uses 2.3, 2.8 and, directly and through Theorem 2(c), 2.2; Theorem 2(c) needs neither 2.5 nor 2.6. So the list is complete. The same kind of gap remains at Corollary 3 (D6). |
| V2 | yes | yes | 39: "**COMPUTED**, independently of Theorem 12: G1 up to rotation by `big18.c` for n = 4..32 and, in the verification, by `verify_18_146/necklace.c` for n = 4..32; G1 on all states by `g1ring.c` for n = 4..29", then "follows from this by Theorem 2(e), (b)". 46: "for n = 21..32 from the computed G1 by Theorem 2 and the remark after its proof". 47: "in the sense of the row above". 331: "not a computation of k_v from the definitions". Lines 49 and 366 were not brought into line (D5). |
| V3 | yes | yes | 211: "with the probability that the law of its density gives to the set of states whose orbits end on that cycle. For the density 1/2 this probability is proportional to the number of these states". The sentence after it is loose (D7). |
| V4 | yes | yes | 327: "Theorem 2 against `direct.py` for n = 4..11 (`out/direct_check.txt` also lists n = 3, which is not compared, because Theorem 2 needs n >= 4)" |
| V5 | yes | yes | 226: "(Proposition 7(a), Lemma 4(b) and the linearity of G, as in the proof of Corollary 10)" |
| V6 | yes | yes | `seeds.py` 2, 11, 13, 17, 18, 76 now name Lemmas 5 and 6. Putting the old numbers back gives exactly the old digest becdee92e9b3e5cf, so nothing else in the file changed. |
| V7 | yes, except for the source of one number (D4) | yes | All 18 remaining changes of the verifier's list are now noticed (Section 4). The count 18 + 1 = 19 is right. Line 373 says too much about the other numbers (D3). |
| O1 | yes | yes | 327: "It finds one for every class at n = 4, 7, 8, 15, 16, 30, 31 and 32, for both rules"; "under rule 18 at n = 30 a single edge for 259 classes and two edges for 1 class". 377 names n = 30. The two n = 30 blocks of `out/paths.txt` have the content of the reader's `author_sample64_n30.txt`. There are 16 blocks, 14 for the special n. |
| O2 | yes | yes | 211: "for the densities 1/4, 1/8 and 3/4 the states are weighted by their numbers of ones." Right: such a state has the probability p^r (1-p)^(n-r) with r ones. |
| O3 | yes | yes | 266: "Up to rotation, and up to the step at which the orbit reaches **0**, Lemma 5 and Lemma 6(b) are the cases of Proposition 9"; "The last step into **0** ... loses the kinks; Proposition 9 does not apply to it, Lemmas 5(b) and 6(b) do." I followed this by hand. For even n the states psi(u), u != **0**, have exactly two kinks: the two gaps that are symmetric about the cells 0 and L+1 are different, odd on n + 2 cells, and each loses one cell. So no kink is lost before the last step. |

## 2. Did the changes bring in anything wrong?

*Statuses and "given" lists.* Every row of the table of Section 0 agrees with the status of the statement that it cites. The labels [2.2] to [2.8] agree with a count in the source of the paper.

*Ranges against the stored files* (`ranges.py`, `ranges.txt` in this folder):

| range | file | result |
|---|---|---|
| `big18.c`, n = 4..32 | `proofs_18_146/out/big18/` | 29 summaries and 29 class files; both rules: a path from every cycle; no edge leaves {**0**} exactly at n = 4, 7, 8, 15, 16, 31, 32 |
| `necklace.c`, n = 4..32 | `verify_18_146/out/necklace.txt`, `out/necklace/` | 58 runs, the same two statements hold in each; `compare_edges.txt`: 382972 edges, n = 4..32, no difference |
| `g1ring.c`, n = 4..29 | `proofs_18_146/out/g1ring/` | 52 files, both rules |
| definitions, n <= 20 | `data/fw_sweep.csv` | 34 rows, n = 4..20; k* = 2 at n = 4, 7, 8, 15, 16 only. `fwlib.classify` takes k_v from gamma and R, not from Theorem A |
| `direct.py`, n <= 11 | `out/direct_check.txt` | n = 3..11, four rules |
| `direct.c`, n <= 17 | `verify_18_146/out/direct.txt` | n = 4..17, both rules |
| n = 21..32, all k_v | line `k_by_theorem` of `big18_N.txt` | present, as the row says |
| n = 30, second program | `out/paths.txt` | 260 classes (259 and 1) and 261 classes (260 and 1), no class without a path |

*Digests.* `big18.c`, `sample64.c`, `kinkpath.py`, `make_table.py`, `kinkedges.py`, `cover.py`, `direct_check.py`, `out/table.txt`, `classes_31.txt` and `classes_32.txt` have the digests that the verification names. In `out/` only `paths.txt` and `seeds.txt` are newer than the run of 02:39 to 02:42. This agrees with line 406 and the blocks.

*Inconsistencies that I found:* D1, D3, D5, D6 below.

## 3. Head, "How the document came about", Section 9

They were right about the sequence of work, with three exceptions: the head says more than the second reading says (D1), "line by line" is not in the second report (D2), and the second point of Section 9 is not true as written (D3). The first point of Section 9 is right about the tests and `run_all.sh`; the points on n = 30 to 32, on n = 63, 64 and on n = 127, 128 agree with the files. "Read by no separate session" was true when it was written and is out of date with this report (D8).

## 4. The tests

Private copy: `copy/` (the folder, `proofs_open_c/scripts/`, `data/fw_sweep.csv`; the tests do not open the paper). Unchanged copy: 25 passed. Each change was made alone and the whole test file was run (`mutate.py`, `mutate.txt`).

The five changes of the task:

| change | noticed by |
|---|---|
| "at most 40 cycles are expanded" to 50 | `test_numbers_read_from_the_document` |
| n = 30: "259 classes" to 258 | `test_paths_second_program` |
| "up to 11 cells" to 12 | `test_claim_a` |
| line 39, `g1ring.c` "n = 4..29" to 4..30 | `test_numbers_read_from_the_document` |
| line 46, "n = 21..32" to 20..32 | `test_numbers_read_from_the_document` |

The 16 other numbers of finding V7 that still stand in the text were changed too; all 16 were noticed by `test_numbers_read_from_the_document`. So the tests do what the block says. The numbers are taken from the named sources and put into the sentence, not only looked for as fixed text; the exception is the 11 of `test_claim_a` (D4).

Seven more changes at places outside the V7 list were not noticed. One of them (`necklace.c`, n = 4..32) is an exception that line 373 names. The other six are not named there (D3).

## 5. Theorem 2, Theorem 12, Corollary 13

No change in substance is visible. No older copy exists, so this is a judgment from quotations. The verification describes Theorem 2(a) to (e), Theorem 12 ("every cycle has a directed path of G1 to {**0**}, every n >= 3") and Corollary 13 (k* = 2 at n = 2^k and 2^k - 1, otherwise 1; all k_v at the special n and at 2^k - 2; rules 183 and 182 with complemented codes; given 2.2, 2.3, 2.5, 2.6, 2.8) as they stand now. The second report agrees. The steps that both reports cite by line (258, 264, 266, 287, 288, 293) stand at the same line numbers. In Corollary 13 of Section 0 only the "given" changed, from "the same results" to those of Theorem 2; this agrees with line 300, which was the right list.

## 6. Own findings

| no. | seriousness | place | finding | proposed correction |
|---|---|---|---|---|
| D1 | claims more than is shown | 3, 398 | "Neither found a wrong statement" and "It found no wrong statement". The second report says "no wrong statement among the numbered statements" and counts one wrong side remark (O2); line 403 itself calls O2 so. | "Neither found a wrong numbered statement or a gap in a proof; the second reading found one wrong side remark (O2)." |
| D2 | claims more than is shown | 10, 374 | Both sessions are said to have read the part on kinks "line by line". The second report does not say this; it gives a verdict per statement and names 02:47 to 02:52 as its time. | "The verification read it line by line, the second reading statement by statement." |
| D3 | wrong statement (about the tests, not mathematics) | 373, last sentence | "The other counts and ranges that come from a program or an output of this folder are read by a test". Not noticed when changed: "n = 31, 32, 63, 64" (324), "n = 31, 32, 63 and 64" (293), "n = 30, 31, 32, samples" (327), "computed for n <= 32" (47), "for every n from 4 to 32" (327), "(n <= 20)" (388). | "Most other counts and ranges ... are read by a test; the ring sizes of the samples in Sections 6 and 8 and some repetitions of a range are not." Or add assertions. |
| D4 | wording | 393; block on V7 in `VERIFICATION_18_146.md` | The 18 numbers are said to be taken from `run_all.sh`, `sample64.c`, `data/fw_sweep.csv` or a stored output. The 11 of `test_claim_a` comes from the constant `CLAIM_A_NMAX` of the test file, which is also the limit of its loop. | Add "or from the limit of the test's own loop (`test_claim_a`)". |
| D5 | status that claims more than is shown | 49, 366 | V2 was not carried through. 49 lists "the zero state is selected alone and k* = 2" at n = 31, 32 under "reached, with all cycles"; 366 has "**COMPUTED** for n <= 32" for codes on selected cycles and k_011 = k_110 = 1. For n > 20 both come from the computed G1 by theorems. | 49: "... has a path to {**0**}; by Theorem 2(e), (b) the zero state is selected alone and k* = 2". 366: add "(in the sense of the sentence above the table)". |
| D6 | status that claims more than is shown (incomplete "given") | 308, 309 | Corollary 3 states that Theorem 2 holds for rules 183 and 182 and is marked PROVED without a "given"; that part rests on the results named in Theorem 2. V1 did not name this place. The row at 45 (same k*) needs no "given". | "**PROVED**; the sentence on Theorem 2 given the results of the paper named there." |
| D7 | wording | 211 | "Either way sample A says little about cycles on which few orbits end". At density 1/8 a set of few states with few ones can have a noticeable probability, so the number of orbits is not the measure there. | "Sample A says little about cycles whose set of such states has a small probability under these laws." |
| D8 | minor | 3, 10, 372, 408; the blocks in both reports | "Read by no separate session" is out of date now. | Name this check and its limits. Changes made after it are again unread. |

By seriousness: wrong statement 1 (D3, about the tests); claims more than is shown 4 (D1, D2, D5, D6); wording 2 (D4, D7); minor 1 (D8). None touches a proof or a value.

## 7. Not checked

* The proofs, beyond the places that were changed and their "given" lists.
* The old wording, except as quoted in the reports and, for `seeds.py`, by its digest.
* `run_all.sh` was not run; its changed loop was read, and the tests repeat its runs for n = 4, 7, 8, 15, 16, 30 and 31, not for n = 32.
* The verifier's and the second reader's programs were not run or read as programs, except `mutations.py`; only their outputs were used.
* The statements in the blocks on which model wrote or verified what, and the times that they name.
* The literature remarks in line 378.
