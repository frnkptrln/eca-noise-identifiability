/* r30.h -- own implementation for rule 30, written from Section 2 of the paper (global map, codes).  The rule enters by its number only (30, or another one with -DRULE=...).
 * Bit i of a word is the cell i.  Rings of 3 <= n <= 64 cells. */
#ifndef RULE
#define RULE 30
#endif
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t u64;
static int n; static u64 MASK;
static void ring(int m){ n=m; MASK= m==64? ~0ULL : (1ULL<<m)-1; }
static inline u64 rot(u64 x,int k){ k%=n; if(k<0) k+=n; return k? ((x<<k)|(x>>(n-k)))&MASK : x; }        /* cell i goes to cell i+k */
static inline u64 F(u64 x){ u64 a=((x<<1)|(x>>(n-1)))&MASK, b=x, c=((x>>1)|(x<<(n-1)))&MASK, y=0;        /* a = left, c = right neighbour */
    for(int v=0;v<8;v++) if((RULE>>v)&1) y|=((v&4)?a:~a)&((v&2)?b:~b)&((v&1)?c:~c);
    return y&MASK; }
__attribute__((unused)) static inline int codes(u64 x){ u64 a=((x<<1)|(x>>(n-1)))&MASK, b=x, c=((x>>1)|(x<<(n-1)))&MASK; int k=0;
    for(int v=0;v<8;v++) if((((v&4)?a:~a)&((v&2)?b:~b)&((v&1)?c:~c))&MASK) k|=1<<v;
    return k; }
__attribute__((unused)) static int per(u64 x){ for(int p=1;p<n;p++) if(n%p==0&&rot(x,p)==x) return p; return n; }      /* least period */
