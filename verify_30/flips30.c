/* flips30.c -- the argument of Section 4 of PROOF_30.md: for x = {0}, the alternating states, the five states of Q and the twelve rotations of w (as far as n allows them) and y = x + e_j for every cell j of one period (every other flip is a rotation
 * of one of these): p(y) = n; the least period falls only by halves along the orbit of y (first 100000 steps; and at the end); where the orbit ends: codes on the cycle, least period of its states, {0}, an alternating state, Q, w.   usage: flips30 n */
#include "r30.h"
static u64 pat(const char*s,int p,int t){ u64 z=0; for(int i=0;i<n;i++) if(s[(i+t)%p]=='1') z|=1ULL<<i; return z; }
int main(int argc,char**argv){ (void)argc; ring(atoi(argv[1])); int k=0,bad=0,exc3,exc5; { int q=n; while(q%2==0) q/=2; exc3= q==3; exc5= q==5; } long cnt=0,toz=0,toalt=0,toq=0,tow=0,full=0; long lens[64],num[64]; int nl=0;
    const char*S[4]={"0","10","11100","111110000100"}; int P[4]={1,2,5,12};
    for(int f=0;f<4;f++) if(n%P[f]==0&&(f!=1||n>=4)&&(f!=2||n>=10)){ u64 x=pat(S[f],P[f],0); long fz=0,fq=0,fw=0,ff=0; for(int j=0;j<P[f];j++){ u64 y=x^(1ULL<<j); cnt++; k++;
        if(per(y)!=n) bad++;
        u64 t=y,h=F(y); long pw=1,l=1; while(t!=h){ if(pw==l){ t=h; pw*=2; l=0; } h=F(h); l++; }
        int c=0; u64 z=h; long s=0; do{ c|=codes(z); z=F(z); }while(z!=h&&++s<l);
        u64 w=y; int pp=n; for(long i=0;i<100000&&i<l+pw;i++){ u64 v=F(w); int q=per(v); if(w!=MASK&&w!=0&&v!=0&&v!=MASK&&q!=pp&&2*q!=pp) bad++; pp=q; w=v; }
        int p=per(h),q=n/p; int zero= h==0, alt= p==2, isq= p==5&&l==5&&c==(255&~(1<<0|1<<2|1<<5)), isw= p==12&&l==3&&c==(255&~(1<<5));
        if(!zero&&(n%p||(q&(q-1)))) bad++;
        if(alt) bad++; if(zero&&!exc3) bad++; if(isq&&!exc5) bad++; if(isw&&!(exc3&&n%12==0)) bad++; if(!zero&&!alt&&!isq&&!isw&&c!=255) bad++; if(!exc3&&!exc5&&c!=255) bad++;
        toz+=zero; toalt+=alt; toq+=isq; tow+=isw; full+= c==255; fz+=zero; fq+=isq; fw+=isw; ff+= c==255;
        int i; for(i=0;i<nl;i++) if(lens[i]==l) break; if(i==nl){ lens[nl]=l; num[nl++]=0; } num[i]++; }
        printf("n=%d x=%s: flips %d, end on {0} %ld, on Q %ld, on a cycle of w %ld, on a cycle with all eight codes %ld\n",n,S[f],P[f],fz,fq,fw,ff); }
    printf("n=%d: flips %ld, end on an alternating state %ld; lengths of the cycles (number of flips):",n,cnt,toalt); for(int i=0;i<nl;i++) printf(" %ld (%ld)",lens[i],num[i]); printf("; contradictions %d\n",bad); return bad!=0; }
