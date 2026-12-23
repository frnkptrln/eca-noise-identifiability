/* seed.c -- verification session, own program.
 * Rule 22 on a ring of n cells, orbit of the state with a single one (cell 0).
 * For each n in [n0,n1]: either the first time at which the orbit is the zero state,
 * or the length of the cycle on which it ends (Brent's method), the length of the
 * transient, and the union of the codes of the states of that cycle; or "undecided"
 * if neither is found within CAP steps.
 * usage: seed n0 n1 CAP [residue modulus]   (only n = residue mod modulus, if given)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#ifndef MW
#define MW 20
#endif
static int n, W; static uint64_t topmask; static int topbit;
typedef struct { uint64_t w[MW]; } st;
static inline void step(const st*x, st*y){
    uint64_t a[MW], c[MW];
    /* a_i = x_(i-1): shift towards higher bits */
    uint64_t carry = (x->w[W-1]>>topbit)&1;            /* cell n-1 goes to cell 0 */
    for(int k=0;k<W;k++){ uint64_t v=x->w[k]; a[k]=(v<<1)|carry; carry=v>>63; }
    a[W-1]&=topmask;
    /* c_i = x_(i+1): shift towards lower bits */
    uint64_t lo = x->w[0]&1;                            /* cell 0 goes to cell n-1 */
    for(int k=0;k<W;k++){ uint64_t v=x->w[k]; uint64_t nx=(k+1<W)?x->w[k+1]:0; c[k]=(v>>1)|(nx<<63); }
    c[W-1]&=topmask; c[W-1]|=lo<<topbit;
    for(int k=0;k<W;k++){ uint64_t b=x->w[k]; y->w[k]=(a[k]^b^c[k])&~(a[k]&b&c[k]); }
    y->w[W-1]&=topmask;
}
static inline int iszero(const st*x){ uint64_t o=0; for(int k=0;k<W;k++) o|=x->w[k]; return o==0; }
static inline int eq(const st*x,const st*y){ uint64_t o=0; for(int k=0;k<W;k++) o|=x->w[k]^y->w[k]; return o==0; }
static int codes(const st*x){
    uint64_t a[MW], c[MW];
    uint64_t carry = (x->w[W-1]>>topbit)&1;
    for(int k=0;k<W;k++){ uint64_t v=x->w[k]; a[k]=(v<<1)|carry; carry=v>>63; }
    a[W-1]&=topmask;
    uint64_t lo = x->w[0]&1;
    for(int k=0;k<W;k++){ uint64_t v=x->w[k]; uint64_t nx=(k+1<W)?x->w[k+1]:0; c[k]=(v>>1)|(nx<<63); }
    c[W-1]&=topmask; c[W-1]|=lo<<topbit;
    int m=0;
    for(int v=0;v<8;v++){ uint64_t o=0;
        for(int k=0;k<W;k++){ uint64_t t=((v&4)?a[k]:~a[k])&((v&2)?x->w[k]:~x->w[k])&((v&1)?c[k]:~c[k]); if(k==W-1) t&=topmask; o|=t; }
        if(o) m|=1<<v; }
    return m;
}
int main(int argc,char**argv){
    int n0=atoi(argv[1]), n1=atoi(argv[2]); uint64_t CAP=strtoull(argv[3],0,10);
    int res=-1, mod=1; if(argc>5){res=atoi(argv[4]); mod=atoi(argv[5]);}
    for(n=n0;n<=n1;n++){
        if(res>=0 && n%mod!=res) continue;
        W=(n+63)/64; topbit=(n-1)%64; topmask=(topbit==63)?~0ull:((1ull<<(topbit+1))-1);
        st x0; memset(&x0,0,sizeof x0); x0.w[0]=1;
        st tort=x0, hare; step(&x0,&hare);
        uint64_t t=1, power=1, lam=1; int ret=0, und=0;
        if(iszero(&hare)) ret=1;
        while(!ret && !eq(&tort,&hare)){
            if(power==lam){ tort=hare; power*=2; lam=0; }
            st nx; step(&hare,&nx); hare=nx; lam++; t++;
            if(iszero(&hare)){ ret=1; break; }
            if(t>=CAP){ und=1; break; }
        }
        if(ret){ printf("n=%d RETURN time=%llu\n",n,(unsigned long long)t); fflush(stdout); continue; }
        if(und){ printf("n=%d UNDECIDED after %llu steps\n",n,(unsigned long long)t); fflush(stdout); continue; }
        /* cycle of length lam found; hare is on it */
        int m=0; st y=hare; for(uint64_t i=0;i<lam;i++){ m|=codes(&y); st nx; step(&y,&nx); y=nx; }
        /* transient length mu */
        st p=x0, q=x0; for(uint64_t i=0;i<lam;i++){ st nx; step(&q,&nx); q=nx; }
        uint64_t mu=0; while(!eq(&p,&q)){ st nx; step(&p,&nx); p=nx; step(&q,&nx); q=nx; mu++; }
        printf("n=%d CYCLE length=%llu transient=%llu codes_mask=%d %s\n",n,(unsigned long long)lam,(unsigned long long)mu,m,m==255?"rich":"POOR");
        fflush(stdout);
    }
    return 0;
}
