/* sft_brute.c -- an independent enumeration for poor_sft.py: all words u of length m = 2d + 3 whose pyramid under
 * rule 22 (row 0 = u, row t+1 = the rule applied to row t, two cells shorter) has no occurrence of the code in the
 * rows 0..d.  Every word of length m is tested by itself; nothing is built up from shorter words.
 * Usage: sft_brute CODE D      (CODE = three digits, e.g. 101; m <= 33)
 * Output: the number of such words and the sum and the exclusive-or of the words (as integers, first letter =
 * highest bit), then, with a third argument, the words themselves.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc, char **argv){
    if (argc < 3) return 1;
    int a = argv[1][0] - '0', b = argv[1][1] - '0', c = argv[1][2] - '0', d = atoi(argv[2]);
    int m = 2*d + 3; if (m > 33) return 1;
    uint64_t count = 0, sum = 0, xr = 0;
    for (uint64_t u = 0; u < (1ULL << m); u++){
        uint64_t row = u; int length = m, ok = 1;
        while (length >= 3){
            uint64_t left = row >> 2, mid = row >> 1, right = row, full = (1ULL << (length - 2)) - 1ULL;
            uint64_t hit = (a? left : ~left) & (b? mid : ~mid) & (c? right : ~right) & full;
            if (hit){ ok = 0; break; }
            row = (left ^ mid ^ right) & ~(left & mid & right) & full; length -= 2;
        }
        if (ok){ count++; sum += u; xr ^= u; if (argc > 3) printf("%llu\n", (unsigned long long)u); }
    }
    printf("code=%s d=%d m=%d allowed=%llu sum=%llu xor=%llu\n", argv[1], d, m, (unsigned long long)count, (unsigned long long)sum, (unsigned long long)xr);
    return 0;
}
