# One measuring cell: which rules can be told apart

An unknown elementary cellular automaton is running. You may prepare the start around one cell, and then you see only
that cell. How many experiments does it take to identify the rule, and which rules can never be told apart?

The note in this repository asks what a complete, noisy trajectory says about the rule. Here there is no noise, but only
one cell is seen, and the experimenter chooses the start.

Written between 23 November and 1 December 2026; not part of version 0.7. Status words: **PROVED** (in Lean 4),
**COMPUTED** (complete search by a program, repeated with a second one).

## The protocol

The candidates are the 256 elementary rules on the infinite line. Position, orientation, starting time and start are
known, and there is no measuring error. Every experiment begins anew under the same unknown rule. The cell at
position 0 is black (1) at the start and develops freely afterwards. Only this cell is read. In the short experiments
all other cells start white (0) except for at most four chosen ones, and the reading is three bits: the cell after
steps 1, 2 and 3.

Two rules are in the same class if they give the same readings for *every* allowed start. For the statements about all
times, every start with a black cell at 0 is allowed.

## Results

1. **237 classes. PROVED.** 232 rules can be identified uniquely. Four classes have two rules each: {1, 51}, {156, 157},
   {178, 179} and {198, 199}. One class has the 16 rules under which a black cell stays black for ever. No longer
   observation and no other start with a black cell at 0 splits these five classes.
2. **Three steps and four further black cells are enough, and both are needed. PROVED.** With at most three further black
   cells, rules 76 and 77 give the same readings at every time. No start separates rules 0 and 2 before the third step.
3. **Nine fixed experiments, or four adaptive ones. COMPUTED.** If all starts are chosen in advance, nine is the smallest
   number that identifies every class. If each start may depend on the readings so far, four are enough in the worst
   case and three are not. Both numbers are for readings of three bits. They are the same for the 57 starts with at most
   four further black cells and for all 64 starts on the seven cells that matter.

| last reading after step | 1 | 2 | 3 |
|---|---:|---:|---:|
| classes, any start | 16 | 199 | 237 |

| further black cells, at most | 0 | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|---:|
| classes, last reading after step 3 | 8 | 162 | 234 | 236 | 237 |

## An example

The seven bits of a start are the cells at −3 to 3, from left to right. If the unknown rule is rule 30, the adaptive
plan of `adaptive.py` takes this path:

| experiment | start | readings | classes left |
|---|---|---|---:|
| 1 | `0111101` | `001` | 24 |
| 2 | `0001011` | `101` | 3 (rules 30, 62, 117) |
| 3 | `0001101` | `100` | 1 |

For its mirror image, rule 86, already the first reading is different (`010`), and the plan goes on with another start.

## Where the limit lies

Rules 1 and 51 are the simplest pair. Rule 51 turns every cell over at every step. Under rule 1 a black cell makes itself
and both neighbours white in the next step, and three white cells make the middle one black again. So under both rules
a cell that starts black alternates for ever.

The general proof keeps three bits at every place: the value at the start, the present value under the first rule and
the present value under the second. For each of the four pairs there is a finite set of short blocks that contains every
block of the start, is closed under the dynamics, and contains no block in which the two rules differ at a cell that
started black. This is an induction over all times. `ANCHORED_PROOF.md` gives the argument, and the one for rules 76 and 77.

## How the two smallest numbers were found

* **Nine.** Every pair of classes has to be separated by at least one of the chosen starts. `panel.py` solves this covering
  problem exactly. As a second argument it names eight pairs of rules whose sets of separating starts are disjoint. A
  plan with eight starts would have to take one start from each set, and each of the 211,680 choices leaves a pair open.
* **Four.** `adaptive.py` searches over the sets of classes that are still possible. A separate computation shows why three
  are not enough: even with the best choice of the first two experiments nine classes can remain, and a third
  experiment has at most eight different readings. In the plan it finds, seven classes need two experiments, 148 need
  three and 82 need four.

## Files

| File | Content |
|---|---|
| `ANCHORED_PROOF.md` | the theorem behind results 1 and 2, with its proof |
| `anchored_classify.py`, `anchored_invariants.py` | the finite classification; the closed sets of blocks for the four pairs |
| `panel.py`, `adaptive.py` | the smallest fixed and the smallest adaptive plan (`python3 adaptive.py --json` prints the plan) |
| `Mirror.lean` | definitions of rule, step and orbit; also a result on mirror images of rules that is not used here |
| `AnchoredCensus.lean`, `AnchoredInvariants.lean`, `AnchoredAllTime.lean` | result 1 and the sufficiency in result 2: `ECA.Anchored.same_all_time_iff_representative`, `representative_count`, `same_all_time_iff_four_extra_fingerprint` |
| `AnchoredCensus.lean`, `AnchoredBudget.lean` | the necessity in result 2: `two_ticks_do_not_separate_0_2`, `agreement_at_most_three_nearby` |
| `check.sh` | runs the four programs and compiles the five Lean files |
| `check_own_code.py`, `check_own_code.txt` | the second computation of every number above, and its output |

## Reproduce

```sh
python3 check_own_code.py     # standard library only, two seconds
sh check.sh                   # needs Python 3.9 and Lean 4.36.0 (no Mathlib); about two minutes on two cores
```

`check.sh` ends with the axioms of the main theorem: `propext` and `Quot.sound`. There is no `sorry` and no `native_decide`.

## What was checked on 28 December 2026

* `check.sh` runs through on Linux with Lean 4.36.0.
* `check_own_code.py` was written without the other programs and gives the same classes (with readings up to step 8), the
  same table for 0 to 4 further black cells, the same two smallest numbers and the same path for rule 30. The remark on
  all 64 starts comes from it.
* The Lean statements were read against this text. Result 3 is not formalized.

Not peer reviewed.

## Earlier work

* J. M. Silva, *The program is still there, and searching for it obeys a conservation law*, arXiv:2606.13799v2 (2026),
  Section 2.7 and SI Appendix B: the centre columns of all 256 rules from a single black cell, over 500 steps, are 35
  different sequences. These parts read; a separate count gave the same number.
* V. Elser, *Reconstructing cellular automata rules from observations at nonconsecutive times*, Phys. Rev. E 104, 034301
  (2021): rules from observations that are extended in space. Abstract read.
* H. Fukś, *Solvable Cellular Automata* (Springer, 2023): explicit formulas for more than 60 elementary rules. Not read.
  According to the session that wrote this folder, the case of rules 76 and 77 also follows from such formulas.

An earlier statement of the 237 classes together with the numbers nine and four was not found. The search was short, and
nothing is claimed about priority.

## Provenance

Question, programs, proofs and the original German text were produced by Codex (OpenAI) in sessions directed by Frank
Peterlein. Claude (Anthropic) made the checks of 28 December, wrote `check_own_code.py` and this English version. The
interactive page of the original package (German) is not included.
