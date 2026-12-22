/* steps73.c -- Section 2 of PROOF_73.md on every state of the ring of n cells that is not uniform: (1a), (1b), (2), (3), (4); the cells between
 * two consecutive walls develop without influence from outside (compared with the word map G on each window); and the conclusions of (4) along the orbit. */
#include "r73.h"
static long bad=0,nst=0,nrun=0,nwall=0,nwin=0;
#define FAIL(w,x) do{ if(bad<20) printf("FAIL %s n=%d x=%llx\n",w,n,(unsigned long long)(x)); bad++; }while(0)
#define B(x,i) (int)((x)>>(((i)%n+n)%n)&1)
int main(int argc,char**argv){ (void)argc; ring(atoi(argv[1]));
    if(F(0)!=MASK||F(MASK)!=0) FAIL("uniform",0);
    for(u64 x=1;x<MASK;x++){ nst++; u64 y=F(x); if(y==MASK) FAIL("(2)",x);
        int s=0; while(B(x,s)==B(x,s-1)) s++;                       /* first cell of a run */
        for(int i=s;i<s+n;){ int k=1; while(k<n&&B(x,i+k)==B(x,i)) k++; int c=B(x,i); nrun++;
            for(int j=0;j<k;j++){ int inner=j>0&&j<k-1, want= c==0? inner : (k==1?0:!inner); if(B(y,i+j)!=want) FAIL(c?"(1b)":"(1a)",x); }
            if(k>=3){ int ok=B(y,i)==c&&B(y,i+k-1)==c; for(int j=1;j<k-1;j++) ok=ok&&B(y,i+j)==!c; if(!ok) FAIL("(3)",x); }
            if(c==1&&k==2){ nwall++; if(!(walls(x)>>(i%n)&1)||!(walls(y)>>(i%n)&1)) FAIL("(4)",x); }
            i+=k; }
        int L[64],f[64],w=windows(x,L,f);
        for(int i=0;i<w;i++){ nwin++; int z[64]; for(int j=0;j<L[i];j++) z[j]=B(x,f[i]+j);
            if(z[0]||z[L[i]-1]||B(y,f[i])||B(y,f[i]+L[i]-1)) FAIL("ends of a window",x);
            for(int j=1;j<L[i]-1;j++) if(B(y,f[i]+j)!=((RULE>>(4*z[j-1]+2*z[j]+z[j+1]))&1)) FAIL("window",x); }
        if((walls(x)&walls(y))!=walls(x)) FAIL("walls stay",x);
        if(w&&n<=16){ u64 z=x; for(int t=0;t<3*n;t++){ z=F(z); if(!z||z==MASK||(walls(z)&walls(x))!=walls(x)) FAIL("orbit with a wall",x); } } }
    printf("n=%d: states %ld, runs %ld, walls %ld, windows %ld, failures %ld\n",n,nst,nrun,nwall,nwin,bad); return bad!=0; }
