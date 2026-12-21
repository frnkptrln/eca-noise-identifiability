/* random26.c -- Theorem 4 with the internals of its proof on cycles of large rings (32 <= n <= 63).
 *   random26 rnd n N seed    N random states (random odd lengths, several densities of short domains, random free cells), followed to
 *                            their cycles; every cycle reached with p >= 1 is analysed (theorem4.h); a cycle with p = 0 must not contain 111
 *   random26 all n [reps]    for every (a, M, p) that Theorem 4 allows on n cells: states built from the numbers L_1, ..., L_p (random
 *                            compositions of M(2^a+1) into p numbers 2^a * odd) and a phase; they must be periodic and are analysed;
 *                            then 1 to 4 random cells of such a state are flipped and the cycle that is reached is analysed */
#include "theorem4.h"
static u64 seed; static u64 rnd(void){ seed^=seed<<13; seed^=seed>>7; seed^=seed<<17; return seed*0x2545F4914F6CDD1DULL; }
static u64 randomstate(int pshort){
    for(;;){ int pos=0; u64 x=0; while(pos<n){ int d=1; if((int)(rnd()>>33)%100>=pshort){ d=3; while((rnd()>>40&3)!=0) d+=2; } if(pos+d>n) break;
            x|=1ULL<<pos; for(int o=2;o<d;o+=2) if(rnd()>>50&1) x|=1ULL<<(pos+o); pos+=d; }
        if(pos==n) return rot(x,(int)(rnd()%n)); } }
static u64 oncycle(u64 x,long*tr){ u64 s=x,y=F(x); long pw=1,l=1,t=1; while(s!=y){ if(l==pw){ s=y; pw*=2; l=0; } y=F(y); l++; t++; if(t>200000000L){ puts("too long"); exit(1);} } *tr=t; return y; }
/* the state with the given L: short domain S_1 at the cell 0, last jump phi steps ago; S_(i+1) is the next one behind S_i and jumps over each long
 * domain L_i steps after S_i did.  Behind S_i lie the long domains that S_i has passed and S_(i+1) has not. */
static u64 build(int a,int M,int p,const int*L,int phi){
    int r=1<<a,d=2*r+1,pos=0,placed=0; u64 x=0; long ph=phi;         /* ph = time since the last jump of S_i */
    for(int i=0;i<p;i++){ x|=1ULL<<(((pos%n)+n)%n); int m=0; 
        while(L[i]-ph-(long)m*(r+1)>0){ int b=pos-d; b=((b%n)+n)%n; x|=1ULL<<b; long tau=ph+(long)m*(r+1); for(int k=1;k<=r;k++) if(binodd(tau,k)) x|=1ULL<<((b+2*k)%n); pos=b; m++; }
        placed+=m; pos=((pos-1)%n+n)%n;
        /* S_(i+1) jumped over the domain directly to its left (the first one that it has passed) at time (jump of S_i over it) + L_i */
        ph=ph+(long)m*(r+1)-L[i]; }
    if(placed!=M||pos!=0){ FAIL("build: number of long domains",x); }
    return x; }
int main(int argc,char**argv){
    ring(atoi(argv[2])); long pc=0,zero=0,maxtr=0,per; 
    if(!strcmp(argv[1],"rnd")){ long N=atol(argv[3]); seed=0x9E3779B97F4A7C15ULL^(atol(argv[4])*7919+n);
        for(long i=0;i<N;i++){ int q=i%5; long tr; u64 y=oncycle(randomstate(q==0?0:q==1?15:q==2?35:q==3?55:75),&tr); if(tr>maxtr) maxtr=tr; int c,p; chip(y,&c,&p);
            if(p){ pc++; analyse(y,&per); } else { zero++; if(c) { Dom D; dom(y,&D); u64 z=y; for(int t=0;t<100;t++){ if(has111(z)) FAIL("p=0 and 111",y); z=F(z); int c2,p2; chip(z,&c2,&p2); if(c2!=c||p2) FAIL("p=0 not constant",y); } } } }
        printf("n=%d: %ld random states; end on a cycle with p=0: %ld, with p>=1 (all analysed): %ld; longest run of Brent's algorithm %ld;",n,N,zero,pc,maxtr);
    } else { int reps=argc>3?atoi(argv[3]):40; int kinds=0; long built=0,pert=0,pertp=0; seed=12345+n; printf("n=%d:",n);
        for(int a=0;a<6;a++) for(int M=1;M*((2<<a)+1)<n;M++){ int r=1<<a,p=n-M*(2*r+1); if(a==0? (p&1) : (M%r||((M>>a)-p)%2)) continue; int tot=M*(r+1)/r; if(p<1||tot<p) continue;
            kinds++; for(int rep=0;rep<reps;rep++){ int L[64]; int e=(tot-p)/2; for(int i=0;i<p;i++) L[i]=1; for(int i=0;i<e;i++) L[rnd()%p]+=2; for(int i=0;i<p;i++) L[i]*=r;
                int phi=(int)(rnd()%(r+1)); u64 x=build(a,M,p,L,phi); built++; u64 w=x; for(int k=0;k<r+1;k++) w=F(w); if(w!=rot(x,r)) FAIL("built state: F^(r+1) = sigma^r",x); else { int c,q; chip(x,&c,&q); if(q!=p||c!=p+M) FAIL("built state: p, chi",x); analyse(x,&per); }
                for(int g=0;g<25;g++){ u64 y=x; int f=1+(int)(rnd()%4); while(f--) y^=1ULL<<(rnd()%n); long tr; y=oncycle(y,&tr); int c,q; chip(y,&c,&q); pert++; if(q) pertp++; analyse(y,&per); } } }
        printf(" %d triples (a,M,p) allowed by Theorem 4 with p <= M(2^a+1)/2^a, %ld states built from random L_1..L_p, all periodic and analysed; %ld perturbed ones, %ld of them end on a cycle with p>=1, all analysed;",kinds,built,pert,pertp); }
    printf(" kinds (a,M,p):"); for(int i=0;i<nk;i++) printf(" (%d,%d,%d)x%ld",kind[i].a,kind[i].M,kind[i].p,kind[i].cycles); printf("; jumps followed %ld, failures %ld\n",njump,bad); return bad!=0;
}
