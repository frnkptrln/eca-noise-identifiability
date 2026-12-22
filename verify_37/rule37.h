/* Rule 37 on a ring of n <= 64 cells; bit i of the word is the cell i.  The rule enters by its number only.
   Written for VERIFICATION_37.md from the definitions, before proofs_37/scripts, proofs_37/out and test_37.py were opened. */
#ifndef RULE37_H
#define RULE37_H
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define RULE 37
typedef uint64_t u64; typedef uint32_t u32;
static int n; static u64 M;
static inline void setn(int k){ n=k; M = k==64? ~0ull : (1ull<<k)-1; }
static inline u64 lft(u64 x){ return ((x<<1)|(x>>(n-1)))&M; }              /* bit i of lft(x) is the cell i-1 */
static inline u64 rgt(u64 x){ return ((x>>1)|(x<<(n-1)))&M; }              /* bit i of rgt(x) is the cell i+1 */
static inline u64 F(u64 x){ u64 a=lft(x),c=rgt(x),y=0; for(int v=0;v<8;v++) if((RULE>>v)&1) y|=((v&4)?a:~a)&((v&2)?x:~x)&((v&1)?c:~c); return y&M; }
static inline int cel(u64 x,long i){ i%=n; if(i<0) i+=n; return (int)((x>>i)&1); }
static u64 Fslow(u64 x){ u64 y=0; for(int i=0;i<n;i++) if((RULE>>(4*cel(x,i-1)+2*cel(x,i)+cel(x,i+1)))&1) y|=1ull<<i; return y; }
static inline int codes(u64 x){ u64 a=lft(x),c=rgt(x); int m=0; for(int v=0;v<8;v++) if(((v&4)?a:~a)&((v&2)?x:~x)&((v&1)?c:~c)&M) m|=1<<v; return m; }
static inline int runs1(u64 x){ return __builtin_popcountll(x&~lft(x)); }   /* number of runs of ones (0 for a constant state) */
/* quiet, Section 2: constant, or all runs of zeros have length >= 4 and all runs of ones have length >= 2 */
static int quiet(u64 x){ if(x==0||x==M) return 1; int s=0; while(cel(x,s)==cel(x,s-1)) s++; int i=0; while(i<n){ int c=cel(x,s+i),l=0; while(i<n&&cel(x,s+i)==c){ l++; i++; } if(l<(c?2:4)) return 0; } return 1; }
/* a state of the cycle on which the orbit of x ends (Brent) */
static u64 endstate(u64 x){ u64 p=1,l=1,t=x,h=F(x); while(t!=h){ if(p==l){ t=h; p*=2; l=0; } h=F(h); l++; } return h; }
static int cyclequiet(u64 x){ u64 y=x; do{ if(!quiet(y)) return 0; y=F(y); }while(y!=x); return 1; }
static void selftest(void){ for(int k=3;k<=12;k++){ setn(k); for(u64 x=0;x<=M;x++) if(F(x)!=Fslow(x)){ puts("F wrong"); exit(1); } } if(RULE!=((1<<0)|(1<<2)|(1<<5))){ puts("rule"); exit(1);} }
static void pr(u64 x){ for(int i=0;i<n;i++) putchar('0'+cel(x,i)); }
#endif
