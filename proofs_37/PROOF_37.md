# Rule 37: k* on every ring of at least eight cells

Written on 22 December 2026 by Claude. Branch `rule-37`. Checked line by line by a separate session that had not written it: `VERIFICATION_37.md`; how its findings were handled is in Section 11.

Starting point: Section 6.2 of `paper/ring_size_paper.tex`, "Class 37", as it stood before this proof: for 8 <= n <= 30 the computed value is k* = 0 iff n = 0 or 5 (mod 6), and the conjecture is that this holds for every n >= 8.
This document proves the conjecture for n >= 11 and determines k* where it is not 0. The rings of 8, 9 and 10 cells are computed.

Status words: **PROVED** (by hand, no computation is used), **COMPUTED** (range stated).

## 0. Result in brief

**Theorem 1.** Rule 37, n >= 8.
(a) If n = 1, 2, 3 or 4 (mod 6), then k_010 = k_101 = 1, k_v = 0 for the six other codes v, and k* = 1. Every noise-selected cycle consists of quiet states (Section 2).
(b) If n = 0 or 5 (mod 6), then k_v = 0 for every code v, and k* = 0.
(c) If n >= 11, the one-flip graph G1 has exactly one closed class K, and the noise-selected cycles are the cycles of K. K contains every quiet cycle with floor(n/6) runs of ones. If n = 1, 2, 3 or 4 (mod 6), all cycles of K are quiet.
**PROVED** for n >= 11, given Lemmas 2.2, 2.3 and Theorem 2.8 of the paper; (a) and (b) **COMPUTED** for n = 8, 9, 10.

The same values hold for rule 91, the complement of rule 37 (the complement exchanges 010 and 101); rule 37 is its own mirror image.

Why the remainder mod 6 decides: apart from **0** and **1**, the states in which a disturbance has come to rest consist of runs of at least four zeros and at least two ones, which exchange their roles at every step. (For 3 | n the rotations of (001)^(n/3) are fixed points of another kind; the noise leads away from them, Lemma 4.)
In a frame in which the borders between the runs stand still, the borders are 2m points on the ring at distances of at least 3. So there is room for floor(n/6) pairs. A disturbance is a distance of 2; it is repaired by moving both points outwards, which may shorten the next distance to 2, and so on. If the distances
have at least one cell to spare in total, every disturbance comes to rest (Lemma 3). If a flip adds a pair for which there is no room, two points meet and vanish, except when only one cell is missing (n = 5 (mod 6)): then the disturbance can run around the ring for ever. It can do so too if the pairs fill the
ring exactly (n = 0 (mod 6)).

| # | statement | status |
|---|---|---|
| Lemma 2 | every state that is not constant is described by points ("balls") on the ring that are pushed apart; their number never grows | **PROVED** |
| Lemma 3 | a state with fewer than n/6 runs of ones ends on a quiet cycle | **PROVED** |
| Lemma 4 | every cycle has a path to a quiet cycle | **PROVED** |
| Proposition 5 | n = 1, 2, 3, 4 (mod 6), n >= 13: one flip of a quiet state always ends on a quiet cycle | **PROVED** |
| Proposition 9 | n = 0, 5 (mod 6), n >= 11: from every quiet cycle there is a path to a cycle whose states contain all eight codes | **PROVED** |

## 1. Setting and what is used

Ring Z/nZ, n >= 3, states x in {0,1}^n, written from left to right in the order of the cells. Rule 37 has f = 1 exactly on 000, 010, 101:

    (F x)_i = 1  iff  x_(i-1) = x_(i+1) = 0,  or  x_(i-1) x_i x_(i+1) = 101.

e_j is the state with a single one at the cell j, sums mod 2, **0** and **1** are the constant states; F **0** = **1** and F **1** = **0**. A *path* is a directed path in the one-flip graph G1. In a state that is not constant a *run* is a maximal set of consecutive cells with the same symbol.
A *single* one or zero is a run of length 1.

Used from the paper: Lemma `lem:kzero` [2.2] (k_v = 0 iff a selected cycle contains v; k_v <= 1 if some flip of a state of a selected cycle contains v), Lemma `lem:edge` [2.3] (for two different cycles, G1 has an edge C -> C' iff there are a state x of C and a cell j such that the orbit of x + e_j ends on C'), Theorem `thm:A` [2.8]
(the set of selected cycles is a union of closed classes of G1; if G1 has exactly one closed class K, they are the cycles of K).

## 2. One step, and the quiet states

For a state that is not constant the codes give, run by run:

    (1) one step turns   0^b (b >= 3)  into 0 1^(b-2) 0,     00 into 00,     a single 0 into 1,     1^a (a >= 2) into 0^a,     a single 1 into 1.

A state is *quiet* if it is constant, or if all its runs of zeros have length at least 4 and all its runs of ones have length at least 2. By (1) the image of a quiet state is quiet: a run 0^b becomes 1^(b-2), a run 1^a becomes 0^(a+2), because the zeros at the ends of the neighbouring runs join it. So F(F x) = x for a quiet state x. A cycle is called quiet if its states are
quiet. Quiet states contain neither 010 nor 101. The *excess* of a run of a quiet state is its length minus 4 (zeros) or minus 2 (ones). With m runs of ones the excesses add up to n - 6m; so 6m <= n.

## 3. Balls

**Pictures.** Let N >= 2 be even. A *picture* with N *balls* consists of integers P_k (k in Z) with P_k <= P_(k+1) and P_(k+N) = P_k + n, and of a type for each *interval* k, the one between P_k and P_(k+1), depending on k mod N only. Let d_k = P_(k+1) - P_k. The intervals are alternately O-intervals and Z-intervals.

* An O-interval consists of the d_k - 1 cells strictly between P_k and P_(k+1), and they all carry 1. d_k >= 1; if d_k = 1 the interval is *empty*.
* A Z-interval consists of the d_k + 1 cells from P_k to P_(k+1). It has one of four types: type e, all its cells carry 0 (d_k >= 0); type B, it reads 010 (d_k = 2); type L, 01 (d_k = 1); type R, 10 (d_k = 1).

So every cell of the ring belongs to exactly one interval, and the picture determines a state. We only admit pictures with

    (2) a Z-interval of type e with d_k = 0 has no empty neighbour.

Every state x that is not constant has the *plain picture*: its O-intervals are the runs of ones, its Z-intervals the runs of zeros, all of type e. If x has r runs of ones, this picture has N = 2r balls; no interval is empty.

**Lemma 2. PROVED.** Let x have a picture with N balls. Then F x = **1**, or F x has a picture with at most N balls. If their number is N again, the balls can be numbered such that the O-intervals and the Z-intervals change their roles, no Z-interval of type e has d_k = 0, and with P'_k for the new positions

    (3) P'_k is P_k - 1, P_k or P_k + 1;   if P'_k = P_k - 1 then P_(k+1) <= P_k + 2;   if P'_(k+1) = P_(k+1) + 1 then P_(k+1) <= P_k + 2.

In words: the interval k can push the ball at its left end to the left and the one at its right end to the right, by one cell, and only if it is a Z-interval with d_k <= 2.

*Proof.* Let k be a Z-interval, let a be the symbol at the cell left of P_k and b the symbol at the cell right of P_(k+1). If the O-interval k - 1 is not empty, a = 1; if it is empty, a is the last symbol of the Z-interval k - 2. In the same way for b. The codes give for the next step:

| type of k | cell P_k | cells between | cell P_(k+1) |
|---|---|---|---|
| e, d_k >= 1 | 1 - a | 1 | 1 - b |
| e, d_k = 0 (then a = b = 1) | 1 | | 1 |
| B = 010 | a | 1 | b |
| L = 01 | a | | 1 - b |
| R = 10 | 1 - a | | b |

*The Z-interval k becomes an O-interval.* If the O-interval k - 1 is not empty and the cell P_k gets a 1, that is, for the types B, L and e with d_k = 0, the ball k goes to P_k - 1. If the O-interval k + 1 is not empty and the cell P_(k+1) gets a 1, that is, for the types B, R and e with d_k = 0, the ball k + 1 goes to P_(k+1) + 1. The other balls stay. These are the only
moves, and (3) holds. By the table all cells strictly between the new positions carry 1, and the new distance is at least 1. An end cell of k whose neighbouring O-interval is not empty and whose ball does not move gets 0.

*The O-interval k becomes a Z-interval*, on the cells from P'_k to P'_(k+1). There are three cases.

(i) d_k >= 3. All its cells get 0 by (1). The end cells P_k, P_(k+1) belong to the new interval if their balls have not moved, and then they get 0 as well. So the type is e, and the new distance is at least d_k - 2 >= 1.

(ii) d_k = 2; the interval is one cell q. It keeps its 1 iff both its neighbours carry 0. Suppose so. If neither ball has moved, the new interval reads 010, type B. If only the left one has moved (to q), it reads 10, type R; if only the right one has moved, 01, type L. If both have moved, the new interval is the cell q alone, with a 1. If q gets a 0, a neighbour of q carries 1, so the interval
k - 1 is of type L or the interval k + 1 is of type R; an L does not push its right ball, an R does not push its left one; so at most one of the two balls has moved, the type is e, and the new distance is at least 1.

(iii) d_k = 1; the interval is empty, and its two balls do not move. The new interval consists of the last cell of the Z-interval k - 1 and the first cell of the Z-interval k + 1, and reads 00 (type e, distance 1), 01 (type L), 10 (type R) or 11.

Call a new Z-interval *full* if all its cells carry 1; this can happen in (ii) and in (iii). A full interval and the two new O-intervals beside it form one block of ones. We remove the two balls of every full interval; the two O-intervals beside it become one. If all balls are removed, F x = **1**. Otherwise we have a picture of F x with fewer balls. No Z-interval of type e has distance
0, so (2) holds. []

So from a picture of x we get pictures of all states of the orbit of x, up to the first constant state, and the number of balls never grows.

**Lemma 3. PROVED.** If x has a picture with N balls and n > 3N, the orbit of x ends on a quiet cycle. In particular this holds if x is not constant and has fewer than n/6 runs of ones.

*Proof.* If the orbit reaches a constant state, this is clear. Otherwise all its states have pictures as in Lemma 2, with a number of balls that is constant from some time on; let N be this last number; n > 3N still holds. Up to translations by n there are finitely many pictures with N balls, and each determines the next. So from some time t_1 on they are periodic: there are p >= 1 and s with
P_k(t + p) = P_(k+s)(t) for all k and t >= t_1. After N such periods the index has grown by sN. So, with Np in place of p, P_k(t + p) = P_k(t) + sn for all k and t >= t_1. By reflection we may assume s >= 0. All times below are at least t_1.

(a) *Some ball never moves to the right.* Suppose that every ball moves to the right at some time, and so again and again. Let the ball k + 1 move to the right from the time u' to u' + 1, and let u < u' be the last time before at which the ball k moves to the right. After that, up to the time u', the ball k moves at most to the left, so by (3) P_(k+1)(u' + 1) <= P_k(u') + 3 <= P_k(u + 1) + 3. We go on in this way to the
balls k - 1, k - 2, ... After N steps we have times v < v' with P_k(v' + 1) + n <= P_k(v + 1) + 3N, so P_k(v' + 1) <= P_k(v + 1) - (n - 3N). Starting late enough we can repeat this as often as we like, and P_k falls by any amount between two times. But P_k(t + p) >= P_k(t) for all t, so P_k can fall between two times at most by the amount by which it varies in one period. Contradiction.

(b) *Two neighbouring balls stand still at a distance of at least 4.* A ball that never moves to the right never moves at all, because P_k(t + p) >= P_k(t). So s = 0, and there is a ball that never moves; call such balls *fixed*. A ball that is not fixed moves in both directions. Let the balls k and k + h + 1 be fixed and the h >= 1 balls between them not (k + h + 1 = k + N is possible). Let M_i be the largest position of the ball k + i. For
1 <= i <= h it is reached by a move to the right, so M_i <= M_(i-1) + 3 by (3), and M_h <= P_k + 3h. The least position of the ball k + h is reached by a move to the left, so it is at least P_(k+h+1) - 3. As the ball k + h is not fixed, P_(k+h+1) - 3 < P_k + 3h, that is, P_(k+h+1) - P_k < 3(h + 1). So if there were no two neighbouring fixed balls at a distance of at least 4, adding up over the ring would give n <= 3N.

(c) *The state is quiet.* Let the interval k have two fixed balls and d_k >= 4. By (3) it never pushes a ball, and as a Z-interval it is of type e. Let it be a Z-interval at the even times. So at even times the cells from P_k to P_(k+1) carry 0, at least five of them, and at odd times the cells strictly between carry 1. Let c = P_(k+1) - 1, and for an even time t let e(t) be the last cell of the run of zeros that contains c; so
e(t) >= c + 1. Write e = e(t). At the time t + 1 the cells from c to e - 1 carry 1 and e carries 0, by (1); at the time t + 2 the cells from c to e - 1 carry 0 again. The cell e + 1 carries 1 at the time t.

* If x_(e+2)(t) = 0, the cell e + 1 is a single one and keeps its 1. At the time t + 1 the cells e - 1, e, e + 1 read 101, so x_e(t + 2) = 1 and e(t + 2) = e - 1.
* If x_(e+2)(t) = 1, the cells e + 1 and e + 2 carry 0 at the time t + 1 (code 011 and code 110 or 111). So at the time t + 1 the cells e - 1, ..., e + 2 read 1000, x_e(t + 2) = 0, x_(e+1)(t + 2) = 1, and e(t + 2) = e.

So e(t) never grows at even times, and as the states are periodic now, it is constant, and the second case always holds: the cell e always carries 0, and the cells e + 1 and e + 2 carry 1 at even times and 0 at odd times.

Now consider the odd times, and the run of zeros that begins at e. It contains e + 1 and e + 2; let e' be its last cell. One step later the cells from e + 1 to e' - 1 carry 1 and e' carries 0; so e' - 1 >= e + 2. The argument above, with even and odd exchanged, shows that e' is constant, always carries 0, and that the cells e' + 1 and e' + 2 carry 1 at odd times and 0 at even times. We go on in the same way from e' to the
next cell e'' >= e' + 3, and so on around the ring. At an even time this passes through all runs of the state one after the other: the run of zeros that ends at e, which has at least five cells; the run of ones between e and e', at least two cells; the run of zeros from e' to e'', at least four cells; and so on. So the state is quiet. []

## 4. From every cycle to a quiet one

**Lemma 4. PROVED.** Every cycle is quiet or has a path to a quiet cycle.

*Proof.* For a cycle C other than {**0**, **1**} let N(C) be the least number of balls in a picture of a state whose orbit ends on C; for C = {**0**, **1**} let N(C) = 0. Let C be a cycle that is not quiet. We show that there is an edge from C to a cycle C' with N(C') < N(C). As the numbers N(C) are not negative, this proves the lemma.

Take a state whose orbit ends on C with a picture of N(C) balls, and the pictures of the later states of its orbit as in Lemma 2. They all have N(C) balls. From some time on the states belong to C; we only consider these times and the pictures after the first of them.

*At some time there is a Z-interval of type L or R or an O-interval that consists of one cell.* Suppose not. Then type B does not occur later on, because it only arises from an O-interval of one cell. So all Z-intervals are of type e, with distances at least 1, and no ball moves any more. So each distance is constant, and each interval is alternately an O-interval and a Z-interval. No distance is 2, because this is an O-interval of
one cell. No distance is 1: an empty O-interval between two Z-intervals of type e is full one step later (both its cells get 1 - 0 by the table), and the number of balls would drop. So all distances are at least 3, and the state is quiet. Contradiction.

*An interval of type L or R.* Let y arise from the state by flipping the zero of this interval. The interval is then full, and as in the proof of Lemma 2 we remove its two balls and have a picture of y with N(C) - 2 balls, or y = **1**.

*An O-interval of one cell q.* If one of the neighbouring intervals is of type L or R, we are in the case before. If both are of type e, we flip the cell q. The three intervals become one Z-interval of type e, and y has a picture with N(C) - 2 balls, or y = **0**. In the remaining case one neighbour is of type B, say the right one, and the other one is of type e or B. As the O-interval is not empty, the B pushes their common ball to
the left. The neighbours of q carry 0, so q keeps its 1. If the left neighbour pushed as well, the new interval would be full and the number of balls would drop. So the new interval is of type L, and one step later we are in the first case.

In each case y = x + e_j with a state x of C, and the orbit of y ends on a cycle C' with N(C') <= N(C) - 2. So C' is not C, and G1 has the edge C -> C' (Lemma `lem:edge` [2.3]). []

## 5. n = 1, 2, 3, 4 (mod 6)

**Proposition 5. PROVED.** Let n >= 13, n = 6m + r with r in {1, 2, 3, 4}. For every quiet state x and every cell j the orbit of x + e_j ends on a quiet cycle.

By Lemma 3 it suffices that some state of this orbit is constant or has at most m runs of ones. We write y = x + e_j. If x is constant, y has one run of ones. Let x have k runs of ones; k <= m. A flip adds at most one run of ones, so we are done if k < m. Let k = m; so m >= 2, and the excesses of the runs of x add up to r <= 4. If the flipped cell is the first or the last cell of its run, y has m runs of ones. There remain the flips
inside a run, which turn 0^b into 0^p 1 0^q with p + q = b - 1, or 1^b into 1^p 0 1^q, p, q >= 1; by reflection we take p <= q.

**Lemma 6. PROVED.** Let z be a state in which every run of zeros has length at least 3, no run 000 lies between two runs of ones of length at least 2, and somewhere two single ones have exactly three zeros between them. Then F(F z) is constant or has fewer runs of ones than z.

*Proof.* By (1), F z consists of a run 1^(b-2) for each run 0^b of z, of the single ones of z, and of zeros; the zeros on both sides of a single one of z are single zeros, and a run 1^a of z with a >= 2 has become a run of a + 2 zeros. So the ones of F(F z) are: the cells of each run 1^a with a >= 2 of z; each single one of z with the two cells beside it; and the middle cell of each run 000 of z. The middle cell of a run
000 is next to the three cells that belong to a single one beside this run. So each such middle cell is joined to one of the other pieces, and where 000 lies between two single ones it joins two of them. []

**The table.** It gives a state F^s y at a time s <= 3, namely the part of it between the two nearest runs that the flip has not reached. a and a' are the lengths of the runs to the left and to the right of the flipped run in x. (For m = 2 the two nearest runs that the flip has not reached are one run, seen from both sides.) Each line follows from (1), applied s times.

| | flipped run | s | F^s y there | |
|---|---|---|---|---|
| Z12 | 0 1 00 | 1 | 0^(a+1) 11 0^(a'+3) | m runs |
| Z13 | 0 1 000, a >= 3 | 3 | 0^(a+1) 1 000 1 0^(a'+1) | Lemma 6 |
| Z22 | 00 1 00 | 1 | 0^(a+3) 1 0^(a'+3) | m runs |
| Z14 | 0 1 0000 | 2 | 1^(a-1) 000 1 000 1^(a') | a = 2: Lemma 6; a >= 3: (S7) |
| Z23 | 00 1 000 | 3 | 0^(a+2) 1 000 1 0^(a'+1) | Lemma 6 |
| Z15 | 0 1 00000 | 2 | 1^(a-1) 000 1 0000 1^(a') | a = 2: Lemma 6; a = 3: (S8) |
| Z24 | 00 1 0000 | 3 | 0^(a+2) 1 000 1 0^(a'+2) | Lemma 6 |
| Z33 | 000 1 000 | 0 | | (S7) |
| Z16 | 0 1 000000 | 2 | 1^(a-1) 000 1 00000 1^(a') | a = 2: Lemma 6 |
| Z25 | 00 1 00000 | 3 | 0^(a+2) 1 000 11 0^(a'+2) | a = 2: (S8) |
| Z34 | 000 1 0000 | 0 | | (S8) |
| O11 | 1 0 1 | 2 | 0^(a-1) 1 000 1 0^(a'-1) | Lemma 6 |
| O12 | 1 0 11 | 2 | 0^(a-1) 1 000 1 0^(a') | Lemma 6 |
| O13 | 1 0 111 | 2 | 0^(a-1) 1 000 11 0^(a') | a = 4: (S7); a = 5: (S8) |
| O22 | 11 0 11 | 1 | 1^(a-2) 000 1 000 1^(a'-2) | (S7) |
| O14 | 1 0 1111 | 2 | 0^(a-1) 1 000 111 0^(a') | a = 4: (S7) |
| O23 | 11 0 111 | 1 | 1^(a-2) 000 1 0000 1^(a'-2) | (S8) |

As the excesses add up to r <= 4, the runs of zeros of x have at most 8 cells and those of ones at most 6, so all flips are listed, except Z13 with a = 2; and the restrictions on a in the last column cover all cases: for Z15 the flipped run has excess 3, so a <= 3; for Z16 and Z25 it has excess 4, so a = 2; for O13 excess 3, so a <= 5; for O14 excess 4, so a = 4.

*"m runs":* outside the part shown, F y agrees with F x, and in F x there is one run of ones for each run of zeros of x.

*"Lemma 6":* the state z = F^s y has m + 1 runs of ones, two of them single ones with 000 between them. All other runs of z are runs of the quiet state F^s x or are shown, and one sees that the assumptions of Lemma 6 hold (the exponents a - 1, a' - 1 in O11, O12 are at least 3). So F^(s+2) y is constant or has at most m runs of ones.

*Z13 with a = 2.* By (1), F^4 y arises from x as follows: the run of zeros to the left of 11 loses its last cell, and in place of 11 00000 1^(a') there is, beginning with this cell, 1111 01010 1^(a'-1); nothing else changes. One step later each run of at least three zeros has given one run of ones: these are the m - 1 other runs of zeros of x, one of them shorter by a cell. The part 1111 has become zeros, and 01010 has become 11111 (with one
more 1 at its right end if a' = 2). So F^5 y has m runs of ones.

*(S7), (S8):* the state F^s y arises from a quiet state x' with m runs of ones by one flip, where

    (S7) the flipped cell is the middle one of a run of seven zeros, and all other runs have excess 0, except that for r = 4 exactly one of them has excess 1;
    (S8) the flipped cell is the fourth or the fifth one of a run of eight zeros, r = 4, and all other runs have excess 0.

This holds because x' has as many cells and as many runs of ones as x; so its excesses add up to r, too, and the run of seven or eight zeros has excess 3 or 4. The following two lemmas settle these cases.

**Lemma 7 (three steps). PROVED.** Let I_0 = 0 11111 0, and for i >= 1 let I_i = 0 1111 000 (111 000)^(i-1) 1111 0. For i >= 0 let J_i = 0 1111 000 (111 000)^i, and let J_i* be its mirror image. Let E be a word that consists of at least three runs, begins and ends with a run of ones, and has runs of ones of length at least 2 and runs of zeros of length at least 4. Let E^- arise from E by deleting the first
and the last run and replacing each remaining 0^b by 1^(b-2) and 1^a by 0^(a+2). We write E I for the cyclic state that consists of the words E and I, up to rotation. Then

    (a) if E begins and ends with exactly two ones, F^3 (E I_i) = E^- I_(i+1),  F^3 (E J_i) = E^- J_(i+1)  and  F^3 (E J_i*) = E^- J_(i+1)*;
    (b) if E begins with exactly two ones and ends with exactly three, F^3 (E I_i) = E^- J_(i+1)*;  if it begins with three and ends with two, F^3 (E I_i) = E^- J_(i+1).

*Proof.* The symbol of a cell after three steps depends on the seven cells around it only. So it suffices to follow, by (1), the left end of the words I, J, J* with the end of E before it, and the inside; the right end is the mirror image. All displays begin with the last run of zeros of E, shown with four cells (those for I_0 also end with the first one); more cells in such a run only prolong its image, and the cell beyond it carries 1, 0, 1 at the first three times (also if it belongs to the first or the last run of E).

    left end 0 1111, E ends with 11            left end 0 1111, E ends with 111           left end 000 (of J*), E ends with 11
    0000 11 0 1111 000 111 000                 0000 111 0 1111 000 111 000                0000 11 000 111 000 111 000
    0110 00 1 0000 010 000 010                 0110 000 1 0000 010 000 010                0110 00 010 000 010 000 010
    0000 10 1 0111 010 111 010                 0000 110 1 0111 010 111 010                0000 11 010 111 010 111 010
    0110 11 1 1000 111 000 111                 0110 001 1 1000 111 000 111                0110 00 111 000 111 000 111

    I_0, E begins and ends with 11             I_0, E begins with 11 and ends with 111
    0000 11 0 11111 0 11 0000                  0000 111 0 11111 0 11 0000
    0110 00 1 00000 1 00 0110                  0110 000 1 00000 1 00 0110
    0000 10 1 01110 1 01 0000                  0000 110 1 01110 1 01 0000
    0110 11 1 10001 1 11 0110                  0110 001 1 10001 1 11 0110

In the last lines the left end reads 11 | 0 1111 000 111 ... in the first display, and 11 | 000 111 000 111 ... in the second and the third one; inside, 111 and 000 have changed their places. For I_0 the last lines read 11 | 0 1111 000 1111 0 | 11 and 11 | 000 111 000 1111 0 | 11. Together with the mirror images this is the claim. []

**Lemma 8. PROVED.** Let x' be a quiet state with m >= 2 runs of ones and y' = x' + e_j as in (S7) or (S8). Then some state of the orbit of y' has at most m runs of ones.

*Proof.* Let E_0 consist of the 2m - 1 other runs of x', in cyclic order after the run of seven or eight zeros. By (1),

    1^a 000 1 000 1^a'   ->   0^(a+2) 1 0 1 0 1 0^(a'+2)   ->   1^a 0 11111 0 1^a',
    1^a 000 1 0000 1^a'  ->   0^(a+2) 1 0 1 0 11 0^(a'+2)  ->   1^a 0 1111 000 1^a',

where in the second and third state the zeros at the ends of the two neighbouring runs are counted as usual. So F^2 y' = E_0 I_0 in the case (S7), and in the case (S8) E_0 J_0 or, for the fifth cell, E_0 J_0*. We apply Lemma 7 m - 1 times. With E_(i+1) = E_i^- the word E_i has 2(m - i) - 1 runs; so E_(m-1) is a single run of ones. If all excesses in E_0 are 0, the same holds for all E_i, because deleting and
exchanging keeps the excesses. In the case (S7) with r = 4 one run has excess 1; it stays inside E_i, and case (a) applies, until it is the first or the last run of E_i; if i < m - 1 then, case (b) applies, and after that J or J* takes the place of I and all excesses are 0. So at the time 3m - 1 we have, up to reflection, one of the states

    11 I_(m-1)   (S7, r = 3);        11 J_(m-1)   (S8, or S7 with r = 4);        111 I_(m-1)   (S7, r = 4, the run with excess 1 is the middle one of E_0).

One step later, by (1), each of them consists of m + 1 single ones. In the first case one of the gaps between them has two zeros, in the two others one gap has three zeros; the m other gaps have five zeros.

In the second and the third case Lemma 6 applies: two steps later there are at most m runs of ones. In the first case the next three states are, up to rotation,

    1 00 1 (0 111 0 1)^(m-1) 0 111 0,      11 00 11 000 (111 000)^(m-1),      and a state with m single ones and no other ones,

because in the last step 11, 00 and 111 become zeros and each of the m runs 000 becomes 010. []

This proves Proposition 5.

## 6. n = 0, 5 (mod 6)

Let w be the cyclic state

    w = 0000 1 00000 11 (0000 11)^(k-2)  for n = 6k, k >= 2;        w = 000 1 00000 11 (0000 11)^(k-1)  for n = 6k + 5, k >= 1.

By (1) the next three states are

    n = 6k:       0 11 0 1 0 111 0 00 (0 11 0 00)^(k-2),     000 111 0000 11 (0000 11)^(k-2),   and w moved by three cells to the left;
    n = 6k + 5:   0 1 0 1 0 111 0 00 (0 11 0 00)^(k-1),      0 1111 0000 11 (0000 11)^(k-1),    and w moved by three cells to the left.

(The first and the last run of a line are neighbours; the words are written from the same cell on.) So w is periodic; let C_w be its cycle. w contains 000, 001, 010, 100, 011 and 110, and F w contains 101 and 111. So the states of C_w contain all eight codes.

**Proposition 9. PROVED.** Let n >= 11, n = 0 or 5 (mod 6). From every quiet cycle there is a path to the cycle of a rotation of w.

*Proof.* From the cycle {**0**, **1**}: by (1), **0** + e_0 becomes 0 1 0 1^(n-3) and then 111 0^(n-3), written from the cell -1 on, which is quiet, with one run of ones. So let x be a quiet state with m >= 1 runs of ones and T = n - 6m; T = 0 or 5 (mod 6).

If a run of x has positive excess, flipping its first or its last cell makes it shorter by one cell and the neighbouring run longer by one; the result is quiet. So there are paths along which the excess moves from run to run, and we reach a state in which one run of zeros has the excess T and all others have excess 0 (T >= 1; if it is collected in a run of ones, we move it on to the next run of zeros).

*T >= 7.* We flip a cell of the run 0^(T+4) such that it becomes 0^5 1 0^(T-2); T - 2 >= 5. By (1) two steps later the run reads 0^4 111 0^(T-3) and all others are as before. This is a quiet state with m + 1 runs of ones. We repeat this until T <= 6, that is, T = 5 or T = 6 or T = 0.

*T = 5.* The run 0^9 becomes 000 1 00000 by one flip, and the state is a rotation of w. *T = 6.* The run 0^10 becomes 0000 1 00000, and the state is a rotation of w. *T = 0.* All runs have excess 0, so x is a rotation of (0000 11)^(n/6). The flip of the second one of a run 11 gives a rotation of w. []

## 7. Proof of Theorem 1

By Theorem `thm:A` [2.8] the set S of selected cycles is a union of closed classes of G1; it is not empty.

(a) Let n >= 13, n = 1, 2, 3, 4 (mod 6). By Proposition 5 no edge leads from a quiet cycle to one that is not quiet, and by Lemma 4 every cycle has a path to a quiet cycle. So every closed class consists of quiet cycles, and so does S. Quiet states contain neither 010 nor 101, so k_010, k_101 >= 1 (Lemma `lem:kzero` [2.2]). A closed class that contains {**0**, **1**} contains other cycles as well (Section 6: **0** + e_0 leads to a
cycle with one run of ones). So S contains a cycle with a state x that is not constant. x has a run of at least four zeros next to a run of ones; so it contains 000, 001, 100, 011 and 110. As n is not divisible by 6, some run has positive excess, and at one of the two times it is a run of at least three ones; so the cycle contains 111. So k_v = 0 for these six codes. Flipping the second cell of the run
of zeros after a run of ones gives 1 0 1 0 0, which contains 101 and 010. So k_010, k_101 <= 1 by the last clause of Lemma `lem:kzero` [2.2].

(b) Let n >= 11, n = 0, 5 (mod 6). S contains a closed class; by Lemma 4 and Proposition 9 this class contains the cycle of a rotation of w, whose states contain all eight codes. So k_v = 0 for all v.

(c) Let n >= 11 and m = floor(n/6).

*Two quiet cycles with the same number k >= 1 of runs of ones, where n - 6k >= 1, are joined by paths in both directions.* Let T = n - 6k. In the proof of Proposition 9 one cell of excess moves from a run to a neighbouring one by one flip; the same flip undoes this. So the cycle of a quiet state with k runs of ones is joined in both directions with the
cycle of a state in which one run of zeros has the excess T and all other runs have excess 0. Up to rotation there is only one such state. We move one cell of its excess to the next run on the right, from there to the next one, and so on, once around the ring. In each of these 2k moves the last cell of a run is flipped, and the border between this run
and the next one moves by one cell to the left. After the last move all 2k borders have moved by one cell to the left, and the state is rotated by one cell. So the cycles of all its rotations are joined with one another.

*There is a cycle to which every cycle has a path.* By Lemma 4 it suffices to look at quiet cycles, and {**0**, **1**} has a path to a quiet cycle with one run of ones (proof of Proposition 9). If a quiet cycle has k >= 1 runs of ones and n - 6k >= 7, it has a path to a quiet cycle with k + 1 runs of ones (same proof; this step needs no condition on n mod 6). If n is not
divisible by 6, n - 6k >= 7 holds for every k < m, so every cycle has a path to the quiet cycles with m runs of ones; as n - 6m >= 1, they are joined with one another. If n = 6m, then m >= 2, and n - 6k >= 7 holds for every k < m - 1. A quiet cycle with m runs of ones consists of two rotations of (0000 11)^m; one flip leads to the cycle of a rotation of w
(same proof), and the flip of the single one of w to a quiet cycle with m - 1 runs of ones. So every cycle has a path to the quiet cycles with m - 1 >= 1 runs of ones, and as n - 6(m - 1) = 6 they are joined with one another.

A cycle to which every cycle has a path lies in every closed class. So there is exactly one closed class K, and by Theorem `thm:A` [2.8] the selected cycles are the cycles of K. If n is not divisible by 6, we have seen that K contains the quiet cycles with m runs of ones. If n = 6m, K contains those with m - 1; from them one flip leads to w and all its rotations (proof of Proposition 9, T = 6), and
the flip of the zero after the single one of w gives (0000 11)^m. So K contains the quiet cycles with m runs of ones, too. For n = 1, 2, 3, 4 (mod 6) all cycles of K are quiet by (a).

For n = 8, 9, 10 the values in (a) are computed (Section 8). For rule 91 the complement conjugates; it preserves the resistances. []

## 8. Computations

They test the statements; no proof for n >= 11 uses them. The rule enters by its number, in `quiet37.c` by the formula of Section 1. Files: `scripts/balls37.py`, `scripts/flips37.py`, `scripts/quiet37.c`, `test_37.py`; outputs in `out/`.

| test | range | file |
|---|---|---|
| Lemma 2: the rules for the pictures against the rule itself, along the whole orbit of every state, with (2), (3) and the number of balls; Lemma 3 | all states, n = 3..16 | `balls37.txt` |
| the words of the table in Section 5, with excesses 0..4 of the two neighbouring runs and of the two runs after them | 9250 words | `flips37.txt` |
| the last column of that table, for every flip inside a run (up to reflection) | all quiet states with m = 2, 3, 4 and r = 1..4, up to rotation | `test_37.py` |
| Proposition 5 as its proof goes: after every flip some state has at most m runs of ones | all quiet states with m runs of ones, n = 8..40 | `flips37.txt` |
| Lemma 8: the states at the times 3i + 2, every place of the run with excess 1 | m = 2..20 | `flips37.txt` |
| Section 6: the waves w, the way up | n <= 179; n = 11..100 | `flips37.txt` |
| Theorem 1(c): the round trip of one cell of excess; the last flips, T = 0, 5, 6 | every k, n = 11..70 | `test_37.py` |
| Proposition 5 and its converse: some flip of a quiet state with floor(n/6) runs of ones ends on a cycle that is not quiet iff n = 0, 5 (mod 6) | n = 8..70 | `quiet37.txt` |
| the closed classes and their codes: k* = 0 or not | n = 8..30, from the one-flip graphs of 15 December 2026 (`proofs_open_c/out/g1/`) | `test_37.py` |
| the value of k* | n = 8..22, from `data/ring_size/mechanisms.csv` | `test_37.py` |

Lemma 4 has no test here; the verification tested it, as well as the table for m = 2 with code of its own (`verify_37/`).

For n = 8, 9, 10 the last two lines are the source of Theorem 1; there k_010 and k_101 are the only indices that are not 0, by the codes of the closed class, and k* = 1. The cycles of the closed class are quiet there: if no state of a cycle other than {**0**, **1**} contains 010 or 101, all runs have length at least 2; a run 000 would give 010 one step later; and a run
00 gives no run of ones, so the number of runs of ones would drop, which is impossible on a cycle.

Computed, not proved (n = 8..30, `verify_37/out/graph37.txt`): with m = floor(n/6), the quiet cycles in the closed class are exactly those with m and m - 1 runs of ones if n = 1, 2, 3 or 5 (mod 6), those with m if n = 4 (mod 6), and those with m, m - 1 and m - 2 if n = 0 (mod 6); zero runs of ones stand for the cycle {**0**, **1**}.

## 9. What this does not say

* Which cycles are selected, completely: Theorem 1(c) names a part of them, the last paragraph of Section 8 says what the computation shows.
* Nothing about the constant a in rho ~ a eps^(k*) log(1/eps), and nothing about other rules than 37 and 91.
* Literature: three web searches on 22 December 2026, after the proof was written ("elementary cellular automaton "rule 37" localized structures defects period-3 background finite ring cycles"; "Wolfram "A New Kind of Science" "rule 37" localized structures note background repetition particles"; "cellular automaton rule 37 transient length
  domain walls annihilation "rule 37" elementary class 2 periodic ring size mod 6"). That the fixed points of rule 37 are the rotations of (001)^(n/3), for 3 | n only, is stated by Donoso-Leiva, Goles, Rios-Wilson and Sene (arXiv:2509.07797v2, Section 3.3.1; only what concerns this rule was read). No statement on noise for this rule on finite rings and none on
  the remainder of n mod 6 was found. Nothing is claimed about novelty.

## 10. Weakest steps (named by the author)

1. The cases (ii) and (iii) in the proof of Lemma 2, with empty O-intervals and several full intervals at once.
2. Part (c) of the proof of Lemma 3, the way around the ring.
3. In Section 5, that the table is complete and that the assumptions of Lemma 6 hold in each line.

## 11. After the verification (22 December 2026)

`VERIFICATION_37.md` found no error and no gap in a proof, and ten findings (U1 to U10). It also checked Theorem 1(c), which was not in the version that it read (it had the text as an addition), with one finding (A1) and two remarks. All are worked in:

| finding | change |
|---|---|
| U1, U2 | the paragraph "Why the remainder mod 6 decides" |
| U3 | the row on Lemma 2 in Section 0 |
| U4 | Lemma 6 and its use in Section 5: "constant or" |
| U5 | the text before the displays in the proof of Lemma 7 |
| U6 | Section 8: why the selected cycles are quiet for n = 8, 9, 10 |
| U7, U8 | `flips37.py`: all times of Lemma 8; two labels; one sentence in Section 8 |
| U9 | tests for the last column of the table, for m = 2, for the moves of the excess and the last flips, and for the words of the statements; what has no test is named in Section 8 |
| U10, remark 1 | Sections 8 and 9 |
| A1, remark 2 | Theorem 1(c) and its proof are in Sections 0 and 7, in the stronger form of remark 2 (K contains the quiet cycles with floor(n/6) runs of ones for every n >= 11); Section 1 |

The line numbers in the report refer to the version before these changes, except in its Section 8: there the same session read the changed text, too, with no new finding.

## 12. After the second reading (23 December 2026)

A session of Claude Opus 5.6 read this document a second time, statement by statement, before it opened `VERIFICATION_37.md`, and tested it with programs of its own: `SECOND_READING_37.md`, with its programs and outputs in
`second_reading_37/`. It found no wrong statement and no gap in a proof. Its two findings are minor:

| finding | place | change |
|---|---|---|
| O1 (a range without its lower end) | the paper, Section 6.2, "Class 37" | "Computed for 8 <= n <= 30" instead of "Computed up to n = 30"; nothing changed in this document |
| O2 (a reference out of date) | "Starting point" | Section 6.2 of the paper "as it stood before this proof" |

The changes were made by Claude in the conversation that started the reading, not by the reading session. A separate session then read the changes (`SECOND_READINGS_CHECK.md` in the repository root); what was changed after that was not read again.

Claude
