/* close45.c -- orbits of rule 45 up to rotation, by distinguished states.  Two different states have the same image only if they vanish on a parity class or are alternating (Lemma 3.6 of the paper, mirrored; states45.c).  So an orbit can
 * enter a cycle, up to rotation, only at the image of such a state, and the cycle contains one.  It is enough to look at the states that vanish on a parity class, about one step in 2^(n/2-1),
 * and at the starting state (which may itself lie on a cycle that nothing enters).  There the program checks whether the
 * period is halved (condition of Section 5 of PROOF_45.md) and whether the state is a rotation of an earlier one; then the orbit is closed up to rotation and no halving can come any more.
 * usage: close45 n seeds [CAP]   the two seeds e_0 and 1 + e_0; at most CAP steps (then a negative number of steps is printed)
 *        close45 n SAMPLES       random states of period n: share with a halving before closing, steps, against the counting model with rotation */
#include "r45.h"
#include <math.h>
static u64*tab,TS; static uint32_t*slot; static long used; static void clear(void){ for(long i=0;i<used;i++) tab[slot[i]]=0; used=0; }
static int seen(u64 c){ u64 k=c*0x9E3779B97F4A7C15ULL>>(64-22); while(tab[k]){ if(tab[k]==c) return 1; k=(k+1)&(TS-1); } tab[k]=c; slot[used]=(uint32_t)k; if(++used>(long)(TS*3/4)){ printf("table full\n"); exit(4); } return 0; }
static u64 canon(u64 x){ u64 b=x; for(int j=1;j<n;j++){ u64 y=rot(x,j); if(y<b) b=y; } return b; }
static inline u64 G(u64 x){ u64 l=((x<<1)|(x>>(n-1))), r=((x>>1)|(x<<(n-1))); return (l^(x|~r))&MASK; }         /* formula (1); compared with the rule number below */
static u64 rng=0x9E3779B97F4A7C15ULL; static u64 rnd(void){ rng^=rng<<13; rng^=rng>>7; rng^=rng<<17; return rng*2685821657736338717ULL; }
static u64 E,O;
/* returns the number of halvings; steps until closed up to rotation in *st, distinguished states in *ds, first halving in *fh */
static int run(u64 x,long*st,long*ds,long*fh,int stop1,long cap){ clear(); int h=0; u64 x0=x; *ds=0; *fh=-1; long s=0; int p=per(x); if((x&E)==0||(x&O)==0) goto look;
    for(;;){ x=G(x); s++; if(x==x0||s>=cap){ *st=x==x0?s:-s; return h; } if((x&E)&&(x&O)) continue;
        look: if(x==0||x==MASK){ *st=s; return h; }
        ++*ds; if(seen(canon(x))){ *st=s; return h; }
        u64 y=G(x); int q=per(y); if(2*q==p){ h++; if(*fh<0) *fh=s; if(stop1){ *st=s; return h; } } p=q; } }
int main(int argc,char**argv){ ring(atoi(argv[1])); TS=1ULL<<22; tab=calloc(TS,8); slot=malloc(4*TS); E=0x5555555555555555ULL&MASK; O=E<<1&MASK; for(int i=0;i<1000000;i++){ u64 x=rnd()&MASK; if(F(x)!=G(x)) return 5; }
    long st,ds,fh; if(!strcmp(argv[2],"seeds")){ long cap= argc>3? atol(argv[3]) : (long)4e15; for(int s=0;s<2;s++){ int h=run(s?MASK^1:1,&st,&ds,&fh,0,cap); printf("n=%d %s: halvings %d, closed up to rotation (or constant) after %ld steps = %.3f * 2^(3n/4)/sqrt(n), distinguished states %ld\n",n,s?"1+e_0":"e_0",h,st,st*sqrt(n)/pow(2,0.75*n),ds); fflush(stdout); } return 0; }
    long S=atol(argv[2]),cnt=0,hs=0; double sum=0; for(long i=0;i<S;i++){ u64 x=(rnd()>>1)&MASK; if(per(x)!=n) continue; cnt++; hs+=run(x,&st,&ds,&fh,1,(long)4e12)>0; sum+=st; }
    double q=exp(1.0/n)*sqrt(M_PI/n)*erfc(1/sqrt(n)); printf("n=%d: random states %ld, period halved before closing %.3f; model with rotation, integral of 2 exp(-2t - n t^2): %.3f; mean steps in units of 2^(3n/4): %.3f (model %.3f)\n",n,cnt,(double)hs/cnt,q,sum/cnt/pow(2,0.75*n),q/2); return 0; }
