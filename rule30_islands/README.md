# Rule 30: a family of periodic tails that the centre column cannot have

Rule 30 computes the next row by

    new(x) = old(x−1) XOR (old(x) OR old(x+1)).

Start with a single black cell at x = 0. Let c(t) be the centre column, the cell at 0 after t steps, and r(t) the cell to
its right. The first Rule 30 Prize problem asks for a proof that c never becomes periodic. It is open. This folder
excludes one family of tails.

**Theorem.** Suppose that from some time on the centre column consists of the words 11, 1011, 10011 and 11011, in any
order, each followed by at least nine zeros, where the numbers of zeros may differ from gap to gap. Then the centre
column is not eventually periodic.

So it cannot end, after any transient, in the endless repetition of

    1011 000000000 11011 000000000

(the spaces only mark the words). The theorem does not say that such a structure ever occurs, and it does not say that
the four words are missing from the centre column.

Written on 1 December 2026; proved in Lean 4; not part of version 0.7.

## Four bits of the centre fix the neighbour

This step holds for every start. From the beginning of the fourth complete word on, r(t) can be read off the four bits
of c just before t, the oldest first:

| the last four bits of the centre | right neighbour now |
|---|---|
| 0001, 0010, 0101, 1001, 1011, 1101 | 0 |
| 0000, 0011, 0100, 0110, 1000, 1100 | 1 |

Three bits would not be enough: directly after `11` the last four bits are 0011 and the neighbour is 1, directly after
`1011` they are 1011 and the neighbour is 0. The last three are 011 both times.

The proof follows the six cells to the right of the centre. At first all 64 states are possible, and at every step the
cell beyond them may be 0 or 1, so that every real development is included. At the beginnings of the words 28, 16 and
then 11 states are left, and every further block of word and gap leads back into these 11. For gaps of arbitrary length
a finite computation is enough: after nine zeros the six cells are in the set of that stage, and one more zero maps each
of the three sets into itself.

## Why this excludes a period

If the centre column had period P from some time on, the neighbour would have it too, from four steps later. Two
adjacent columns that are both eventually periodic are impossible for this start (Jen 1990). `Doublet.lean` proves this
step directly. The next value of a cell and the present values of the cell and of its right neighbour determine the
left neighbour. So a common period P from time T on passes to the left, column by column, with the same T and P. At
position −(T+P) the cell would then have the same value at the times T and T+P. At time T it lies outside the
pattern and is white; at time T+P the left front, which is always black, has just reached it.

## What it does not show

* The prize problem stays open. The tail 010101…, for example, has no long gaps and is not covered.
* With a minimum gap of eight zeros these six cells no longer fix the neighbour (`check_own_code.py`). Whether the theorem
  holds for eight zeros is not decided here.

## Relation to the Rule 30 Prize kit

Looked up on 28 December 2026 in the [official kit](https://github.com/WolframInstitute/Rule30PrizeKit) (commit
`d21a0ec`), in its table of modules, in the headers of the modules on mixtures and by a text search for the words. The
modules were not read in full.

* Each of the four words alone, repeated with one fixed gap, is excluded there: from eight zeros on for 11 and 10011, from
  nine on for 1011 and 11011 (`Rule30PaddedWords`).
* Free mixtures of 11 and 10011, with further words, are excluded there since 4 December 2026, from eight zeros on
  (`Rule30ShieldDiodeMixtures`).
* Free mixtures that contain 1011 or 11011 were found there only for much longer gaps (`Rule30WhitePaddingMixtures`).

Nothing is claimed about priority.

## Files

| File | Content |
|---|---|
| `StripCertificate.lean` | one step of the six cells with free outer cell, and sets of their states |
| `Doublet.lean` | the orbit of the single black cell, and the step "two adjacent columns are not both eventually periodic" |
| `IslandCertificate.lean` | the four words, the sets of 28, 16 and 11 states, and the table above for every gap of at least nine zeros |
| `Islands.lean` | `Rule30.Islands.synchronized` (the table, for every start) and `Rule30.Islands.seed_aperiodic_of_islands` (the theorem) |
| `islands.py` | the finite computation in Python |
| `check.sh` | runs `islands.py` and compiles the four Lean files |
| `check_own_code.py`, `check_own_code.txt` | a second computation, and its output |

## Reproduce

```sh
python3 check_own_code.py     # standard library only, one second
sh check.sh                   # needs Python 3.9 and Lean 4.36.0 (no Mathlib); half a minute
```

`check.sh` ends with the axioms of both theorems: `propext`, `Classical.choice` and `Quot.sound`. There is no `sorry` and no
`native_decide`.

## What was checked on 28 December 2026

* `check.sh` runs through on Linux with Lean 4.36.0.
* `check_own_code.py` was written without `islands.py`. It gives the same sets and the same table, compares the table with
  the neighbour in 2000 long random right halves (348,117 comparisons, no difference), and checks the two facts used in
  the last step for 400 steps of the real orbit.
* The Lean statements were read against this text.

Not peer reviewed.

## Sources

* S. Wolfram, *The Rule 30 Prizes*, Problem 1, https://rule30prize.org/
* E. Jen, *Aperiodicity in one-dimensional cellular automata*, Physica D 45 (1990), 3–18. Not read; what is used of it is
  proved in `Doublet.lean`.

## Provenance

Statement, programs, proofs and the original German text were produced by Codex (OpenAI) in sessions directed by Frank
Peterlein. Claude (Anthropic) made the checks of 28 December, looked through the kit, and wrote `check_own_code.py` and
this English version. A side remark of the original on another open statement of the kit (Q01) is left out.
