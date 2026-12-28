# Rule identifiability in elementary cellular automata under dynamical noise

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23399100.svg)](https://doi.org/10.5281/zenodo.23399100)

Exact computation (no sampling, no seeds) of how well the rule of an elementary cellular
automaton on a ring of 12 cells can be identified from a trajectory when the dynamics is
corrupted by independent bit flips with probability ε per cell and step.

* `paper/ring_size_paper.pdf` — the ring-size paper (version 3, 23 December 2026; its own record: https://doi.org/10.5281/zenodo.24482169): for which ring sizes small noise selects cycles that leave part of the rule table unused, proved for rules 154, 43, 142, 94 and 26, with further results for rules 35, 22, 94, 122, 73, 37, 45 and 30 whose full proofs are in the next folders
* `proofs_26_all/` — the proof document of 21 and 22 December 2026 for rule 26: the cycles that contain 111, and k* for every ring size, with scripts, tests and outputs; verified in `VERIFICATION_26_all.md`; read a second time by a session of Claude Opus 5.6 in `SECOND_READING_26_all.md`
* `proofs_73/` — the proof document of 22 December 2026 for rule 73: k* = 0 on every ring of at least ten cells, with scripts, tests and outputs; verified in `VERIFICATION_73.md`; read a second time by a session of Claude Opus 5.6 in `SECOND_READING_73.md`
* `proofs_37/` — the proof document of 22 December 2026 for rule 37: k* = 0 if the number of cells is 0 or 5 mod 6, and k* = 1 otherwise, on every ring of at least eight cells (from eleven cells on proved, below that computed), with scripts, tests and outputs; verified in `VERIFICATION_37.md`; read a second time by a session of Claude Opus 5.6 in `SECOND_READING_37.md`
* `proofs_45/` — the proof document of 22 December 2026 for rule 45: k* = 0 on every ring of at least four cells whose size is not a power of two, with scripts, tests and outputs; verified in `VERIFICATION_45.md`; read a second time by a session of Claude Opus 5.6 in `SECOND_READING_45.md`
* `proofs_30/` — the proof document of 22 December 2026 for rule 30: k* = 0 on every ring of n ≥ 4 cells where n is neither 3 · 2^k nor 5 · 2^k, with scripts, tests and outputs; verified in `VERIFICATION_30.md`; read a second time by a session of Claude Opus 5.6 in `SECOND_READING_30.md`
* `proofs_18_146/` — the proof document of 23 December 2026 for rules 18 and 146, which the paper names and does not treat: k* = 2 if the number of cells is a power of two or one less than a power of two, and k* = 1 otherwise, on every ring of at least four cells, with scripts, tests and outputs; verified in `VERIFICATION_18_146.md`; read a second time by a session of Claude Opus 5.6 in `SECOND_READING_18_146.md`; not part of version 0.7
* `proofs_22_all/` — the document of 23 December 2026 on rule 22, beyond Section 6.2 of the paper: on rings whose size is not 1 mod 4, the orbit of a single one reaches the zero state exactly for the sizes 2^k − 2, 2^k − 1 and 2^k; the cycles that leave a part of the rule table unused, on every ring; k* ≤ 1 from seven cells on; k* = 0 from nine cells on where that orbit does not reach the zero state and neither 8 nor 10 divides the size (11, 22 and 33 cells by computation; Theorem 5 and Lemma II of the document rest on finite searches and computations by programs); the statement R(n) of the paper is computed up to 39 cells and stays unproved; with scripts, tests and outputs; verified in `VERIFICATION_22_all.md`; read a second time by a session of Claude Opus 5.6 in `SECOND_READING_22_all.md`; not part of version 0.7
* `proofs_122_even/` — the document of 23 December 2026 on rule 122 on rings of even size, beyond Section 6.2 of the paper: the orbit of three adjacent ones is a doubled orbit of rule 90 on a ring with two more cells; from eight cells on, if the size is not of the form 2^k − 2, k* = 0 exactly if the cycle of the two checkerboard states is noise-selected; computed: the one-flip graph up to 44 cells, and k* = 1 at 42, 50 and 66 cells, so the pattern of the paper's computed range (k* = 1 exactly at 4 cells and at the sizes 2^k ± 2) does not continue; with scripts, tests and outputs; verified in `VERIFICATION_122_even.md`; read a second time by a session of Claude Opus 5.6 in `SECOND_READING_122_even.md`; not part of version 0.7
* `proofs_open_35_22/`, `proofs_open_94_122/`, `proofs_open_c/` — the proof documents of 8 and 15 December 2026 for Section 6.3 of the paper and for rule 94 on three and four cells, and the computations up to 30 cells, with scripts and outputs; verified in `VERIFICATION_open_35_22.md`, `VERIFICATION_open_94_122.md` and `VERIFICATION_open_c.md`; the documents on classes 35 and 22 and on rules 94 and 122 read a second time by sessions of Claude Opus 5.6 in `SECOND_READING_35.md`, `SECOND_READING_22.md`, `SECOND_READING_94_zero_8.md`, `SECOND_READING_open_c_94.md` and `SECOND_READING_122.md`
* `lean/` — Lean 4 proofs of the general theorem of the paper (Theorem 2.8) and of its results for rules 154, 43 and 142; `lean/README.md` lists the statements, the differences from the paper and what is not formalized
* `anchored_cell/` — the other way round (1 December 2026, not part of version 0.7): no noise, one measuring cell instead of the whole trajectory, and starts that are chosen: the 256 rules fall into 237 classes that no experiment of this kind can split (proved in Lean), and nine fixed or four adaptive experiments identify the class (computed)
* `rule30_islands/` — rule 30 from a single black cell (1 December 2026, not part of version 0.7): a family of periodic tails that its centre column cannot have, proved in Lean; a partial result on the first Rule 30 Prize problem, which stays open
* `report_boundaries.md` — the same question on a row with walls instead of a ring (version 0.6): computed for rows up to 20 cells, proved for the additive rules 60, 90 and 150
* `note/note_v0.2.pdf` — the note, version 0.2 (English, with all 88 rule classes tabulated in the appendix); `note/note.pdf` is version 0.1
* `code/` — the computation (Python 3, NumPy, SciPy for one sparse matrix, pandas and matplotlib for tables and figures)
* `data/` — every data file the note is built from, with `MANIFEST.sha256`
* `VERIFICATION.md` — report of the independent verification session (its findings A1–A10 are fixed in this version)
* `reproduce.sh` — regenerates `data/`, the figures, `note/numbers.tex`, `note/table_classes.tex` and the PDF

Repository: https://github.com/frnkptrln/eca-noise-identifiability · DOI: https://doi.org/10.5281/zenodo.23399100 (all versions; the single versions are listed there) · License: CC BY 4.0 (`LICENSE`), covering the note, the data and the code.

Cite as: Peterlein, F. (2026). *Rule identifiability in elementary cellular automata under dynamical noise* (v0.7). Zenodo. https://doi.org/10.5281/zenodo.23399100

Cite the ring-size paper as: Peterlein, F. (2026). *Noise-selected cycles of elementary cellular automata and the arithmetic of the ring size* (version 3). Zenodo. https://doi.org/10.5281/zenodo.24482169

## In plain words

An elementary cellular automaton is a row of cells, each 0 or 1. At every step each cell looks at itself and its
two neighbours and takes its new value from a fixed table with eight entries, one for each thing it can see. The
table is the rule. Here the row is closed to a ring: there is no first and no last cell.

Left alone, such a system ends in a loop: one pattern, or a sequence of patterns, that repeats for ever. A
rule usually has many loops, and where the system starts decides which one it ends in.

Now disturb it a little: at every step each cell is flipped by mistake with a small probability. The system no
longer stays in one loop, because now and then an error throws it into another. But it does not divide its time
evenly. The rarer the errors, the more of its time it spends in some of the loops (in the text: the cycles of least
stochastic potential, the noise-selected cycles). Which loops these are, and how many, depends on the rule and on
the number of cells.

Why this matters here: someone who only watches the patterns can work out the rule, but only those of the eight
table entries that the patterns use. If the selected loops use all eight, the rule can be read off quickly, and the
more quickly the rarer the errors. If they leave an entry unused, the watcher learns it only from the rare
excursions, and more slowly the rarer the errors are. The number k* of the note is 0 in the first case and at least
1 in the second. (This is the result of the note, which the paper quotes; the paper itself proves statements about
k*.)

The ring-size paper (`paper/ring_size_paper.pdf`) shows that for some rules the outcome depends on the number of
cells, and on its arithmetic rather than its size: for rule 154 on whether the number of cells is a power of two,
for rules 43 and 142 on whether it is divisible by 4, for rule 94 on whether it is divisible by 3 (from five or
six cells on; on four cells rule 94 is an exception). In each case
there is one special pattern: stripes of period 4 or 3, which fit on the ring only when the period divides the
number of cells, or the all-zero pattern, which recovers from every single error exactly when the number of cells
is a power of two. Where the stripes fit (from four cells on for rules 43 and 142, from six cells on for rule 94),
or where the all-zero pattern recovers, the noise selects that pattern, and it leaves table entries unused. Add or
remove one cell, and this is no longer so: the stripes do not fit, and for rule 154 every loop is selected, the
all-zero pattern included.

Rule 26 is less simple. If the number of cells is a power of two, the noise selects the all-zero pattern, as for
rule 154. For every other number only one table entry can stay unused, the one for three neighbouring cells that are
all 1, and whether it is used depends on remainders of the number of cells: it is used, for example, whenever the
number leaves the remainder 2 on division by 3.

For rule 73 the number of cells matters only on small rings: from ten cells on the selected loops always use the whole
table. Under this rule two neighbouring ones between two zeros never change. Such pairs are walls, and the cells on one
side of a wall do not notice what happens on the other. Single errors build walls and shift them. In this
way one gets from every loop into one and the same large group of loops, which can all be reached from each other by single errors, and together the loops of this group use every entry.

For rule 37 it matters how many stripes fit on the ring. The quiet loops of this rule consist of stripes of zeros and stripes of ones that change places at every
step, and a pair of stripes needs six cells. If there is room to spare, every error heals. If an error adds a pair for which there is no room, a pair vanishes again, at the latest when the disturbance has run around
the ring and met itself. From eight cells on, only if exactly one cell is missing for one more pair, or if the pairs fill the ring exactly, can an error run around for ever, and only then do the selected loops use the whole table.

Rule 45 looks irregular, and its loops can be very long. But all of them use the whole table, except for five very simple ones at most: the loop of the all-zero and the all-one pattern,
and, if the number of cells is a multiple of three, four patterns that repeat every three cells. A single error in one of these five leads to a loop
that uses the whole table, unless the number of cells is a power of two. For 4 and 8 cells it does not; for 16, 32 and 64 it does;
from 128 on this is open.

Rule 30, the best known of the irregular rules, behaves in the same way. Only a few very simple loops leave table entries unused: the all-zero pattern and patterns that
repeat every two, five or twelve cells. A single error in one of them leads to a loop that uses the whole table, unless the number of cells is three or five times
a power of two. Among these numbers 3, 5 and 6 are real exceptions; for 10, 12, 20, 24, 40 and 48 cells the noise selects loops that use the whole table all the same; from 80 on this is open.

This section is a summary without formulas. The statements, their ranges and their proofs are in the paper.

## What is computed

* **ε = 0:** for all 256 rules × 4096 initial states the orbit is followed until it closes;
  this gives the closure time τ, the set of neighbourhood codes seen, and the consistent class
  of rules (`zero_noise_per_state.csv.gz`, `zero_noise_per_rule.csv`).
* **ε > 0, stationary:** for every rule and every ε on a 17-point grid, the stationary law of the
  4096-state chain by a dense linear solve, verified by power iteration from three initial laws;
  the expected neighbourhood counts ν_c and the identifiability rate ρ = λ(ε)·min_c ν_c
  (`stationary_rates.csv`). The best noise level ε* per class by golden-section search
  (`epsilon_star.csv`).
* **ε > 0, finite horizon:** the exact evidence margin against the hardest alternative from every
  initial state for T ∈ {8,16,32,64} and six noise levels (`finite_horizon_per_rule.csv`,
  `finite_horizon_per_state.csv.gz`).
* **Boundary check:** three radius-2 generators scored by the radius-1 observer
  (`radius2_boundary.csv`, `radius2_zero_noise.csv`).
* **Affine rules:** bijectivity, GF(2) rank and the Walsh-basis check of uniform three-cell marginals
  for the 16 affine rules (`additive_rules.csv`).

## Reproduce

    ./reproduce.sh

About two hours on two CPU cores; `pdflatex` is needed for the PDF. Every number in the note
is a LaTeX macro written by `code/make_numbers.py` from the CSV files — nothing is typed by hand.

## Version 0.2: noise-selected cycles

<!-- v02:begin (generated by code/fw/make_report.py) -->
* `report.md` — exact small-noise orders: noise-selected cycles, k_c and k* for all 88 classes at n = 4..20; checked certificates for n = 12 and n = 4..14, none for n = 15..20; for n ≥ 8, 13 classes change side with n; verification and the comparison with v0.1
* `PREDICTIONS.md` — predictions sealed before the solver was written (first commit of the branch)
* `literature.md` — literature note with read/not-read status per source
* `note/note_v0.2.tex`, `note/note_v0.2.diff`, `note/numbers_v02.tex`, `note/table_classes_v02.tex` — v0.2 of the note, built as `note/note_v0.2.pdf` (v0.1 files unchanged)
* `code/fw/` — solver, verifiers, certificate checker, tests; `reproduce_v02.sh` regenerates the v0.2 data and report from scratch (run after `reproduce.sh`; `REUSE_CHECKPOINTS=1` resumes from the committed sweep checkpoint and the GTH caches instead)
* `VERIFICATION_v02.md`, `verify_v02/` — independent verification of v0.2 (own code, sealed sample, outputs, logs) and how each finding was handled
<!-- v02:end -->

## Version 0.3: ring-size study

Version 0.2 found 13 classes whose small-noise order k* changes side with the ring size n. Version 0.3
adds a study of why. The note itself is unchanged: `note/note_v0.2.pdf` is the current text.

* `report_ring_size.md` — the report. Mechanisms computed for n ≤ 22: in ten of the 13 classes the selected cycle at the switching sizes is a spatially periodic crystal that exists only when its period divides n, or the zero state, which cannot be left with one flip exactly when a single flip dies out on the ring; classes 37, 45 and 73 are not covered. Proved for all n by the independent verification: for rule 154, k* = 1 iff n is a power of two (n ≥ 3); for class 94, k* = 1 at every n ≥ 6 divisible by 3. The proofs are not peer reviewed; what is not proved is listed in the report
* `PREDICTIONS_ring_size.md` — predictions sealed before any new computation (first commit of the branch)
* `literature_ring_size.md` — literature review with read/not-read status per source
* `code/ring_size/`, `data/ring_size/` (with its own `MANIFEST.sha256`), `figures/ring_size/` — mechanism analysis, data and figures; `reproduce_ring_size.sh` regenerates them and the report
* `VERIFICATION_ring_size.md`, `verify_ring_size/` — independent verification (sealed blind sample, own solver, 31 findings, the two proofs) and how each finding was handled

## Version 0.4: the ring-size paper

Version 0.3 proved the dependence on the ring size for rule 154 and, in one direction, for class 94. Version 0.4
adds the proofs for rules 43 and 142, the other direction for rule 94, a partial result for rule 26, and a paper
that contains all of them. The paper is also archived as a record of its own, https://doi.org/10.5281/zenodo.24482169,
where it can be read without the repository. The note itself is unchanged: `note/note_v0.2.pdf` is the current text.

* `paper/ring_size_paper.pdf` — *Noise-selected cycles of elementary cellular automata and the arithmetic of the ring size* (32 pages in this version; the file is now version 3, see Version 0.7). k* = 1 iff n is a power of two for rule 154 (n ≥ 3); iff 4 divides n for rules 43 and 142 (n ≥ 4); for rule 94, k* = 1 if 3 divides n (n ≥ 6) and k* = 0 if not (n ≥ 5); for rule 26 on 2^k cells the zero state is the only selected cycle, k* is 1 or 2 for k ≥ 3 and 1 for odd k. Not peer reviewed
* `paper/` — source, bibliography, the scripts that write every number and both figures (`build.sh`), `test_paper.py`, `TRACE.md` (every statement mapped to its source), `REFEREE_NOTES.md`
* `proofs_43_142/`, `proofs_94_26/` — the proof documents with their scripts and outputs; `literature_addendum.md` — literature for rules 43, 142 and 154
* `VERIFICATION_43_142.md`, `VERIFICATION_94_26.md`, `VERIFICATION_paper.md` with `verify_43_142/`, `verify_94_26/`, `verify_paper/` — independent verification of each proof document and of the paper; the header of each report says how every finding was handled
* `reader_checks/` — the conclusions of the theorems recomputed on small rings with separate code

## Version 0.5: sources and corrections

No new mathematics. Version 0.5 contains version 2 of the ring-size paper.

* The corrections made after the verification of the paper were checked by a separate session
  (`VERIFICATION_corrections.md`). It found no false statement in a proof. It found one false clause and several
  inexact sentences in what the paper says about itself, and two sentences of the section "In plain words" above
  that are false when read literally; these are corrected.
* Young (1993), which the paper cited as not read, was read in full by a session (`literature_addendum.md`, update
  of 24 November 2026). Seven texts could not be obtained; the paper cites them after a source that was read, and
  it no longer says that Theorem 2.8 restates results of Samuelson and of Nöldeke and Samuelson, only that
  secondary descriptions say so.
* `paper/TRACE.md`, Part G, lists every change of version 2.

## Version 0.6: open boundaries

Everything before this version is computed on a ring. Version 0.6 adds a study of the same question on a row of n
cells whose two outer neighbours are held at 0 (null walls) and, more briefly, on a row with reflecting walls. The
note and the ring-size paper are unchanged.

In plain words: on the ring, the answer for some rules depends on the arithmetic of the ring size. With walls none
of those conditions survives unchanged. Two survive shifted by one. The period-3 pattern of rule 94 is selected
when 3 divides n + 1 (computed for rows of 8 to 20 cells, not proved), and the power-of-two effect of rule 90
appears exactly when n + 1 is a power of two (proved for every row of at least 4 cells). For the rules whose
selected patterns travel around the ring (43, 142, 35) the dependence on the size disappears: at every size
computed (4 to 16 cells) none of their cycles contains some neighbourhoods, so as the noise vanishes those entries
of the rule table are seen ever more rarely. The walls also create dependences on the size that the ring does not
have, for instance on n mod 3 (rules 37, 91, 75) or on the parity of n (rules 135, 137); these are computed for
rows up to 20 cells and not proved. Holding the walls at 1 instead of 0 is the same as exchanging 0 and 1 in the
rule, in its inputs and in its output.

* `report_boundaries.md` — the report. Under null walls only reflection remains a symmetry, so the 256 rules form 160 classes. Computed: all 160 classes for n = 4..16, the 12 classes that change side for n = 17..20, reflecting walls for n = 4..12, each compared with the ring. Proved for every row of at least 4 cells: the additive rules 60, 90 and 150 and their complements (rule 60: k* = 0; rule 90: k* ≥ 1 exactly when n + 1 is a power of two; rule 150: k* ≥ 1 only at n = 5). Every other statement is tagged as computed or observed
* `PREDICTIONS_boundaries.md` — predictions sealed before the first computation under walls (sha256 in the report); of the session's own 28 items 17 were correct, 5 partly correct and 6 wrong
* `literature_boundaries.md` — literature on elementary cellular automata with fixed boundaries; only sources read in that session
* `code/fw/*boundaries*.py` and the boundary option in `code/fw/fwlib.py` (the ring is the default and is guarded by `code/fw/test_boundaries.py`), `data/boundaries/` (with its own `MANIFEST.sha256`) — computation, data and certificates; Section 9 of the report lists the commands
* `VERIFICATION_boundaries.md`, `verify_boundaries/` — independent verification with own code: every proof it checked is correct, every number it recomputed agrees, 28 findings on the text around the results; its header says how each was handled
* `reader_checks/walls/` — a further recomputation with separate code (all records of the null and reflecting tables), described in `reader_checks/README.md`

The changes made to the report after the verification were not verified in turn.

## Version 0.7: version 3 of the ring-size paper, and Lean

Version 0.7 contains version 3 of the ring-size paper, the proof documents and computations for its new parts, and
Lean proofs of a part of it. The note is unchanged.

* `paper/ring_size_paper.pdf` (51 pages) — new since version 2 of the paper: k* for rule 94 at every n ≥ 3 (k* = 1 if 3 divides n or n = 4, and k* = 0 otherwise), with full proofs for three and four cells; k* for rule 26 at every n ≥ 3 (Section 5.2: k* = 2 if n is a power of 4; k* = 0 if n is not a power of two and lies in a union of residue classes, 2 mod 3, 2 and 11 mod 20, 37 mod 72 and further ones; k* = 1 otherwise), with full proofs; Section 6.3 with statements and outlines of proofs: rule 35 and the rules of its class (k* = 1 if 3 divides n, and k* = 0 otherwise, for every n ≥ 3), rule 122 (k* ≤ 1 for every n ≥ 3, and k* = 1 for every odd n), rules 73 and 109 (k* = 0 for every n ≥ 10), rules 37 and 91 (k* = 0 if n is 0 or 5 mod 6, and k* = 1 otherwise, for every n ≥ 11), rules 45, 75, 89 and 101 (k* = 0 for every n ≥ 4 that is not a power of two), rules 30, 86, 135 and 149 (k* = 0 for every n ≥ 4 that is neither 3 · 2^k nor 5 · 2^k), partial results for rule 22, and for rule 94 the number of cycles without 101 in the closed class; computed values up to 30 cells for the classes that are still open, listed in Section 6.2. `paper/TRACE.md`, Parts H to O, lists every change. Not peer reviewed
* `proofs_26_all/` — the proof document for Section 5.2 (rule 26), with scripts, tests and outputs; `VERIFICATION_26_all.md` with `verify_26_all/` — its verification by a separate session with own code; `SECOND_READING_26_all.md` with `second_reading_26_all/` — a second reading by a session of Claude Opus 5.6 with own code
* `proofs_73/` — the full proof for rule 73 in Section 6.3, with scripts, tests and outputs; `VERIFICATION_73.md` with `verify_73/` — its verification by a separate session with own code; `SECOND_READING_73.md` with `second_reading_73/` — a second reading by a session of Claude Opus 5.6 with own code
* `proofs_37/` — the full proof for rule 37 in Section 6.3, with scripts, tests and outputs; `VERIFICATION_37.md` with `verify_37/` — its verification by a separate session with own code; `SECOND_READING_37.md` with `second_reading_37/` — a second reading by a session of Claude Opus 5.6 with own code
* `proofs_45/` — the full proof for rule 45 in Section 6.3, with scripts, tests and outputs; `VERIFICATION_45.md` with `verify_45/` — its verification by a separate session with own code; `SECOND_READING_45.md` with `second_reading_45/` — a second reading by a session of Claude Opus 5.6 with own code
* `proofs_30/` — the full proof for rule 30 in Section 6.3, with scripts, tests and outputs; `VERIFICATION_30.md` with `verify_30/` — its verification by a separate session with own code; `SECOND_READING_30.md` with `second_reading_30/` — a second reading by a session of Claude Opus 5.6 with own code
* `proofs_open_35_22/`, `proofs_open_94_122/`, `proofs_open_c/` — the other full proofs for Section 6.3 and for rule 94 on three and four cells, with scripts and outputs; `VERIFICATION_open_35_22.md`, `VERIFICATION_open_94_122.md`, `VERIFICATION_open_c.md` with `verify_open_35_22/`, `verify_open_94_122/`, `verify_open_c/` — their verification by separate sessions with own code; `SECOND_READING_35.md`, `SECOND_READING_22.md`, `SECOND_READING_94_zero_8.md`, `SECOND_READING_open_c_94.md`, `SECOND_READING_122.md` with `second_reading_35/`, `second_reading_22/`, `second_reading_94_zero_8/`, `second_reading_open_c_94/`, `second_reading_122/` — second readings of the documents on classes 35 and 22 and on rules 94 and 122 by sessions of Claude Opus 5.6 with own code
* `lean/` — Lean 4 with Mathlib: the lemmas of Section 2 and Theorem 2.8, all results for rule 154 (Section 3.1) and all numbered statements for rules 43 and 142 (Section 3.2) of the paper, some of them in a weaker or a different form (`lean/README.md` lists every difference). Not formalized: the link from k* to the noisy chain (Proposition 2.1), rules 94 and 26, Section 6.3, and every computed value. `VERIFICATION_lean_theorem_a.md`, `VERIFICATION_lean_rule154.md`, `VERIFICATION_lean_rule154_full.md`, `VERIFICATION_lean_43_142.md` — the Lean statements compared with the paper by separate sessions
* `VERIFICATION_paper_update.md` — reading of the first form of Section 6.3 (14 December 2026); `VERIFICATION_paper_v3.md` — check of version 3 of the paper
* `SECOND_READING_paper_94.md` with `second_reading_paper_94/`, `SECOND_READING_paper_26_even.md` with `second_reading_paper_26_even/` — second readings, by sessions of Claude Opus 5.6 with own code, of two parts of the paper that are proved in its own text and are not formalized in Lean: Section 3.3 with Appendix A (rule 94), and Section 5.1 with its part of Appendix B, Lemmas B.1 to B.7 (rule 26 on even rings); `SECOND_READING_paper_26_all.md` with `second_reading_paper_26_all/`, `SECOND_READING_paper_rest.md` with `second_reading_paper_rest/` — second readings, in the words of the paper, of further parts, most of which had been read a second time in the documents: Section 5.2 with the rest of Appendix B (rule 26 for every ring size); Propositions 3.45 and 3.46 with Corollary 3.47, Section 6.2 and the statements and outlines of Section 6.3; `SECOND_READINGS_CHECK_paper.md` with `second_readings_check_paper/` — the readings of the changes: its first part of those after the readings of Sections 3.3 and 5.1, its second part of those after the last two readings

## After version 0.7: three documents of 23 December 2026

These documents are not part of version 0.7, and the paper does not use them. Claude wrote them in the night of 22 to
23 December 2026, on three cases that Section 6.2 of the paper leaves open or does not treat. Each was then verified by
a separate session with programs of its own and read a second time by a session of Claude Opus 5.6. The session that
had written the document worked the findings in, a further session of Claude Opus 5.6 read these changes, and its
points were worked in as well. No reading found an error in a numbered statement or a gap in a proof; the readings
found a wrong row in a summary table (rule 22), a title that was false as worded (rule 122), and statuses, lists of
what a statement rests on, and wording to correct. What was changed after the last reading is listed in the last
section of each document and was read by no separate session.

* `proofs_18_146/` — rules 18 and 146, and their complements 183 and 182: k* is proved for every ring of at least four cells. `VERIFICATION_18_146.md` with `verify_18_146/`; `SECOND_READING_18_146.md` with `second_reading_18_146/`, and in it `check_of_changes/`, the reading of the changes
* `proofs_22_all/` — rule 22: partial results, proved, some of them with a finite search or computation by a program (Theorem 5, Lemma II). What stays open is in its Section 11; among it: the statement R(n) from 40 cells on, k* at the ring sizes from 40 cells on at which the orbit of a single one reaches the zero state, and at which ring sizes of the form 4q + 1 that orbit reaches it. `VERIFICATION_22_all.md` with `verify_22_all/`; `SECOND_READING_22_all.md` with `second_reading_22_all/`, and in it `check_of_changes/`
* `proofs_122_even/` — rule 122 on even rings: partial results, proved, and computations up to 66 cells. Open: at which even ring sizes k* = 0; the document states a conjecture. `VERIFICATION_122_even.md` with `verify_122_even/`; `SECOND_READING_122_even.md` with `second_reading_122_even/`, and in it `check_of_changes/`

The sentences of the paper on these cases (Section 6.2: the bracket on the classes of rules 18 and 146, and the items
"Class 22" and "Class 122") are unchanged. They say what was known before these documents.

## After version 0.7: one measuring cell, and the centre column of rule 30

Two folders written before version 0.7, between 23 November and 1 December 2026, and added on 28 December. They are not
part of that version, and neither the note nor the paper uses them. Each has a README with the statement, what is proved,
what is computed and what was checked.

* `anchored_cell/` — which rules can be told apart by someone who sees only one cell and may choose the start
* `rule30_islands/` — four bits of the centre column of rule 30 fix its right neighbour while the column consists of the
  words 11, 1011, 10011 and 11011 with at least nine zeros after each; so such a tail is never periodic

## Conventions

States are integers 0..4095, bit i is cell i (indices mod 12). A rule is its Wolfram number:
the successor of cell i is bit 4·x_{i−1}+2·x_i+x_{i+1} of the rule. Noise: X_{t+1} = F(X_t) XOR Z_t
with Z_t i.i.d. Bernoulli(ε) per cell. Natural logarithms throughout (rates in nats per step).

## Statement on the use of AI

Definitions, code, computation, figures and text were produced by Claude (Anthropic) in
sessions directed by Frank Peterlein on 4 and 15 October 2026. A separate Claude session that had
not seen the work recomputed samples of every quantity from the definitions, checked every number
in the text against the data files and read the proofs; its report is `VERIFICATION.md`, and its
findings were corrected before release. The author selected the question, set the scope, and is
responsible for the content.

Versions 0.2 (8 and 9 November 2026) and 0.3 (13 to 15 November 2026) were produced in the same way,
each with its own independent verification session (`VERIFICATION_v02.md`, `VERIFICATION_ring_size.md`).
For version 0.3 the verification session also proved the two statements that hold for all n; its proofs
were read a second time, with separate code, in a further Claude session.

Version 0.4 (17 to 23 November 2026) was produced in the same way: the proofs and the paper in sessions directed
by the author, each proof document and then the paper verified by a separate session that had not seen the work.
Claude, in the conversation in which the sessions were planned, read the proof documents and the paper, recomputed
the conclusions on small rings (`reader_checks/`) and worked the findings of the verifications into the texts; the
corrections made after the last verification were not verified in turn. The paper has its own statement with the
detail.

Version 0.5 (24 November 2026): one separate session checked those corrections, another read sources; Claude, in
the conversation named above, worked the findings of both into the paper and this file. These last changes were
not checked again.

Version 0.6 (24 and 25 November 2026) was produced in the same way: the study of open boundaries in one session,
its verification in a separate session that had not seen the work. Claude, in the conversation named above, had
written the task, recomputed the tables with separate code (`reader_checks/walls/`), applied the patches of the
session as commits and worked the findings of the verification into the report; that last pass was not verified.

Version 0.7 (25 November to 23 December 2026) was produced in the same way: the proof documents of 8 and 15 December
in three sessions and the text of version 3 of the paper in two further ones, each checked by a separate session that
had not written it. The proof documents for rule 26 (21 and 22 December) and rules 73, 37, 45 and 30 (22 December), Section 5.2 of the paper and its paragraphs on rules 73, 37, 45 and 30 were
written by Claude in the conversation named above and checked by separate sessions that had not written them. On 23 December each of these five proof documents was read a second time, with own code, by a
session of Claude Opus 5.6 (`SECOND_READING_*.md`); none of the five found a wrong statement in a theorem, proposition or lemma, or a gap in a proof; their eight minor findings, one of them a sentence of the paper that was false as written, are worked in. On the same day five further such sessions read a second time six of the documents
of 8 and 15 December, on classes 35 and 22 and on rules 94 and 122. Of their 22 findings one is a wrong sentence in a corollary of an earlier document that nothing else uses, one a line that was missing in a
proof, and one an ambiguous wording that the paper shared (Proposition 6.4(iii)); the others concern remarks, summaries, references, entries that later documents had overtaken, and the record of tests and checks. They are worked in or
handled as the heads of the reports say. A separate session then read all these changes (`SECOND_READINGS_CHECK.md`). Two further sessions of Claude Opus 5.6 read a second time two parts of the paper that are proved in its own text and are not formalized in Lean, Section 3.3 with Appendix A and Section 5.1 with its part of Appendix B (`SECOND_READING_paper_94.md`, `SECOND_READING_paper_26_even.md`): no false statement and no gap in a proof; their six findings, on wording and on two steps of a proof that were left to the reader, are worked in, and a separate session read these changes (`SECOND_READINGS_CHECK_paper.md`). Last, two such sessions read further parts of the paper in its own words, most of which had been read a second time in the documents: Section 5.2 with the rest of Appendix B, and Propositions 3.45 and 3.46, Corollary 3.47, Section 6.2 and the statements and outlines of Section 6.3 (`SECOND_READING_paper_26_all.md`, `SECOND_READING_paper_rest.md`): no false statement and no gap in a proof; their three minor findings are worked in, one of them in part, and a further session read these changes (second part of `SECOND_READINGS_CHECK_paper.md`). The Lean files were written by two sessions and by Claude in the conversation named above;
separate sessions compared their statements with the paper (four reports). The paper has its own statement with the detail.

The folders `anchored_cell/` and `rule30_islands/` were produced by Codex (OpenAI) in sessions directed by the author between
23 November and 1 December 2026. On 28 December Claude recomputed their numbers with separate code, compiled the Lean
proofs, read the Lean statements against the texts, and wrote the English README files after the German originals.
