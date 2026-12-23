"""check_flip_u11.py -- for Theorem 8(b) of PROOF_22_all.md: one flip of a state of the cycle of type U11.

s = the repetition of 00001001111 on a ring of 88 cells, z = s + e_j for j = 0..10.  The program prints the number
of cells at which F^10(z) and F^10(s) differ (all of them lie in j-10..j+10), and whether F^10(z) is a rotation of a
repetition of 00001001111 or of 00001111001.  A flip with a positive number is one whose effect has not disappeared
after 10 steps; by Lemma II the orbit of z then does not end on a cycle of type U11 or U11'.
The values of F^10(z) at the cells j-10..j+10 depend on the cells j-20..j+20 of z only, so they are the same on
every ring of at least 41 cells on which s is defined.
Usage: python3 check_flip_u11.py
"""


def step(x):
    n = len(x)
    return tuple(1 if x[i - 1] + x[i] + x[(i + 1) % n] == 1 else 0 for i in range(n))


def necklace(x):
    return min(x[i:] + x[:i] for i in range(len(x)))


def main():
    n = 88
    s = tuple(int(ch) for ch in '00001001111' * 8)
    u11 = {necklace(tuple(int(ch) for ch in w * 8)) for w in ('00001001111', '00001111001')}
    a = s
    for _ in range(10):
        a = step(a)
    print("j  cells_that_differ_after_10_steps  all_inside_j-10..j+10  F^10(z)_is_a_state_of_type_U11_or_U11'")
    alive = []
    for j in range(11):
        z = list(s); z[j] ^= 1
        b = tuple(z)
        for _ in range(10):
            b = step(b)
        diff = [i for i in range(n) if a[i] != b[i]]
        inside = all(min((i - j) % n, (j - i) % n) <= 10 for i in diff)
        print(j, len(diff), inside, necklace(b) in u11)
        if diff:
            alive.append(j)
    print("flips whose effect has not disappeared after 10 steps: j =", alive)
    # the consequence of Lemma II on two rings: the cycles on which the orbits of the eleven flips end
    print()
    print("n  j  the orbit of s + e_j ends: in the zero state / on a cycle of type U11 or U11' / on another cycle (number of rotations of its states)")
    ok = True
    for n in (44, 55):
        k = n // 11
        s0 = tuple(int(ch) for ch in '00001001111' * k)
        types = {necklace(tuple(int(ch) for ch in w * k)) for w in ('00001001111', '00001111001')}
        for j in range(11):
            z = list(s0); z[j] ^= 1
            x, seen = tuple(z), set()
            while x not in seen:
                seen.add(x); x = step(x)
            if not any(x):
                kind = 'zero state'
            elif necklace(x) in types:
                kind = "type U11 or U11'"; ok = False
            else:
                kind = 'another cycle (%d rotations)' % len({x[r:] + x[:r] for r in range(n)})
            print(n, j, kind)
    print("no orbit ends on a cycle of type U11 or U11':", ok)


if __name__ == '__main__':
    main()
