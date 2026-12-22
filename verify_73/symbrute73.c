/* symbrute73.c -- all odd states of the ring of n = 2N cells (N even, n <= 60) with the even cells as base class that are fixed by i -> -i: depth by applying F, no use of Lemma 7.
 * If no symmetric state has depth d, none has a larger one (the orbit of a symmetric state is symmetric).    usage: symbrute73 N */
#include "r73.h"
int main(int argc,char**argv){ (void)argc; int N=atoi(argv[1]),h=N/2; ring(2*N); long tot=0,nd[33]={0},none=0,ex9[4]={0}; u64 ev=0; for(int i=0;i<n;i+=2) ev|=1ULL<<i;
    for(u64 a=0;a<(1ULL<<(h+1));a++){ u64 P=a&(a>>1)&((1ULL<<h)-1), v=P; /* u_0..u_h = bits of a; v_j may be 1 only if u_j = u_(j+1) = 1, j = 0..h-1 */
        for(;;){ u64 x=0; for(int j=0;j<=h;j++) if(a>>j&1){ x|=1ULL<<(2*j); x|=1ULL<<((n-2*j)%n); } for(int j=0;j<h;j++) if(v>>j&1){ x|=1ULL<<(2*j+1); x|=1ULL<<(n-2*j-1); }
            if(x&&x!=MASK){ tot++; int d=0; u64 y=x; while(y&&d<32){ y=F(y); d++; } if(y) none++; else nd[d]++; if(!y&&d>=9&&d<13) ex9[d-9]++; }
            if(!v) break; v=(v-1)&P; } }
    printf("n=%d (N = %d): symmetric odd states %ld; number of states of depth 1, 2, ...:",n,N,tot); int mx=0; for(int d=1;d<=32;d++) if(nd[d]) mx=d; for(int d=1;d<=mx;d++) printf(" %ld",nd[d]); printf("; largest depth found (up to 32) %d; others %ld\n",mx,none); return 0; }
