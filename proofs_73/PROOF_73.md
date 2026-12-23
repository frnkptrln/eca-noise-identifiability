# Rule 73: k* = 0 on every ring of at least ten cells

Written on 22 December 2026 by Claude. Branch `rule-73`. Checked line by line by a separate session that had not written it: `VERIFICATION_73.md`; how its findings were handled is in Section 11.

Starting point: Section 6.2 of `paper/ring_size_paper.tex`, "Class 73": k* >= 1 at n = 9, k* = 0 at the other n from 8 to 30 (computed), and the conjecture that k* = 0 for every n >= 10.
This document proves the conjecture.

Status words: **PROVED** (by hand, no computation is used), **COMPUTED** (range stated).

## 0. Result in brief

**Theorem 1. PROVED** (given Lemmas 2.2, 2.3 and Theorem 2.8 of the paper). For rule 73 and every n >= 10 the one-flip graph G1 has exactly one closed class K, and every code occurs in a state of a
cycle of K. So the noise-selected cycles are the cycles of K, k_v = 0 for every code v, and k* = 0.

The same holds for rule 109, the complement of rule 73: x -> x + **1** takes one rule to the other, keeps all Hamming distances and so all resistances, and takes a code to its complement. Rule 73 is its own mirror image. For n <= 9 the values are computed only: k* = 0 at n = 5, 7, 8 and k* >= 1 at n = 3, 4, 6, 9
(`out/rule73.txt`; for n = 9 also `proofs_open_c/` and `verify_open_c/`).

| # | statement | status |
|---|---|---|
| (1) to (4) | what one step does to a run; two neighbouring ones between zeros, a *wall*, stay for ever | **PROVED** |
| Lemma 2 | from a cycle other than {**0**, **1**} that has no wall, or more than three cells between a wall and the next one (which may be the same wall), one flip leads to a cycle with more walls | **PROVED** |
| Lemma 3 | five moves by which one flip or two rearrange close walls | **PROVED** |
| Lemma 4 | with these moves all cycles with close walls lead to the same ones, for n >= 10 | **PROVED** |
| Proposition 5 | the cycle {**0**, **1**} has an edge to another cycle, for every n >= 7 | **PROVED** |

The first four are short. Proposition 5 is the longer part: {**0**, **1**} has no wall, and it can be left only through the orbit of a single deviating cell.

Known are, for this rule on the line, from Wolfram's *A New Kind of Science* (p. 699, the note "Rule 73" on p. 885, the note "Density oscillations in rule 73" on p. 954; read on the web pages of the book on 22 December 2026): every block of an even number of ones leads to a structure that stays fixed for ever; from random states independent regions arise, many of them with period 3, whose borders come from such blocks; and from a single one only blocks of odd width arise. What is used here is proved below.

## 1. Setting and what is used

Ring Z/nZ with n >= 3, states x in {0,1}^n, written from left to right in the order of the cells. Rule 73 has f = 1 exactly on the codes 000, 011, 110; (F x)_i = f(x_(i-1), x_i, x_(i+1)). e_j is the state with
a single one at the cell j, sums mod 2, **0** and **1** are the uniform states. Everything is invariant under rotation and reflection. A *path* is a directed path in G1.

Used from the paper, with its labels and numbers: Lemma `lem:kzero` [2.2] (k_v = 0 iff a selected cycle contains v), Lemma `lem:edge` [2.3] (for two different cycles, G1 has an edge C -> C' iff there are a state x of C and a cell j such
that the orbit of x + e_j ends on C'), Theorem `thm:A` [2.8] (if G1 has exactly one closed class, the selected cycles are its cycles).

## 2. Runs and walls

F **0** = **1** and F **1** = **0**; {**0**, **1**} is the *uniform cycle*. In a state that is not uniform, a *run* is a maximal set of consecutive cells with the same symbol. Let x be such a state. In F x

    (1a) the first and the last cell of a run of zeros carry 0, and its inner cells carry 1;
    (1b) a run of ones of length 1 carries 0; of a longer run of ones the first and the last cell carry 1, and its inner cells carry 0.

For the first zero of a run the code is 100 or 101, for the last one 001 or 101, for an inner one 000; for an isolated one 010, for the first and the last one of a longer run 011 and 110, for an inner one 111. Consequences:

(2) F x is not **1**, as x has a run of zeros. So an orbit that starts at a state that is not uniform and ends on the uniform cycle reaches it at **0**.

(3) The inner cells of a run of length k >= 3 form a run of length k - 2 of the other symbol in F x, because the first and the last cell of the run keep their symbol.

(4) A *wall* of x is a run of exactly two ones. A wall of x is a wall of F x, on the same cells: its two cells keep the one, and the cells next to it are the last cell of a run of zeros and the first cell of one, so they keep the zero.
So the walls along an orbit can only become more, all states of a cycle have the same walls, and a state with a wall is not on an orbit that ends on the uniform cycle.

Consider the cells between two walls. The first and the last of them carry 0 at all times, and the two neighbours of each other one are among them. So these cells develop without influence from outside. For a word z that begins and ends
with 0 let G z be the next word: the first and the last letter stay 0, the others follow the rule. If x has walls, a *window* of x is the set of the cells between two consecutive walls (of all cells outside the wall if there is only one).

## 3. More walls

**Lemma 2. PROVED.** Let C be a cycle other than the uniform one that has no wall or has a window of length at least 4. Then G1 has an edge from C to a cycle with more walls.

*Proof.* Suppose that some state x of C has

    (i) a run of at least three ones, or
    (ii) an isolated one that has at least two zeros on one side.

In case (i) flip the third one of the run: its first two ones become a wall. In case (ii) flip the zero next to the one, on the side with at least two zeros: the one and its new neighbour become a wall. In both cases no run of exactly
two ones is touched: in (i) a one of a longer run becomes a zero, in (ii) the zero that becomes a one has the isolated one on one side and a zero on the other. So the new state has all walls of x and at least one more, and the cycle
on which its orbit ends has more walls than C (4). This is an edge.

Suppose now that no state of C has (i) or (ii). Then in each state of C every run of ones is a wall, or an isolated one with exactly one zero on each side. If C has no wall, its states are alternating, and F maps an alternating state to **0**
(1), so C is the uniform cycle, which is excluded. So C has a window of length L >= 4. If a state of C has an isolated one in this window, the run of zeros on each side of it has length 1 and ends at another isolated one
or at the wall; so the window reads 0 1 0 1 ... 1 0, and one step later it reads 0 0 ... 0 (1). If there is no one in the window, it reads 0 0 ... 0 at once. One step after that it has a run of L - 2 ones (3). If L = 4, this is a
new wall, although the walls of C are constant (4). If L >= 5, it is (i). Both are excluded. []

Call a cycle *tight* if it has a wall and all its windows have length at most 3. A window of length 1 or 2 reads 0 or 00 at all times, and one of length 3 changes between 000 and 010. The number of walls is at most n/3. So by Lemma 2

(5) every cycle other than the uniform one is tight or has a path to a tight cycle.

## 4. Moves of close walls

A tight cycle has a cyclic word (L_1, ..., L_w) of window lengths 1, 2, 3, and n is the sum of the numbers L_i + 2. Its states are determined by the walls and, for each window of length 3, by the symbol of its middle cell at one time.

**Lemma 3. PROVED.** Take a tight cycle, two walls of it (or one wall twice, once around the ring), and between them two or three consecutive windows with the one or two walls that separate them. Then there is a path to a tight cycle
in which these windows are replaced as follows, while all other walls stay where they are and all other windows keep their lengths:

    (a) (1,2) -> (2,1)   and   (2,1) -> (1,2);
    (b) (1,3) -> (3,1)   and   (3,1) -> (1,3);
    (c) (2,2) -> (3,1);
    (d) (2,3) -> (1,1,1),   (3,2) -> (1,1,1),   (1,1,1) -> (2,3)   and   (1,1,1) -> (3,2);
    (e) (3,3) -> (1,1,2).

*Proof.* Let z be the word of the cells between the two walls. None of the flips below changes the first or the last letter of z, so the two walls remain, the cells between them follow G, and all others continue as before (Section 2). After the flip the state is periodic as soon as the word between the two walls is periodic under G. So it suffices to give, for these
words, the flips and what follows. In a tight cycle every window of length 3 reads 000 at some time; where a flip needs this, we make it then. "z, j" means that the j-th cell of z is flipped.

| | z, j | G-orbit after the flip | ends on |
|---|---|---|---|
| (a) | 01100, 2 | 00100, 00000 | {00000, 01110, 01010} |
| | 01110, 2 | 00110 | windows (2,1) |
| (b) | 000110, 3 | 001110, 001010, 000000 | {000000, 011110, 010010} |
| | 011110, 4 | 011010 | windows (1,3) |
| (c) | 001100, 3 | 000100, 010000, 000110 | windows (3,1) |
| (d) | 0110110, 4 | 0111110, 0100010 | {0001000, 0100010} |
| | 0001100, 5 | 0001000 | {0001000, 0100010} |
| | 0001000, 5 | 0001100 | windows (3,2) |
| | 0100010, 3 | 0110010, 0110000, 0110110 | windows (1,1,1) |
| (e) | 00011000, 4 | 00001000, 01100010 | {01100010, 01101000} |
| | 01101000, 6 | 01101100 | windows (1,1,2) |

The two directions of (a) and of (b), and the moves (2,3) -> (1,1,1) and (1,1,1) -> (2,3) of (d), follow by reflection. In (e) the two windows of length 3 may read 000 at different times. Then the word reads 01011000 and 00011010 in turn. We take a
time with 00011010 and flip the fourth cell: 00001010, 01100000, 01101110, 01101010, and again 01100000. At a time with 01101110 we flip the seventh cell, and the word is 01101100: windows (1,1,2). []

## 5. All tight cycles lead to the same ones

Let n >= 10. A *T-cycle* is a tight cycle with at most one window whose length is not 1. Its word is (1, ..., 1) if n = 3q, with q windows; (2, 1, ..., 1) if n = 3q + 1; (3, 1, ..., 1) if n = 3q + 2, with q windows each. T-cycles
exist for every such n, and a T-cycle is determined by its walls.

**Lemma 4. PROVED.** Let n >= 10. (a) Every tight cycle is a T-cycle or has a path to one. (b) For any two T-cycles there is a path from the first to the second.

*Proof.* (a) A tight cycle has at least two walls, as each window with the wall after it has at most 5 cells. Suppose that at least two windows have a length other than 1. Take two of them with only windows of length 1 between them, or none. With (a) and (b) of Lemma 3 we move one of them past
these windows of length 1 until the two are neighbours. Then (c), (d) or (e) applies: (2,2) -> (3,1), (2,3) or (3,2) -> (1,1,1), (3,3) -> (1,1,2). Each of these lowers the number of windows whose length is not 1. After finitely many steps at most one is left.

(b) *n = 3q + 1 or 3q + 2.* Then q >= 3, and a T-cycle is given by the place of its window of length 2 or 3. Moving this window past the window of length 1 on its right (Lemma 3(a), (b)) shifts its place by 3 cells: 00 11 0 becomes 0 11 00, and
000 11 0 becomes 0 11 000. As 3 and n have no common divisor, every place is reached from every other.

*n = 3q.* Then q >= 4, and there are three T-cycles, according to the residue mod 3 of the cells that carry 0. Take one with zeros at the multiples of 3. By Lemma 3(d) the windows {0}, {3}, {6} can be replaced by {0,1,2}, {5,6}. Now the
window of length 2 is moved to the right past the q - 3 >= 1 windows of length 1 {9}, ..., {n - 3}, by Lemma 3(a). The first of these moves leaves the window {5} of length 1 behind. After the last one the window of length 2 is the left
neighbour of {0,1,2}, and by Lemma 3(d) the two are replaced by three windows of length 1. The result is a T-cycle with a zero at the cell 5, so its zeros are the cells that are 2 mod 3. By rotation there is
a path from the T-cycle with the residue r to that with the residue r + 2, for every r, and so from each to each. []

## 6. The uniform cycle

**Proposition 5. PROVED.** For every n >= 7, G1 has an edge from the uniform cycle to another cycle.

By Lemma `lem:edge` [2.3] this says: the orbit of e_0 or the orbit of **1** + e_0 does not end on the uniform cycle.

### 6.1 Odd n

Let n >= 5 be odd. The state e_0 has a run of n - 1 zeros and **1** + e_0 one of n - 1 ones. By (3) the orbit has at the time t a run of length n - 1 - 2t, as long as this number is positive, with zeros and ones in turn. At the time t = (n - 5)/2 its length is
4. It is a run of zeros for e_0 if t is even, and for **1** + e_0 if t is odd. We take e_0 if n = 1 (mod 4) and **1** + e_0 if n = 3 (mod 4). Then one step later there is a run of exactly two ones, a wall, and by (4) the orbit does not
end on the uniform cycle.

### 6.2 n divisible by 8

Let n = 8K. We number the cells by i with |i| <= 4K, where 4K and -4K are the same cell, and put x(t) = F^t(**1** + e_0). Let H_a(r), for a mod 4 and r mod 3, be given by

| a | H_a(0) | H_a(1) | H_a(2) |
|---|---|---|---|
| 0 | 1 | 0 | 0 |
| 1 | 1 | 0 | 1 |
| 2 | 0 | 0 | 0 |
| 3 | 0 | 1 | 1 |

A look at the table shows, for all a and r,

    (6)  H_a(r + 1) = f(H_(a-1)(r + 1), H_a(r), H_(a+1)(r - 1))   and   H_0(r + 1) = f(H_1(r - 1), H_0(r), H_1(r - 1)).

**Lemma 6. PROVED.** For 0 <= t <= 4K - 3 the cell i carries in x(t), with r = t - |i|:

    1 if t is even and 0 if t is odd, for r < 0;     0 if t is even and 1 if t is odd, for r = 0;     0 for r = 1;     H_|i|(r) for r >= 2.

*Proof.* For t = 0 this is **1** + e_0. Let it hold for t <= 4K - 4. By symmetry we take 0 <= i <= 4K, and look at the cell i at the time t + 1, with r' = t + 1 - i. The neighbours of the cell 0 are 1 and -1 and carry the same symbol, and so do
those of the cell 4K.

* r' < 0. The cell and its neighbours have |.| > t and carry the same symbol; it changes.
* r' = 0, i = t + 1. The code is 011 if t is even and 100 if t is odd. So the new symbol is 1 or 0, as stated for t + 1.
* r' = 1, i = t. For t >= 1 the code is 001 if t is even and 010 if t is odd; for t = 0 it is 101. So the new symbol is 0.
* r' = 2, i = t - 1 >= 0. The cell carries 0, and the right neighbour 1 if t is odd and 0 if t is even. If t is odd, i is even and the new symbol is 0 = H_i(2). If t is even, i is odd, the left neighbour carries H_(i-1)(2) = 0, as i - 1 is even, the code is 000, and the new
  symbol is 1 = H_i(2).
* r' >= 3. The cell carries H_i(r' - 1), its left neighbour H_(i-1)(r') (for i = 0 see below), and its right neighbour H_(i+1)(r' - 2) if r' >= 4. In this case (6) gives the claim. If r' = 3, the right neighbour carries 0, and this is H_(i+1)(1) unless i = 2 (mod 4). If i = 2 (mod 4),
  the code is H_1(0) H_2(2) 0 = 100, and the new symbol is 0 = H_2(0). For i = 0 both neighbours carry H_1(r' - 2), also for r' = 3, as H_1(1) = 0, and the second formula of (6) gives the claim. []

At the time t_0 = 4K - 3 the cells with |i| <= 4K - 2 carry H_|i|(t_0 - |i|): for |i| <= 4K - 5 by the lemma; for |i| = 4K - 4, 4K - 3, 4K - 2 the lemma gives 0, 1, 0, and these are H_0(1), H_1(0) and H_2(-1). The three cells 4K - 1, 4K, -(4K - 1) carry 0. *From this time on the state has period
3.* We show by induction on s >= 0: at the time t_0 + s the cells with |i| <= 4K - 2 carry H_|i|(t_0 + s - |i|), and the three other cells carry 000, 111, 101 for s = 0, 1, 2 (mod 3). For |i| <= 4K - 3 the step is (6). The cell 4K - 2 carries 0; its neighbour 4K - 3 carries H_1(s), that is 1, 0, 1, and
its neighbour 4K - 1 carries 0, 1, 1, for s = 0, 1, 2; the codes 100, 001, 101 give 0. The three cells lie between two zeros that stay, and 000 -> 111 -> 101 -> 000. So x(t_0) lies on a cycle whose period divides 3. It is not uniform, as the cell 4K - 3 carries 1 and the cell 4K - 2 carries 0.
So the orbit of **1** + e_0 does not end on the uniform cycle.

### 6.3 Odd states and gap words

From here on n = 2N is even. An *odd state* is a state that is not uniform and in which all runs have odd length. The states e_0 and **1** + e_0 are odd states.

In an odd state, a run of ones that begins at the cell i ends at a cell of the parity of i, and the next one begins at a cell of the same parity. So all runs of ones begin and end on cells of one parity, the *base class* of the state, and all runs of zeros begin and
end on cells of the other class. We number the cells of the base class p_0, ..., p_(N-1) and let q_j be the cell between p_j and p_(j+1), indices mod N. With u_j = x(p_j) and v_j = x(q_j) this says

    (7)  v_j = 1 only if u_j = u_(j+1) = 1.

Conversely, a state that is not uniform and satisfies (7) is an odd state with this base class.

    (8)  (F x)(p_j) = 1 iff u_j = 0 or v_(j-1) != v_j;     (F x)(q_j) = 1 iff u_j = u_(j+1) = 0.

If u_j = 0, the code at p_j is 000 by (7); if u_j = 1, it is 010, 111, 011 or 110. If v_j = 1, the code at q_j is 111; if v_j = 0, it is u_j 0 u_(j+1), and f = 1 only for 000. This proves (8). If (F x)(q_j) = 1, then (F x)(p_j) = (F x)(p_(j+1)) = 1 by (8), so F x satisfies (7). By (2), F x is not **1**. So
F x is an odd state with the same base class, or **0**. It is **0** iff all u_j are 1 and all v_j are equal, that is, as x is not **1**, iff x is alternating.

*Gap words.* The *marks* of an odd state are the indices j with u_j = 1; there is at least one. The distances from each mark to the next are the *gaps*; they sum to N. A gap of length 1, from j to j + 1, is *joined* if v_j = 1 and *split* if v_j = 0. In a longer gap all v_j are 0 by (7).
We write the cyclic sequence of the gaps with J for a joined gap and the length for the others, so that 1 means a split gap. An odd state is determined by its base class, one mark and the word read from this mark on. For example, the word (J 2) at N = 3 is a run of three ones followed by three zeros.

*Preimages.* Let y be an odd state. If F x = y for an odd state x, both have the same base class.

**Lemma 7. PROVED.** The odd states x with F x = y correspond one-to-one to the functions s from the gaps of y to {0, 1} with

    (R1) s is not 1 on two consecutive gaps (if y has a single gap, s = 0);
    (R2) on a joined gap, on the gap before it and on the gap after it, s = 0;
    (R3) for each split gap of length 1, s = 1 on it, on the gap before it or on the gap after it.

Call a mark of y *empty* if s = 0 on the gap before it and on the gap after it. Then x is given by: v_j = s(g) for each q_j in the gap g, u_j = 0 at the empty marks of y, and u_j = 1 at all other j.

*Proof.* Let F x = y, with u, v belonging to x. If j is not a mark of y, then u_j = 1 and v_(j-1) = v_j by (8). So v is constant on each gap g of y; let s(g) be its value. If j is a mark, then u_j = 0, and v_(j-1) = v_j = 0 by (7), or u_j = 1 and v_(j-1) != v_j. So (R1) holds, u_j = 0
exactly at the empty marks, and x is as stated. By (8), y(q_j) = 1 iff j and j + 1 are both empty marks. So a gap of length 1 is joined iff both its marks are empty. This is (R2) for the joined ones and (R3) for the split ones.
Conversely, let s satisfy (R1) to (R3) and define u, v as stated. If v_j = 1, then j and j + 1 are not empty marks, so u_j = u_(j+1) = 1, and (7) holds. x is not **1** by (R1). If x were **0**, all j would be empty marks, by (R3) all gaps of y would be joined, and y would be **1**. So x is an
odd state. By (8), F x is 0 at the p_j that are not marks, and 1 at the marks: at an empty one u_j = 0, at another one v changes by (R1). And (F x)(q_j) = 1 iff j and j + 1 are both empty, which by (R2) and (R3) is the case iff q_j lies in a joined gap. So F x = y. []

The word of x: a gap of y with s = 1 becomes a sequence of joined gaps, one for each unit step. A gap of y with s = 0 consists of unit steps that are split gaps of x, except that an empty mark of y is no mark of x, so that the steps before and after it belong to one longer gap.

(9) *A split gap 1 of y between two joined gaps, and two consecutive split gaps J 1 1 J, exclude an odd preimage.* By (R2) s = 0 on them and on their neighbours, against (R3). More generally, a split gap 1 with a joined gap on one side needs s = 1 on the gap on its other side.

*Depth.* The depth of an odd state x is the least d >= 1 with F^d x = **0**, if there is one. By (2) the orbit of x ends on the uniform cycle iff x has a depth. Let D_d be the set of the odd states of depth d. D_1 is the set of the alternating states, with the word (1, ..., 1), N split gaps. D_(d+1) is the set of the odd
preimages of the states of D_d.

(10) *If e_0 has a depth, it is at least N.* By (3) the orbit of e_0 has at the time t <= N - 1 a run of length n - 1 - 2t, so it does not reach an alternating state before the time N - 1.

### 6.4 The first six steps back

**Lemma 8. PROVED.** Let n = 2N.
(a) If 3 does not divide N, D_3 is empty. If N = 3M, the states of D_3 have the word (3, ..., 3), M gaps.
(b) If N = 3M and M is odd, D_6 is empty. If N = 3M and M is even, the states of D_6 have one of the words (2 4 2 4 ... 2 4) and (1 1 1 3 ... 1 1 1 3), with M/2 periods.

*Proof.* (a) *D_2.* All gaps of a state of D_1 are split gaps of length 1. By (R1) and (R3) s has no two consecutive ones and no three consecutive zeros. So the ones of s are separated by one or two zeros. A one becomes J. A single zero between two ones becomes a split gap 1, as both its marks are not empty. Of two consecutive
zeros the mark between them is empty, and they become a gap 2. So the words of D_2 are J g_1 J g_2 ... J g_m with g_i in {1, 2}. *D_3.* Every gap of such a word is joined or next to a joined gap. So s = 0 everywhere, and by (R3) no g_i is 1. So a state of D_2 with an odd preimage has the word (J 2 J 2 ... J 2), and N = 3M. All its marks
are empty, and the marks of x are the inner points of the gaps 2: the word is (3, ..., 3).

(b) *D_4.* Let y be in D_3. Only (R1) restricts s; let c_1, ..., c_M be its values on the gaps 3. A gap with c = 1 becomes J J J. If c = 0 on all gaps, all marks are empty and the word of x is (1 2 1 2 ... 1 2). Otherwise between two consecutive ones of c there are k >= 1 zeros, and between the
corresponding J J J the word of x reads

    (11)  1 1 (2 1)^(k-1) 1,

because each gap 3 consists of three unit steps, and the mark between two of these gaps is empty.

*D_5 and D_6.* Let x in D_4, x' in D_5 with F x' = x, and suppose that x' has an odd preimage.

*First case: c = 0 on all gaps.* The word of x is (1 2 ... 1 2). For a gap 1 let (l, m, r) be the values of s on the gap 2 before it, on it and on the gap 2 after it. By (R1) and (R3) this is (0,1,0), (1,0,0), (0,0,1) or (1,0,1). In x' a gap 2 with s = 1 becomes J J, and a gap 2 with s = 0 has one inner point, which is a mark of
x'. Between these pieces x' reads: for (1,0,1) J J 1 J J; for (0,1,0) mark 1 J 1 mark; for (1,0,0) J J 2 mark; for (0,0,1) mark 2 J J. By (9), (1,0,1) does not occur. Suppose (0,1,0) occurs. The first gap 1 of "1 J 1" needs by (9) the value 1 on the gap before it. This is the last gap of the piece before, whose triple
ends with 0, that is (0,1,0) or (1,0,0); so it is the gap 1 or 2 after a J, and has the value 0 by (R2). So (0,1,0) does not occur either. Then (1,0,0) and (0,0,1) follow each other in turn, M is even, and x' has the word (J J 2 2 ... J J 2 2).

*Second case: c is not 0 on all gaps.* Consider a part (11) between two J J J, and the function s on the gaps of x. By (R2) s = 0 on the J and on the first and the last gap of (11). So by (R3) s = 1 on the second gap of (11), which becomes J in x', and by (R1) s = 0 on the third.
Let k >= 2. Then the third gap of (11) is the first gap 2; let r be its inner point. In x' the mark r follows on this J after a split gap 1. By (9) this gap needs the value 1 on the gap of x' after r. But the gap after r is followed by a J: the fourth gap of (11) is a gap 1. If s = 1 on it, x' reads J 1 r 1 J. If s = 0 on it, then
k >= 3, as for k = 2 its neighbours are the third and the last gap of (11), both with s = 0, against (R3); and by (R3) s = 1 on the fifth gap, a gap 2, so x' reads J 1 r 2 J J. In both cases the gap after r has the value 0 by (R2). This is a contradiction. So k = 1 everywhere, that is, zeros and ones follow each other in c in turn, M is even, and
s is 0, 1, 0 on the three gaps of each (11). In x' the middle gap becomes J. The last step of one part (11), the three steps of the J J J after it, whose four marks are empty, and the first step of the next part become one gap 5. So x' has the word (J 5 ... J 5).

If M is odd, no state of D_5 has an odd preimage, and D_6 is empty. Let M be even. For the words (J J 2 2 ...) and (J 5 ...) every gap is joined or next to a joined one. So s = 0 everywhere, all marks are empty, and the marks of the preimage are the inner points of the gaps: for (J J 2 2 ...) the distances are 2 and 1 + 2 + 1 = 4; for
(J 5 ...) four neighbouring inner points and the distance 1 + 1 + 1 = 3. This is (b). []

### 6.5 Even n that is not divisible by 3, and n = 6 (mod 12)

*n even, not divisible by 3, n >= 8.* Then D_3 is empty by Lemma 8(a), and by (10) e_0 has no depth, as N >= 4. So the orbit of e_0 does not end on the uniform cycle.

*n = 6 (mod 12), n >= 18.* Then N = 3M with M odd, D_6 is empty by Lemma 8(b), and by (10) e_0 has no depth, as N >= 9.

### 6.6 n = 12 (mod 24)

*n = 12.* The orbit of e_0 is 100000000000, 001111111110, 101000000010, 000011111000, 111010001011, 001000100010, 100010001000, 001000100010, ...; it ends on a cycle of two states that are not uniform.

*n >= 36.* Then N = 3M with M = 2 (mod 4), M >= 6, and N >= 18. Suppose that e_0 has a depth; it is at least 18 by (10). The reflection i -> -i fixes e_0, so it fixes all states of its orbit. The base class is the class of the cell 0. With p_j = 2j the reflection is j -> -j on the indices of the base class, and its fixed points there are 0 and N/2.
It maps marks to marks and gaps to gaps, joined ones to joined ones. Let z_d be the state of depth d on this orbit, for d = 6, 7, 8, 9. All are symmetric in this sense. So the functions s that belong to them by Lemma 7 are symmetric as well, because s is determined by the preimage.

*z_6.* The reflections of a word (1 1 1 3 ... 1 1 1 3) have their fixed points in the middle of a gap of odd length, not at an index j. So z_6 has the word (2 4 ... 2 4). Its symmetric points among the indices are the inner points in the middle of the gaps 2 and of the gaps 4; a mark is no such point, because its two gaps have different lengths. The middles of the gaps
2 form one residue class mod 6, and those of the gaps 4 the class that lies 3 further. As N/2 = 3 (M/2) with M/2 odd, one of the points 0 and N/2 is the middle of a gap 2, and the other one is the middle of a gap 4. We name the gaps from the first one to the second one b_0, a_0, b_1, a_1, ..., b_k, a_k: the b_i have length 2, the a_i have length 4, b_0 and a_k are the gaps
with a symmetric point, M = 4k + 2, and k >= 1. Beyond b_0 and beyond a_k the mirror images follow.

*z_7.* Let s be the function on the gaps of z_6. Only (R1) restricts it. In z_7 a gap with s = 1 becomes J J or J J J J. A gap b_i with s = 0 has one inner point, a gap a_i with s = 0 has three; they are marks of z_7, with split gaps 1 between the three. At a mark m of z_6 with s = 0 on both sides, m is empty, and z_7 has a gap 2 across m. If s = 1 on one side of m, then m is a mark of z_7
with J on this side and a split gap 1 on the other.

*z_8.* Let s' be the function on the gaps of z_7. *Between two consecutive gaps of z_6 with s = 1 there are at least two gaps with s = 0.* If there were only one, it would be a gap 2, and z_7 would read J 1 1 J, which (9) excludes; or a gap 4, and z_7 would read J 1 1 1 1 J, where by (9) the first and the last of the four need s' = 1 on the second and on the third,
against (R1). By symmetry it follows that s(a_0) = 0, because otherwise b_0 alone would lie between a_0 and its mirror image; and in the same way s(b_k) = 0.

For a mark m of z_6 let s'(m) be the value of s' on the gap of z_7 across m if m is empty, and s'(m) = 0 if it is not; in the second case s' = 0 on both gaps of z_7 at m, because one of them is joined. Let m_i be the mark between b_i and a_i, and m'_i the mark between a_i and b_(i+1).

**Claim.** s(a_i) = 0 and s'(m_i) = 0 for i = 0, ..., k. Moreover, for i < k, s'(m'_i) = 0, and if m'_i is empty, the gap of z_8 that ends at m'_i follows on a J.

(If m'_i is empty, it is an inner point of a gap 2 of z_7 and so a mark of z_8.)

*Beginning.* s(a_0) = 0 was shown. If s(b_0) = 1, then s'(m_0) = 0 by definition. If s(b_0) = 0, the inner point of b_0 is a mark of z_7 that is its own mirror image; the gaps before and after it are the gaps across m_0 and across its mirror image. They have the same s', and by (R1) it is 0.

*From m_i to m'_i, i < k.* Let g_1, g_2, g_3 be the inner points of a_i, x_1 and x_2 the values of s' on the gaps from g_1 to g_2 and from g_2 to g_3, and x_3 = s'(m'_i). On the gap that ends at g_1, s' = s'(m_i) = 0. (R3) for the gap from g_1 to g_2 says that x_1 = 1 or x_2 = 1.
  If x_2 = 1, then x_3 = 0 by (R1), g_3 is not empty, and z_8 reads J (from g_2 to g_3), then the gap that begins at g_3.
  If x_1 = 1, then x_2 = 0. Suppose x_3 = 1. Then m'_i is empty, the gap 2 across it becomes J J in z_8, g_2 and g_3 are not empty, and z_8 reads J 1 J J, which (9) excludes, as z_8 has the preimage z_9. So x_3 = 0. Then g_3 is empty, and z_8 reads J (from g_1 to g_2), then the gap that begins at g_2.
  If m'_i is empty, the gap that begins at g_3 or at g_2 ends at m'_i.

*From m'_(i-1) to m_i, 1 <= i <= k.* If s(b_i) = 1, then s(a_i) = 0 by (R1), and s'(m_i) = 0 by definition. Let s(b_i) = 0. As s(a_(i-1)) = 0, m'_(i-1) is empty. Let g be the inner point of b_i. On the gap of z_7 that ends at g, s' = s'(m'_(i-1)) = 0. If s(a_i) = 1, the gap from g to m_i is a split gap 1 before a J, and by (9) it needs s' = 1 on the gap before it. This is not so.
So s(a_i) = 0. Suppose s'(m_i) = 1. Then g is not empty, and z_8 reads: the mark m'_(i-1), a split gap 1 to g, then J J. By (9), as z_8 has the preimage z_9, this gap 1 needs the value 1 on the gap of z_8 that ends at m'_(i-1). But this gap follows on a J, so it has the value 0 by (R2). So s'(m_i) = 0. This proves the claim.

*End.* By the claim s(a_k) = 0 and s'(m_k) = 0. Let g_1, g_2, g_3 be the inner points of a_k. By symmetry s' has the same value on the gap from g_1 to g_2 and on that from g_2 to g_3, so it is 0 by (R1). It is 0 on the gap that ends at g_1 as well. This contradicts (R3) for the gap from g_1 to g_2. So e_0 has no depth, and its orbit does not end on the uniform cycle.

Every n >= 7 is treated: odd n in 6.1, n divisible by 8 in 6.2, and an even n that is not divisible by 8 is not divisible by 3 or is 6 mod 12 or 12 mod 24. This proves Proposition 5. []

## 7. Proof of Theorem 1

Let n >= 10. By Proposition 5, (5) and Lemma 4(a) every cycle is a T-cycle or has a path to a T-cycle, and by Lemma 4(b) the T-cycles lie in one strongly connected component K of G1. So K is closed: an edge from K to a cycle outside could be continued by a path into K, and this cycle would belong to K. And every closed class contains a
T-cycle and is K.

The codes. Let q be the number of windows of a T-cycle; q >= 3.

* *n = 3q + 1.* The T-cycle with the word (2, 1, ..., 1) contains 001 and 100 (at the window 00), 011 and 110 (at a wall) and 101 (at a window of length 1). By the first row of the table in Lemma 3 there is an edge from it to a cycle that has the words 00000, 01110 and 01010 between two walls. It lies in K and contains 000, 111 and 010.
* *n = 3q + 2.* The T-cycle with the word (3, 1, ..., 1) contains 000 and 010 (at the window of length 3), 011, 110 and 101. By the row (b) there is an edge to a cycle that has the words 011110 and 010010 between two walls. It lies in K and contains 111, 001 and 100.
* *n = 3q*, q >= 4. By Lemma 3(d) there is a path from a T-cycle to a tight cycle with the word (3, 2, 1, ..., 1), with q - 3 >= 1 ones. It lies in K and contains 000, 010, 001, 100, 011, 110 and 101. Its windows (2, 1) give, by the first row of the table, reflected, an edge to a cycle with 01110, which contains 111.

By Theorem `thm:A` [2.8] the selected cycles are those of K, and by Lemma `lem:kzero` [2.2] k_v = 0 for every v. []

## 8. Computations

They test the statements; no proof uses them. The rule enters by its number. Files: `scripts/rule73.py`, `scripts/uniform73.py`, `scripts/tree73.cpp`, `test_73.py`; outputs in `out/`.

| test | range | file |
|---|---|---|
| (1) to (4): every state | n = 3..14 | `rule73.txt` |
| Lemma 2: every cycle other than the uniform one with no wall or a window of length >= 5 has a flip that makes at least one more wall and keeps the others; no window of length 4 | n = 5..16 | `rule73.txt` |
| Lemma 3: the flips of the table and their mirror images, on the words and on three whole rings each | - | `rule73.txt` |
| Theorem 1 and Lemma 4: the whole one-flip graph; the values for n <= 9 | n = 3..14 | `rule73.txt` |
| 6.1: a wall at the time (n - 3)/2 and not before | odd n = 5..401 | `uniform73.txt` |
| Lemma 6 and period 3 from t_0 on | n = 8, 16, ..., 400 | `uniform73.txt` |
| the converse of (7), (8), Lemma 7 against all odd states; D_1, D_3, D_6 and the depths of Lemma 8 | n = 4..24 | `uniform73.txt` |
| Proposition 5 by simulation of the seed that the proof uses | n = 8..60 | `uniform73.txt` |
| 6.6: all odd states that are symmetric under i -> -i and have the cell 0 in their base class: the largest depth is 8 | n = 36, 60, 84, 108, 132 | `tree73.txt` |
| Theorem 1 against the one-flip graphs of 15 December 2026: one closed class, all eight codes | n = 10..30 | `test_73.py`, `proofs_open_c/out/g1/` |

The orbit of e_0 ends on the uniform cycle at n = 3, 6, 7 and that of **1** + e_0 at n = 4, 5, 6, 12, 13, and at no other n <= 60.

## 9. What this does not say

* Which cycles belong to K. Not all do: at n = 12 it is 158 of 162. In particular nothing is said about whether the uniform cycle is selected; for n = 10..30 it is, except at n = 22, 23 and 30 (computed, `proofs_open_c/COMPUTED_22_37_45_73.md`).
* Nothing about the constant a in rho ~ a eps^(k*) log(1/eps), and nothing about other rules than 73 and 109.
* Literature: three web searches on 22 December 2026; the wording is not recorded. For the permanent walls and the odd runs see Section 0. No statement on noise for this rule on finite rings was found. Nothing is claimed about novelty.

## 10. Weakest steps (named by the author)

1. The claim in 6.6 and its use of "the gap that ends at m'_i follows on a J".
2. The second case in the proof of Lemma 8(b), the parts (11) with k >= 2.
3. Lemma 6 at r' = 3, where the right neighbour does not carry the value of H.

## 11. After the verification (22 December 2026)

`VERIFICATION_73.md` found no error and no gap, nine imprecisions (S1 to S9) and two points of wording (S10, S11). All are worked in:

| finding | change |
|---|---|
| S1, S2 | "at least one more wall"; the hypothesis of Lemma 2 in the table of Section 0 and in Section 8 |
| S3 | the case of opposite phases in the proof of Lemma 3(e): two flips instead of three, as the report proposes |
| S4 | the word read from the mark on (Section 6.3) |
| S5, S6, S8 | the scripts and the test as in `verify_73/proposals.diff`: the four missing mirror images of flips, formula (8), the last column of the table of Lemma 3 |
| S7 | the row on 6.6 in Section 8 names the condition on the cell 0 |
| S9 | the sentences on Wolfram's book: what it says, and that the pages were read on its web pages |
| S10, S11 | the reason for rule 109; two places in Sections 6.4 and 6.6 |
| Section 5 of the report | two statements that no test had read (the words of D_6, the list of seeds in Section 8) are read by a test |

The line numbers in the report refer to the version before these changes. The changes themselves were not checked again, except by the tests.

## 12. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, statement by statement, before it opened `VERIFICATION_73.md`, and tested it with programs of its own: `SECOND_READING_73.md`, with its programs and outputs in
`second_reading_73/`. It found no wrong statement and no gap in a proof. Its two findings are minor:

| finding | place | change |
|---|---|---|
| O1 (wording inside a proof) | Lemma 4(a), proof | the two windows that are brought together are chosen with only windows of length 1 between them, or none |
| O2 (wording of a summary) | Section 0, the row on Lemma 2; the outline in the paper | "more than three cells between a wall and the next one (which may be the same wall)"; in the paper "(all cells outside the wall, if there is only one)" |

The changes were made by Claude in the conversation that started the reading, not by the reading session. A separate session then read the changes (`SECOND_READINGS_CHECK.md` in the repository root); what was changed after that was not read again.

Claude
