/* r73.h -- own implementation for rule 73, written from Section 2 of the paper (global map, codes) and from the definitions of
 * run, wall and window in Section 2 of PROOF_73.md.  The rule enters by its number only
 * (73, or another one with -DRULE=...).  Bit i of a word is the cell i. */
#ifndef RULE
#define RULE 73
#endif
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t u64;
static int n; static u64 MASK;
static void ring(int m){ n=m; MASK=(m==64)?~0ULL:((1ULL<<m)-1); }
static inline u64 rot(u64 x,int k){ k%=n; if(k<0) k+=n; return k? ((x<<k)|(x>>(n-k)))&MASK : x; }        /* cell i goes to cell i+k */
static inline u64 F(u64 x){ u64 a=rot(x,1), b=x, c=rot(x,n-1), y=0;                                       /* a = left, c = right neighbour */
    for(int v=0;v<8;v++) if((RULE>>v)&1) y|=((v&4)?a:~a)&((v&2)?b:~b)&((v&1)?c:~c);
    return y&MASK; }
__attribute__((unused)) static inline int codes(u64 x){ u64 a=rot(x,1), b=x, c=rot(x,n-1); int k=0;
    for(int v=0;v<8;v++) if((((v&4)?a:~a)&((v&2)?b:~b)&((v&1)?c:~c))&MASK) k|=1<<v;
    return k; }
/* first cells of the walls: runs of exactly two ones, 0 1 1 0 */
static inline u64 walls(u64 x){ return x & rot(x,n-1) & ~rot(x,1) & ~rot(x,n-2) & MASK; }
/* window lengths in cyclic order (cells between consecutive walls); returns the number of walls */
__attribute__((unused)) static int windows(u64 x,int*L,int*first){ u64 w=walls(x); int q[64],k=0; for(int i=0;i<n;i++) if(w>>i&1) q[k++]=i;
    for(int i=0;i<k;i++){ int d=q[(i+1)%k]-q[i]; if(d<=0) d+=n; L[i]=d-2; if(first) first[i]=(q[i]+2)%n; }
    return k; }
