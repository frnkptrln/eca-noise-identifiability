# Class 35: conjectured statement, written before the proof

Written 2026-12-08 13:35 CET (file timestamp; not edited afterwards — later corrections go into PROOF_35.md).

State of knowledge at the time of writing: the one-flip graph of rule 35 was recomputed with
`scripts/eca.py` for n = 3..16 (unique closed class at every n; it misses the code 101 exactly at
n = 3, 6, 9, 12, 15), the run map below had been derived by hand, and a proof outline existed, but no
lemma had been checked by a script yet.

Notation. Rule 35: f(a,b,c) = 1 iff b = 0 and (a,c) != (1,0). For a state x on the ring Z_n let
kappa(x) be the number of maximal runs of ones (0 for the two constant states).
S = non-constant states that do not contain the code 101.
W = states that contain neither 11 nor 000 (cyclic words over the blocks 10 and 100).

Conjecture 35 (all n >= 3).
(C1) kappa(Fx) = kappa(x) for every non-constant x.
(C2) The periodic states are exactly 0^n, 1^n, the states of S and the states of W; F^2 = sigma on S
     and F = sigma^{-1} on W.
(C3) A periodic state contains 101 iff 3 kappa(x) > n.
(C4) The one-flip graph G1 has a unique closed class, and it is
     K = { cycles C with kappa(C) <= ceil(n/3) }.  Hence (Theorem A) Sel = K and gamma_min = m - 1.
     The cycles that are not selected are exactly the cycles of words over 10 and 100 with at least
     a0 + 3 blocks 10, where a0 = 3 ceil(n/3) - n.
(C5) k* = 1 if 3 | n and k* = 0 if 3 does not divide n (n >= 4); for 3 | n the only code with
     k_v > 0 is 101 when n >= 6, and k_101 = 1.
(C6) The same values of k* hold for rules 49, 59, 115 (the class of rule 35).
