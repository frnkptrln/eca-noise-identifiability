/* lemmas26.c -- Lemmas 1, 2, 3 of PROOF_26_all.md.
 *   lemmas26 all n          every state of the ring of n cells
 *   lemmas26 rnd n N seed   N random states: words cut from random domain lengths (short ones often) and random free cells
 * Lemma 1: U u rebuilt from the domains (a),(b) against the rule.  Lemma 2: chi, p; if chi stays, one source in every
 * domain, namely its first one; (4), also tested without the hypothesis on chi.  Corollary.  Formula (3).
 * Lemma 3: every flip of every state with p = 0: p(U y) <= 2; for even n, chi(x) = 0: p(y) <= 1; largest p(y), p(U y). */
#include "rule26.h"
static long bad=0, nst=0, neqchi=0, neqp=0, nkill=0, nkilleq=0, nk4nochi=0, n0=0, nfl=0, hist[8], histU[8]; static int maxpy=0,maxpUy=0,maxpy0=0;
#define FAIL(what,x) do{ if(bad<20) printf("FAIL %s n=%d x=%llx\n",what,n,(unsigned long long)(x)); bad++; }while(0)
static void lemma12(u64 u){
    Dom D,E; dom(u,&D); u64 w=U(u); dom(w,&E); nst++;
    int c1,p1; chip(u,&c1,&p1); if(c1!=D.c||p1!=D.p) FAIL("chip",u);
    if(u && ((D.c^n)&1)) FAIL("(3)",u);
    if(D.c==0){ if(E.c||E.p) FAIL("chi=0",u); if(has111(u)) FAIL("111 with chi=0",u); return; }
    int sum=0; for(int i=0;i<D.c;i++){ sum+=D.d[i]; if(!(D.d[i]&1)) FAIL("even length",u); }
    if(sum!=n) FAIL("sum of lengths",u);
    /* Lemma 1 */
    u64 r=0; int killed[64];
    for(int i=0;i<D.c;i++){ int s=D.s[i], d=D.d[i];
        for(int o=1;o<d;o+=2) if(u>>((s+o)%n)&1) FAIL("odd offset",u);
        for(int o=2;o<d;o+=2) if(((u>>((s+o)%n))^(u>>((s+o-2)%n)))&1) r|=1ULL<<((s+o)%n);
        int nx=(i+1)%D.c; int k=(d==1)&&((u>>((s+n-1)%n))&1); killed[nx]=k; if(!k) r|=1ULL<<D.s[nx];
        if(k){ nkill++; if(!(u>>((s+n-1)%n)&1)||!(u>>s&1)||!(u>>((s+1)%n)&1)) FAIL("111 at a kill",u); } }
    if(r!=w) FAIL("Lemma 1",u);
    if(E.c>D.c) FAIL("chi grows",u);
    if(E.p>D.p) FAIL("p grows",u);
    if(D.p==0){ if(E.c!=D.c||E.p) FAIL("Corollary",u); for(int i=0;i<D.c;i++) if(E.s[i]!=D.s[i]) FAIL("Corollary sources",u); if(has111(u)) FAIL("domain state with 111",u); }
    if(E.c==D.c){ neqchi++;
        u64 src=0; for(int i=0;i<E.c;i++) src|=1ULL<<E.s[i];
        for(int i=0;i<D.c;i++){ int cnt=0,firstone=-1,firstsrc=-1; for(int o=0;o<D.d[i];o++){ int j=(D.s[i]+o)%n; if((w>>j&1)&&firstone<0) firstone=o; if(src>>j&1){cnt++; if(firstsrc<0) firstsrc=o;} }
            if(cnt!=1||firstone!=firstsrc) FAIL("one source per domain",u); } }
    if(E.p==D.p && D.p>0){ int e=(E.c==D.c); if(e) neqp++;
        for(int i=0;i<D.c;i++) if(D.d[i]==1 && killed[(i+1)%D.c]){ int k=(i+1)%D.c; if(e) nkilleq++; else nk4nochi++;
            int ones=0; for(int o=0;o<D.d[k];o++) ones+=(w>>((D.s[k]+o)%n))&1;
            if(D.d[k]<3||ones!=1||!((w>>((D.s[k]+D.d[k]-1)%n))&1)) FAIL("(4)",u); } }
}
static void lemma3(u64 x){
    int c,p; chip(x,&c,&p); if(p) return; n0++;
    for(int j=0;j<n;j++){ u64 y=x^(1ULL<<j); int cy,py,cu,pu; chip(y,&cy,&py); chip(U(y),&cu,&pu); nfl++;
        hist[py&7]++; histU[pu&7]++;
        if(py>maxpy) maxpy=py;
        if(pu>maxpUy) maxpUy=pu;
        if(pu>2) FAIL("Lemma 3(a)",y);
        if(c==0){
            if(py>maxpy0) maxpy0=py;
            if(!(n&1)&&n>=4&&py>1) FAIL("Lemma 3(b)",y); } }
}
static u64 seed; static u64 rnd(void){ seed^=seed<<13; seed^=seed>>7; seed^=seed<<17; return seed*0x2545F4914F6CDD1DULL; }
static u64 randomstate(int pshort){            /* random odd lengths, random free cells, random rotation */
    for(;;){ int pos=0; u64 x=0; while(pos<n){ int d=1; if((int)(rnd()>>33)%100>=pshort){ d=3; while((rnd()>>40&3)!=0) d+=2; } if(pos+d>n) break;
            x|=1ULL<<pos; for(int o=2;o<d;o+=2) if(rnd()>>50&1) x|=1ULL<<(pos+o); pos+=d; }
        if(pos==n) return rot(x,(int)(rnd()%n)); }
}
int main(int argc,char**argv){
    ring(atoi(argv[2]));
    if(!strcmp(argv[1],"all")) for(u64 x=0;x<=MASK;x++){ lemma12(x); lemma3(x); }
    else { long N=atol(argv[3]); seed=0x9E3779B97F4A7C15ULL^(atol(argv[4])*1000003+n);
        for(long i=0;i<N;i++){ int m=i%5; u64 x=randomstate(m==0?0:m==1?10:m==2?30:m==3?50:70); lemma12(x); lemma3(x);
            for(int t=0;t<8;t++){ x=U(x); lemma12(x);} } }
    printf("n=%d %s: states %ld, kills %ld; chi stays %ld, chi and p>=1 stay %ld (kills in these %ld; p stays, chi drops, kills %ld); states with p=0 %ld, flips %ld, p(y) 0..3: %ld %ld %ld %ld, p(Uy): %ld %ld %ld %ld; max p(y) %d, max p(Uy) %d, max p(y) for chi(x)=0: %d; failures %ld\n",
        n,argv[1],nst,nkill,neqchi,neqp,nkilleq,nk4nochi,n0,nfl,hist[0],hist[1],hist[2],hist[3],histU[0],histU[1],histU[2],histU[3],maxpy,maxpUy,maxpy0,bad);
    return bad!=0;
}
