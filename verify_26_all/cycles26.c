/* cycles26.c -- all cycles of rule 26 on n cells from all 2^n states (3 <= n <= 31), and on each of them Theorem 4 of
 * PROOF_26_all.md with the internals of its proof; then every single flip of every state with p = 0 (Lemma 8, Lemma 3).
 * usage: cycles26 n [noflips]
 * One byte per state: 0 = not seen, 255 = on the present path, else 1 + p of the cycle on which the orbit ends, +64 if that cycle
 * contains 111, +128 if the state itself is periodic. */
#include "theorem4.h"
static uint8_t *lab;
static double binom(int N,int K){ double r=1; if(K<0||K>N) return 0; for(int i=1;i<=K;i++) r=r*(N-K+i)/i; return r; }
int main(int argc,char**argv){
    ring(atoi(argv[1])); int flips=argc<3; u64 N=MASK+1; lab=calloc(N,1); if(!lab){ puts("memory"); return 2; }
    long ncyc=0,ncyc111=0,nper=0;
    for(u64 x=0;x<N;x++) if(!lab[x]){ u64 y=x; while(!lab[y]){ lab[y]=255; y=F(y); }
        int fin; if(lab[y]==255){ long L; fin=analyse(y,&L); ncyc++; nper+=L; if(fin&64) ncyc111++; u64 z=y; do{ lab[z]=fin|128; z=F(z); }while(z!=y); } else fin=lab[y]&127;
        for(y=x;lab[y]==255;y=F(y)) lab[y]=fin; }
    printf("n=%d: cycles %ld, periodic states %ld, cycles with 111 %ld, jumps followed %ld, failures %ld\n",n,ncyc,nper,ncyc111,njump,bad);
    for(int i=0;i<nk;i++){ int r=1<<kind[i].a; int odd=kind[i].M*(r+1)/r; double pred=(double)n*(r+1)/kind[i].p*binom((odd+kind[i].p)/2-1,kind[i].p-1);
        printf("   a=%d M=%d p=%d (chi %d): cycles %ld, states %ld, longest period %ld; count n(r+1)/p*C(.,.) = %.0f%s\n",kind[i].a,kind[i].M,kind[i].p,kind[i].M+kind[i].p,kind[i].cycles,kind[i].states,kind[i].maxper,pred,pred==kind[i].states?"":"  DIFFERENT"); if(pred!=kind[i].states) bad++; }
    printf("   numbers L_S seen:"); for(int L=1;L<4096;L++) if(Lseen[L]) printf(" %d(x%ld)",L,Lseen[L]); puts("");
    if(flips){ long n0=0,n0per=0,hit=0,hitper=0; int mp=0,mpU=0,mcyc=0; u64 wit=0; int wj=-1;
        for(u64 x=0;x<N;x++){ int c,p; chip(x,&c,&p); if(p) continue; int per=(lab[x]&128)!=0; n0++; n0per+=per; if(per&&(lab[x]&64)) FAIL("p=0 on a cycle with 111",x);
            for(int j=0;j<n;j++){ u64 y=x^(1ULL<<j); int q=lab[y]; int cy,py; chip(y,&cy,&py); if(py>mp) mp=py; int fp=(q&63)-1; if(fp>mcyc) mcyc=fp;
                if(py>1){ int cu,pu; chip(U(y),&cu,&pu); if(pu>mpU) mpU=pu; } else if(py>mpU) mpU=py;
                if(q&64){ hit++; if(per){ hitper++; if(wj<0){ wit=x; wj=j; } } if(fp!=1&&fp!=2) FAIL("p not 1 or 2 after a flip",x); } } }
        printf("   states with p=0: %ld (periodic %ld); flips that end on a cycle with 111: %ld (from periodic states %ld); max p after the flip %d, one step later %d, on the cycle %d; n in W: %d%s\n",n0,n0per,hit,hitper,mp,mpU,mcyc,inW(n),((hit>0)==inW(n)&&(hitper>0)==inW(n))?"":"  CONTRADICTION");
        if((hit>0)!=inW(n)||(hitper>0)!=inW(n)) bad++;
        if(wj>=0){ printf("   first witness (cell 0 first): "); for(int i=0;i<n;i++) putchar('0'+(int)(wit>>i&1)); printf(", flip of cell %d\n",wj); } }
    printf("   total failures %ld\n",bad); return bad!=0;
}
