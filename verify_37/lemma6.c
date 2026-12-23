/* Lemma 6 on all states that satisfy its assumptions: every run of zeros has length >= 3; no run 000 lies between two runs of ones of length >= 2; somewhere two single ones have exactly
   three zeros between them.  Claim: F(F z) has fewer runs of ones than z.  Reported apart: F(F z) constant (no runs in the sense of Section 1), and a ring with one single one only.
   usage: ./lemma6 NMIN NMAX */
#include "rule37.h"
int main(int ac,char**av){ selftest(); for(int k=atoi(av[1]);k<=atoi(av[2]);k++){ setn(k); long c=0,bad=0,cst=0,cst0=0,self=0,needcond=0,dropped=0; u64 ex=0;
    for(u64 x=1;x<M;x++){ /* no zero run of length 1 or 2 */ u64 a=rgt(x),b=rgt(a),d=rgt(b); if((x&~a&b)||(x&~a&~b&d)) continue;
      int L[70],C[70],r=0; int s=0; while(cel(x,s)==cel(x,s-1)) s++; int i=0; while(i<n){ int cc=cel(x,s+i),l=0; while(i<n&&cel(x,s+i)==cc){ l++; i++; } C[r]=cc; L[r++]=l; }
      int ok=1,two=0,same=0; for(int t=0;t<r;t++) if(!C[t]&&L[t]==3){ int u=L[(t+r-1)%r],v=L[(t+1)%r]; if(u>=2&&v>=2) ok=0; if(u==1&&v==1){ if(r>2) two=1; else same=1; } }
      if(ok&&same) self++;                                   /* 1000 on four cells: the two "single ones" are the same one */
      if(!two) continue; int m1=runs1(x); u64 z=F(F(x));
      if(!ok){ dropped++; if(z!=0&&z!=M&&runs1(z)>=m1) needcond++; continue; }
      c++; if(z==0) cst0++; else if(z==M){ cst++; if(!ex) ex=x; } else if(runs1(z)>=m1){ bad++; if(bad<4){ printf("  FAILURE "); pr(x); puts(""); } } }
    printf("n=%d: %ld states satisfy the assumptions; F F z has as many or more runs of ones: %ld; F F z = 1: %ld",k,c,bad,cst); if(cst){ printf(" (e.g. "); pr(ex); printf(")"); } printf("; F F z = 0: %ld; without the second assumption the claim fails for %ld of %ld states\n",cst0,needcond,dropped); fflush(stdout); } }
