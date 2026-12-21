/* lowp26.c -- all cycles with p = 1 or p = 2, exhaustively, on rings beyond the enumeration of all states (needed: Lemma 8 uses Theorem 4
 * only for these p).  Every state with exactly p short domains, one of them at the cell 0, and long domains of ANY odd lengths >= 3 with
 * any values on the free cells is followed under U until p has dropped (then the state is not periodic, Lemma 2) or a state repeats.
 * Every periodic one is analysed (theorem4.h), and their number is compared with the count that follows from the proof of Theorem 4:
 *     sum over a, M with n = p + M(2^(a+1)+1) and (b) of (r+1) C((M(r+1)/r + p)/2 - 1, p - 1),   r = 2^a.
 * usage: lowp26 n p [part parts] */
#include "theorem4.h"
static int P; static long total=0,percnt=0,trans=0,cnt=0,part=0,parts=1,longest=0;
static void state(u64 x){
    if((cnt++)%parts!=part) return;
    total++; int c,p; u64 y=x,slow=x; long pw=1,lam=0,t=0;
    for(;;){ y=U(y); t++; chip(y,&c,&p); if(p<P){ if(t>longest) longest=t; return; } if(p>P) FAIL("p grows",x); lam++; if(y==slow) break; if(lam==pw){ slow=y; pw*=2; lam=0; } }
    /* the orbit ends on a cycle with p = P; is x on it?  lam = its length */
    u64 z=x; for(long i=0;i<lam;i++) z=U(z);
    if(z!=x){ trans++; return; }
    percnt++; long L; analyse(x,&L);
}
static void rec(int pos,u64 x,int left){       /* left = short domains still to be placed */
    if(pos==n){ if(!left) state(x); return; }
    if(left) rec(pos+1,x|1ULL<<pos,left-1);
    for(int d=3;pos+d<=n;d+=2){ int r=(d-1)/2; for(u64 z=0;z<(1ULL<<r);z++){ u64 y=x|1ULL<<pos; for(int k=1;k<=r;k++) if(z>>(k-1)&1) y|=1ULL<<(pos+2*k); rec(pos+d,y,left); } }
}
static double binom(int N,int K){ double r=1; if(K<0||K>N) return 0; for(int i=1;i<=K;i++) r=r*(N-K+i)/i; return r; }
int main(int argc,char**argv){
    ring(atoi(argv[1])); P=atoi(argv[2]); if(argc>4){ part=atol(argv[3]); parts=atol(argv[4]); }
    rec(1,1,P-1); double pred=0;
    for(int a=0;a<6;a++){ int r=1<<a,d=2*r+1; if((n-P)%d||n<=P) continue; int M=(n-P)/d; if(a==0?(P&1):(M%r||(M/r-P)%2)) continue; pred+=(r+1)*binom((M*(r+1)/r+P)/2-1,P-1); }
    printf("n=%d p=%d part %ld/%ld: states with p short domains (one at cell 0) %ld; transients into a cycle with this p %ld; periodic %ld%s; longest orbit before p drops %ld; kinds (a,M,p) of the cycles:",n,P,part,parts,total,trans,percnt,parts>1?"":percnt==pred?" = count from the proof":"  COUNT DIFFERS",longest);
    if(parts>1) printf(" [count from the proof, all parts: %.0f]",pred);
    for(int i=0;i<nk;i++) printf(" (%d,%d,%d)",kind[i].a,kind[i].M,kind[i].p); printf("; n in W: %d; failures %ld\n",inW(n),bad); return bad!=0;
}
