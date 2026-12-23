/* orbit30v.c -- the orbits of Section 5 of PROOF_30.md: from e_0, from the flips of (11100)^(n/5) at the cells 0, ..., 4 and of w at the cells 0, ..., 11.  For every start: the length of the cycle on which the orbit ends, all codes on the
 * whole cycle, the least period of its states, a number for the cycle (the same number = the same cycle, not only the same length).
 * Method: Brent's method for the first orbit; then the states of the cycle with (x * C) >> 52 == 0 (all its states, if its length is at most 2^20) are stored with the number of the cycle.
 * A later orbit that meets a stored state ends on that cycle; otherwise Brent's method closes it, and the state found is looked up as well: only if it is not stored, the cycle gets a new number.
 * Formula (1) is used for speed and compared with the rule number (r30.h) on 1000000 random states first.   usage: orbit30v n [first | all] */
#include "r30.h"
#include <time.h>
static inline u64 G(u64 x){ u64 l=(x<<1)|(x>>(n-1)), r=(x>>1)|(x<<(n-1)); return (l^(x|r))&MASK; }
#define C 0x9E3779B97F4A7C15ULL
#define TB 23
static u64*tab; static uint8_t*who; static long used;
static inline int special(u64 x){ return (x*C)>>52==0; }
static void put(u64 x,int c){ u64 k=(x*0xD6E8FEB86659FD93ULL)>>(64-TB); while(who[k]&&tab[k]!=x) k=(k+1)&((1UL<<TB)-1); if(!who[k]){ tab[k]=x; who[k]=(uint8_t)c; if(++used>(3L<<TB)/4){ printf("table full\n"); exit(4); } } }
static int get(u64 x){ u64 k=(x*0xD6E8FEB86659FD93ULL)>>(64-TB); while(who[k]){ if(tab[k]==x) return who[k]; k=(k+1)&((1UL<<TB)-1); } return 0; }
static u64 pat(const char*s,int p){ u64 z=0; for(int i=0;i<n;i++) if(s[i%p]=='1') z|=1ULL<<i; return z; }
int main(int argc,char**argv){ ring(atoi(argv[1])); int first= argc>2&&!strcmp(argv[2],"first"); tab=malloc(8UL<<TB); who=calloc(1UL<<TB,1); u64 r=88172645463325252ULL; for(int i=0;i<1000000;i++){ r^=r<<13; r^=r>>7; r^=r<<17; u64 x=(r>>3)&MASK; if(F(x)!=G(x)){ printf("formula (1) wrong\n"); return 5; } }
    u64 st[20]; char nm[20][24]; int k=0; st[k]=1; strcpy(nm[k++],"e_0"); if(n%5==0) for(int j=0;j<5;j++){ st[k]=pat("11100",5)^(1ULL<<j); sprintf(nm[k++],"Q flip %d",j); } if(n%12==0) for(int j=0;j<12;j++){ st[k]=pat("111110000100",12)^(1ULL<<j); sprintf(nm[k++],"w flip %d",j); }
    long len[20]; int cod[20],pe[20],nc=0; clock_t t0=clock();
    for(int s=0;s<k;s++){ if(per(st[s])!=n) return 6; u64 t=st[s],h=G(t); long pw=1,l=1,steps=1; int id=0; while(t!=h){ if(pw==l){ t=h; pw*=2; l=0; } if(special(h)&&used&&(id=get(h))) break; h=G(h); l++; steps++; }
        if(!id) id=get(h);
        if(!id){ id=++nc; len[id]=l; int c=0; u64 z=h; long m=0,sp=0; do{ if(c!=255) c|=codes(z); if(l<=1<<20||special(z)){ put(z,id); sp++; } z=G(z); m++; }while(z!=h); if(m!=l||!sp) return 7; cod[id]=c; pe[id]=per(h); steps+=l; }
        int c=cod[id]; printf("n=%d %s: ends on cycle no. %d, length %ld, %s, least period of its states %d (%ld steps, %.0f s)\n",n,nm[s],id,len[id],c==255?"all eight codes":"NOT all codes",pe[id],steps,(double)(clock()-t0)/CLOCKS_PER_SEC); fflush(stdout); if(first&&s==1) break; }
    return 0; }
