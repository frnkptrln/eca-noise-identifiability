/* same45.c -- a second, independent check of the entry "the same cycle" in Section 5 of PROOF_45.md: marks every state of the cycle of e_0 in a bit field of 2^n bits and asks which rotations of the cycle of 1 + e_0 lie on it.
 * usage: same45 n STEPS      (n <= 32; STEPS >= the steps before the cycles are reached) */
#include "r45.h"
int main(int c,char**v){ (void)c; ring(atoi(v[1])); uint8_t*bm=calloc((MASK>>3)+1,1); long steps=atol(v[2]);
  u64 x=1; for(long t=0;t<steps;t++) x=F(x); u64 a=x; long L=0; do{ bm[x>>3]|=1<<(x&7); L++; x=F(x);}while(x!=a);
  u64 y=MASK^1; for(long t=0;t<steps;t++) y=F(y); u64 b=y; long M=0,common=0; do{ M++; common+=bm[y>>3]>>(y&7)&1; y=F(y);}while(y!=b);
  printf("n=%d: cycle of e_0: %ld states, cycle of 1+e_0: %ld states, common states: %ld; the second cycle moved by j cells is the first one for j =",n,L,M,common);
  for(int j=0;j<n;j++){ u64 r=rot(b,j); if(bm[r>>3]>>(r&7)&1) printf(" %d",j); } printf("\n"); return 0; }
