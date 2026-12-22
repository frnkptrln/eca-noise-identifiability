/* flips45.c -- the argument of Section 4 of PROOF_45.md: for x = 0, 1 and the three states of A and the three of B (if 3 divides n), y = x + e_0 (every other flip is a rotation of one of these): p(y) = n; the least period along the orbit of y is n / 2^j
 * at every step and falls only by halves; where the orbit ends: codes on the cycle, least period of its states, whether it is {0,1} or a cycle of A or B.   usage: flips45 n */
#include "r45.h"
int main(int argc,char**argv){ (void)argc; ring(atoi(argv[1])); u64 X[8]; int k=0; X[k++]=0; X[k++]=MASK; if(n%3==0) for(int t=0;t<6;t++){ u64 z=0; for(int i=0;i<n;i++) if(t<3?(i+t)%3==2:(i+t)%3!=0) z|=1ULL<<i; X[k++]=z; }
    int bad=0,pow2=!(n&(n-1)); long total=0; printf("n=%d:",n);
    for(int s=0;s<k;s++){ u64 y=X[s]^1; if(per(y)!=n) bad++; u64 t=y,h=F(y); long pw=1,l=1; while(t!=h){ if(pw==l){ t=h; pw*=2; l=0; } h=F(h); l++; }
        int c=0; u64 z=h; int p=per(h); long steps=0; do{ c|=codes(z); z=F(z); steps++; }while(z!=h&&c!=255);
        /* periods on the way: only at states that vanish on a parity class can they change (checked in states45.c); here every step for the first 100000 and the ends */
        u64 w=y; int pp=n; for(long i=0;i<100000&&i<l+pw;i++){ u64 v=F(w); int q=per(v); if(q!=pp&&2*q!=pp) bad++; pp=q; w=v; }
        int q=n/p; if(n%p||(q&(q-1))) bad++;
        int uni= h==0||h==MASK, ab= p==3; if(ab) bad++;
        if(!pow2&&(uni||c!=255)) bad++;
        if(pow2&&!uni&&c!=255) bad++;
        total+=l; printf(" %s: period %d, codes %s%s;",s==0?"0":s==1?"1":s<5?"A":"B",p,c==255?"all":"not all",uni?", {0,1}":""); }
    printf(" sum of the cycle lengths %ld, contradictions %d\n",total,bad); return bad!=0; }
