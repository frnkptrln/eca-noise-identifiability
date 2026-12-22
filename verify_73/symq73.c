/* symq73.c -- the odd states of the ring of n = 2N cells, N even, that are fixed by i -> -i and have the cells 0 and N in the class of the ZEROS (the odd cells are the base class): depth by F, up to 64.
 * tree73.cpp and symbrute73.c have the other kind, with the cell 0 in the base class, which is the case of Section 6.6 of PROOF_73.md.   usage: symq73 N */
#include "r73.h"
#define B(x,i) (int)((x)>>((((i)%n)+n)%n)&1)
int main(int c,char**v){ int N=atoi(v[1]); ring(2*N); int h=N/2; long tot=0,nd[65]={0},none=0; /* p cells 1,3,..,N-1 (h of them), q cells 0,2,..,N (h+1) */
 for(u64 a=0;a<(1ULL<<h);a++){ u64 P=0; for(int j=0;j<=h;j++){ int l= j==0? (a&1) : (int)(a>>(j-1)&1), r= j==h? (int)(a>>(h-1)&1) : (int)(a>>j&1); if(l&&r) P|=1ULL<<j; }
  u64 w=P; for(;;){ u64 x=0; for(int j=0;j<h;j++) if(a>>j&1){ x|=1ULL<<(2*j+1); x|=1ULL<<(n-2*j-1); } for(int j=0;j<=h;j++) if(w>>j&1){ x|=1ULL<<(2*j); x|=1ULL<<((n-2*j)%n); }
    if(x&&x!=MASK){ tot++; int d=0; u64 y=x; while(y&&d<64){ y=F(y); d++; } if(y) none++; else nd[d]++; } if(!w) break; w=(w-1)&P; } }
 int mx=0; for(int d=1;d<=64;d++) if(nd[d]) mx=d; printf("n=%d: states symmetric about cells of the other class %ld, by depth:",n,tot); for(int d=1;d<=mx;d++) printf(" %ld",nd[d]); printf("; largest depth %d; others %ld; depth of 1+e_0: ",mx,none); u64 y=MASK^1; int d=0; while(y&&d<1000){ y=F(y); d++; } if(y) printf("none within 1000\n"); else printf("%d\n",d); return 0; }
