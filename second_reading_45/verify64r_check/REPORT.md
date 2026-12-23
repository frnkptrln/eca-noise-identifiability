# Reading of verify64r.c against verify64.c

> **Handling of the findings.** Added on 23 December 2026 by Claude, in the conversation that started this reading. The report below is unchanged. It was written while the run was going on, at 19.5 % of
> the steps. The paths that begin with `/home/claude/nacht/` are those of the machine of that night: `/home/claude/nacht/v64/verify64r.c`, `record3.txt` and `run3r.txt` are now `proofs_45/scripts/verify64r.c`,
> `proofs_45/out/n64/record3.txt` and the third start of run 3 in `proofs_45/out/n64/verify.txt`; `/home/claude/wt/r73` is this repository. The binaries of the folder are not kept.
>
> * W1: the run ended without another start; its final line says "2621 computed in this start, 0 in earlier starts". The sentences on the run use the wording that the finding proposes for this case.
> * W2: the program was not changed during the run. The sha256 of `log.txt` was the same before and after; the head of run 3 names it.
> * W3: there is no line `WRONG` in the record or in the output; `proofs_45/test_45.py` tests it.
> * W4: did not occur.
> * W5: followed. The source, the output and the record are stored, and no sentence says that `verify64.c` itself made the full run.
> * W6: the source is stored as it ran, so its header still says that the differing lines are marked; the lines r14, r21, r23 and r49 differ without the mark.

23 December 2026, 03:58 CET.
Reader: Claude Opus 5.6 (claude-opus-5-6), as my session states it. I made none of the changes.

## Verdict

The computation of a stretch in `verify64r.c` is the one of `verify64.c`. If the run ends with `segments: 0 wrong of 2621 (...)` and `VERIFIED`, then every stretch was recomputed with the logged end state, in this start or an earlier one, provided that the record was written only by this program and from this same log. The program cannot check that condition itself (W1, W2). In the running run it holds as far as I can see: the start reported an empty record. If the run ends without another start, the record plays no part in the verdict.

## Read

* `verify64r.c` (sha256 4807d411...) and `verify64.c` (0741a3b3...), both whole, and their diff.
* `out/n64/log.txt` (46da4473...). The hashes of the log and of `verify64.c` are the ones that `SECOND_READING_45.md` gives.
* `record3.txt`, `run3r.txt`, `run3.sh`, the outputs of the two starts before; `PROOF_45.md` Section 5; `out/n64/verify.txt`; `SECOND_READING_45.md`, O2.
* The running binary (`/proc/PID/exe`) has the sha256 of `/home/claude/nacht/v64/verify64r`. My compilation of `verify64r.c` with `gcc -O3 -march=native -pthread` gives the same file, byte for byte. So the running program is this source.

Line numbers: "r" is `verify64r.c`, "o" is `verify64.c`.

## 1. Is the computation of a stretch the same?

Yes.

* Map: r16 = o11, letter for letter. Check against the rule number: r17 = o12, r26 = o19.
* Start state, number of steps, loop: r20 = o15 (`x=X[q]`, `n=S[q+1]-S[q]`).
* Comparison with the logged end state, and `bad`: r21 = o16, only the unlock has moved to r23.
* Reading the log, the last stretch up to the link, the test for increasing steps and for constants: r27-r34 = o20-o27. Order of the stretches: r24, r36 = o17, o29.
* Choice of the stretch: r19 against o14. New is only that stretches with `isdone` are passed over. `isdone` is written before the threads start (r40, threads at r43) and only read afterwards.

## 2. Can it print "0 wrong" and VERIFIED although a stretch was not recomputed with the right result?

Not with a record that this program alone wrote from this log. Otherwise yes; tests 6b and 7 below show it.

* **What is written, and when.** r22 writes one line after the last step of the stretch and after the comparison, inside the lock, then `fflush` and `fsync`. `ok` is written only if the computed state equals the logged one. A stretch that was cut off leaves no line. The two threads cannot mix their lines.
* **What is accepted.** r38-r40: the line must begin with `ok` and have four readable fields; number, both steps and end state must equal the log. Any other `ok` line with four fields stops the program with exit code 1 (r39). All other lines are passed over without a message.
* **Duplicates** count once (r40, `if(!isdone[q])`).
* **Truncated last line.** Cut before the end state: passed over, the stretch is computed again. The next line is then written onto the cut one and is lost at the following start, so that stretch is computed once more. Cut inside the end state: the program refuses to start (W4). Only the newline missing: accepted, rightly. A cut end state cannot pass as the right one: that would need the state 0, which r34 excludes.
* **WRONG lines** are not read. The stretch is computed again and `bad` counts only this start (W3).
* **Counters.** `done` is the number of different stretches in the record plus those computed in this start; the loop ends only at `done = m-1` (r44). "computed in this start" is the difference m-1-fromrecord (r49), and it is right because of that condition. `stepsdone` is used only for the percentages.
* **Failed writes** to the record are not noticed (r22). They cost only a repeated computation.
* **Another log or chain.** Refused as soon as one line differs in a step or an end state. Not in the line, and so not checked: the START state of the stretch, the chain number, the name or hash of the log (W2).

What a reader has to trust beyond the program text:

1. All lines of the record were written by this program. An `ok` line holds nothing that is not in the log; it can be written from the log without computing.
2. They were written from the same log and chain.
3. The usual: compiler, processor, memory, for all starts.

Condition 1 and 2 are needed only if the final line names a number other than 0 for "in earlier starts".

## 3. Other changes that touch the final message

None that touch the verdict. r50 (the VERIFIED line and its conditions), r48 (partner of the link, rotation) and the exit code r51 equal o37, o35 and o38. Changed are the bracket in r49; the mode `link`, which is gone (`linkonly=0`, r25; a fourth argument `link` would now be the name of a record file); and the start with three arguments, which ends with a usage line. With fewer than three both programs read a missing argument (by reading, not tested).

## 4. Tests on synthetic chains

`gen.c` (own map, checked cell by cell against the number 45) makes chains with 12 stretches (15 million steps) and 300 stretches (1.37 * 10^9 steps). The start states have spatial period 32, so that a link is found soon. Both programs were compiled unchanged; `shim.so` only shortens the 60 s wait of the main loop. Script `tests.sh`, output `tests_out.txt`.

| case | what the program did |
|---|---|
| 0. `verify64.c`, short log | 0 wrong of 12, VERIFIED |
| 1. fresh run | the same, "12 computed in this start, 0 in earlier starts" |
| 1b. again with the full record | 0 computed, 12 by the record, VERIFIED |
| 2. 300 stretches, SIGKILL three times | record of 21, 59, 84 lines; then 216 computed + 84 by the record, VERIFIED; 300 lines, 300 different stretches |
| 3. `ok` line with wrong end state | refused, exit 1, the line is printed |
| 3b. `WRONG` line in the record, right log | computed again, "0 wrong", VERIFIED; the WRONG line is not mentioned |
| 3c. `ok` and `WRONG` for the same stretch | `ok` counts, not computed again, VERIFIED; no mention |
| 4. last line cut at every length (0 to 37 characters) | 0 to 21: passed over, computed again; 22 to 36 (inside the end state): refused, at every further start too; 37 (only the newline missing): accepted |
| 5. log with one wrong state | the 2 stretches that touch it WRONG, no VERIFIED, exit 1 |
| 5b. again with its record | the 2 computed again, WRONG again, exit 1 |
| 5c. right log with the record of 5 | 2 computed, 10 by the record, VERIFIED (true here) |
| 5d. wrong log with the record of the right one | refused, exit 1 |
| 6. record of another log | refused, exit 1 |
| 6b. log with a wrong START state, full record of the right log | **0 wrong of 12, VERIFIED: false** (6c, the same log fresh: 1 wrong) |
| 6d. same states, other chain number | record accepted |
| 7. log with a wrong state, record written from that log by `awk` | **0 wrong of 12, VERIFIED: false** |
| 8. every line twice | counted once, VERIFIED |
| 9. record `/dev/full` | no result: the device gives endless zeros when read, so the program never got past reading. A fault of my test, not of the program. |

## 5. Own recomputation from the log

`own.c` uses another form of the rule, checked against the number cell by cell. It recomputed the 78 shortest stretches of chain 1, 1,969,594,605 steps in 8.4 s. All 78 end states equal the log (`own_out.txt`).

Comparison with `record3.txt`: none of the 78 was there yet. The program takes the longest stretches first; the shortest one in the record had 6.7 * 10^9 steps, more than my limit. The 132 lines present at 03:58 are all `ok`, all different, and fit the log in steps and end state (`cmp.txt`). By question 2 that agreement is no evidence of the computation.

## Findings

No finding shows an error in the running computation.

**W1. Minor, for the wording. The record is no evidence by itself.** Its `ok` lines can be written from the log (test 7). If the run is continued after an interruption, the final line rests on the record having been written by the program alone. *Proposed, if the final line says "0 in earlier starts":* "The recomputation was made in one start by `verify64r.c`, which is `verify64.c` with a record of the finished stretches; all 2621 stretches were recomputed, with no difference." *If it names another number N:* "... in K starts; N of the 2621 stretches were finished in earlier starts and are taken from the record file, which only this program wrote."

**W2. Minor. The start state of a stretch, the chain and the log are not in the record.** With a full record of another log that differs only in the start state of the chain, the program prints a false VERIFIED (test 6b). With a partial record of another log the start state is likewise unchecked for every recorded stretch whose predecessor is not recorded. It does not touch this run as long as the log stays unchanged and `record3.txt` is used for it alone. *Proposed:* do not change the program during the run; store the sha256 of the log beside the output (46da44736b113231...) and compare it at the end.

**W3. Minor. Earlier WRONG lines are not reported.** After a WRONG and a new start with a right result, the program prints "0 wrong" (tests 3b, 3c). *Proposed:* before the result is stated, `grep -c WRONG` on `record3.txt` and `run3r.txt`. At 03:58 both gave 0.

**W4. Minor, on the safe side. A line cut inside the end state stops every further start** (test 4). `run3.sh` then starts a program that ends at once. The remedy is to delete that one last line by hand; this should then be said in the output file, because of W1.

**W5. Minor, provenance (O2).** The running program is not the archived one. *Proposed:* store `verify64r.c`, `run3r.txt` and `record3.txt` in the repository, and do not write that "the archived `verify64.c`" was run over all stretches. Correct is: "a version of `verify64.c` that differs only in keeping a record; map, steps, comparison and link are the same lines."

**W6. Cosmetic.** The header says that the differing lines are marked "record". Not marked are r14 (`unistd.h`), r21 and r23 (the unlock moved) and r49 (the changed message). r39-r42 belong to the block marked at r37.

## Not checked

* The result of the running run; it was at 19.5 % of the steps.
* Any stretch of the record by own computation, and stretch 0 (2.03 * 10^9 steps, just over the limit).
* The other chains of the log, `ketten64.c`, and the mathematics of Section 5 beyond the paragraph on this computation.
* A power failure in the middle of a write; test 4 stands in for it. Two programs at once on the same record. A disk that is full.
