/* route73.c -- the route of the proof of Theorem 1 with real flips, on rings where not all states can be listed: from the cycle of a random state, and from the uniform cycle with the seed that Section 6 takes,
 * to a tight cycle by the flips of Lemma 2 (at the first state of the cycle with (i) or (ii)), then by the moves of Lemma 3 to a T-cycle (Lemma 4(a)).  Every flip starts on a cycle; after it the cycle is found by Brent's method.
 * usage: route73 NMIN NMAX STATES_PER_RING     (3 <= n <= 63) */
#define main moves_main
#include "moves73.c"
#undef main
static u64 rng=88172645463325252ULL; static u64 rnd(void){ rng^=rng<<13; rng^=rng>>7; rng^=rng<<17; return rng*2685821657736338717ULL; }
static long longest=0;
static u64 tocycle(u64 x){ u64 t=x; long pw=1,l=0; for(;;){ x=F(x); l++; if(x==t){ if(l>longest) longest=l; return x; } if(l==pw){ t=x; pw*=2; l=0; } } }
static int tight(u64 x){ int L[64],w=windows(x,L,0); if(!w) return 0; for(int i=0;i<w;i++) if(L[i]>3) return 0; return 1; }
#define BB(i) (int)(x>>((((i)%n)+n)%n)&1)
int main(int argc,char**argv){ (void)argc; int lo=atoi(argv[1]),hi=atoi(argv[2]); long per=atol(argv[3]),allp=0,allf=0,cyc3=0;
    for(int m=lo;m<=hi;m++){ ring(m); int maxfl=0; long tot=0; count=0; long nowall=0,byuni=0; paths=0; long np0=npath;
        for(long s=-1;s<per;s++){ u64 x; int fl=0;
            if(s<0){ u64 e= m&1? (m%4==1?1:MASK^1) : m%8==0? MASK^1 : 1; x=tocycle(e); fl=1; if(!x||x==MASK){ FAIL("Proposition 5"); continue; } byuni++; }
            else { x=tocycle(rnd()&MASK); if(!x||x==MASK) continue; }
            if(!walls(x)) nowall++;
            while(!tight(x)){ u64 x0=x; int j=-1; do{ for(int i=0;i<n&&j<0;i++){ if(!BB(i-1)&&BB(i)&&BB(i+1)&&BB(i+2)) j=(i+2)%n; else if(!BB(i-1)&&BB(i)&&!BB(i+1)){ if(!BB(i+2)) j=(i+1)%n; else if(!BB(i-2)) j=(i-1+n)%n; } } if(j<0) x=F(x); }while(j<0&&x!=x0);
                if(j<0){ FAIL("Lemma 2: no state with (i) or (ii)"); break; }
                u64 w=walls(x); x=tocycle(x^1ULL<<j); fl++; if((walls(x)&w)!=w||walls(x)==w){ FAIL("Lemma 2: walls"); break; } }
            if(tight(x)&&n>=10) lemma4a(x); tot++; if(fl>maxfl) maxfl=fl; }
        allp+=tot; allf+=byuni; cyc3+=nowall; printf("n=%d: routes %ld (from the uniform cycle %ld, from a cycle without a wall %ld), most flips to a tight cycle %d, routes to a T-cycle %ld, failures %ld\n",n,tot,byuni,nowall,maxfl,npath-np0,bad); if(npath-np0!=tot) bad++; }
    printf("all: routes %ld, from the uniform cycle %ld, from a cycle without a wall %ld, longest cycle met %ld, at most %d moves of Lemma 3, failures %ld\n",allp,allf,cyc3,longest,maxmoves,bad); return bad!=0; }
