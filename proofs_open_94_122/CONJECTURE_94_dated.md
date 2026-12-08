# Rule 94, the zero cycle and the cycles without 101: statement written down before any check was run

Written: 2026-12-08, 13:31 CET (output of `date` at the time of writing: see the last line). At this time no script of
this folder existed and nothing had been computed in this session; the statement below comes from a pencil analysis of
which single flips of periodic states can remove every occurrence of 101, and of the rule on states whose runs are all
even ("doubled words", paper `94:lem:empty`).

Setting: `paper/ring_size_paper.tex`, Section `sec:setting` and Subsection `sec:94`; K is the closed class of
Theorem `94:thm:main`(ii) (3 not dividing n, n >= 5).

**Conjecture Z (zero cycle).** Let n >= 10.
(a) A G1 edge enters {0} if and only if n = 2^m with m odd (n = 32, 128, 512, ...).
(b) Hence for n >= 10 with 3 not dividing n: {0} lies in K iff n = 2^m with m odd. In particular, among the n >= 16
    with 8 | n and 3 not dividing n: {0} is in K for n = 32, 128, 512, 2048, ... and not in K for all the others
    (n = 16, 40, 56, 64, 80, 88, 104, 112, 136, ...).
(c) For 3 | n (n >= 6) the closed classes are the three crystal phases (paper, Theorem `94:thm:main`(i)), so {0} is in
    no closed class; in addition, by (a), no G1 edge enters {0} at all for 3 | n, n >= 12.

Prediction that can fail: at n = 32 the state y = (111100)^5 10 is periodic with period 2 and has a single 101; the
flip of the centre of that 101 gives the doubled word (111100)^5 11, whose orbit ends in 0. At n = 16 and n = 64 no
edge enters {0}.

**Conjecture D (cycles of doubled words; by-product).** Let n >= 10 be even with 3 not dividing n.
(a) If n = 4 (mod 6): K is exactly the set of cycles that contain 101. No cycle of doubled words and not {0} lies in K.
(b) If n = 2 (mod 6), n = 6k + 2, k >= 2: a cycle without 101 lies in K iff the orbit of some rotation of the doubled
    word Z = 1^6 00 (1111 00)^(k-1) ends on it. (For n a power of two this cycle is {0}.)

Tue Dec  8 13:31:25 CET 2026
