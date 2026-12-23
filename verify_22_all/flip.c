/* flip.c -- verification session, own program (the step, comparison and code functions are those of seed.c).
 * Reads lines "n word j" from stdin.  State: cell i carries letter i mod p of the word (p = length of the word),
 * then cell j is flipped (j = -1: no flip).  Follows the orbit (Brent) for at most CAP steps and prints either
 * ZERO (the orbit reaches the zero state) or CYCLE with the length of the cycle, the union of the codes of its
 * states (rich iff all eight), and the number of different rotations of one state of the cycle.
 * usage: flip CAP < lines
 * ---- header of seed.c follows ----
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

static void rot1(const st*x, st*y){ /* y_i = x_(i-1) */
    uint64_t carry = (x->w[W-1]>>topbit)&1;
    for(int k=0;k<W;k++){ uint64_t v=x->w[k]; y->w[k]=(v<<1)|carry; carry=v>>63; }
    y->w[W-1]&=topmask;
}
int main(int argc,char**argv){
    uint64_t CAP=strtoull(argv[1],0,10);
    char word[256]; int j;
    while(scanf("%d %255s %d",&n,word,&j)==3){
        int p=strlen(word);
        if(n%p){ printf("n=%d word=%s j=%d SKIP (word length does not divide n)\n",n,word,j); continue; }
        W=(n+63)/64; if(W>MW){ printf("n=%d too large\n",n); continue; }
        topbit=(n-1)%64; topmask=(topbit==63)?~0ull:((1ull<<(topbit+1))-1);
        st x0; memset(&x0,0,sizeof x0);
        for(int i=0;i<n;i++) if(word[i%p]=='1') x0.w[i/64]|=1ull<<(i%64);
        /* the unflipped state must be periodic: check F^k(x0)=x0 for some k<=64 */
        { st y=x0, nx; int per=0; for(int k=1;k<=64;k++){ step(&y,&nx); y=nx; if(eq(&y,&x0)){per=k;break;} }
          if(!per){ printf("n=%d word=%s j=%d UNFLIPPED STATE NOT PERIODIC within 64 steps\n",n,word,j); continue; } }
        if(j>=0) x0.w[j/64]^=1ull<<(j%64);
        st tort=x0, hare; step(&x0,&hare);
        uint64_t t=1, power=1, lam=1; int ret=0, und=0;
        if(iszero(&x0)||iszero(&hare)) ret=1;
        while(!ret && !eq(&tort,&hare)){
            if(power==lam){ tort=hare; power*=2; lam=0; }
            st nx; step(&hare,&nx); hare=nx; lam++; t++;
            if(iszero(&hare)){ ret=1; break; }
            if(t>=CAP){ und=1; break; }
        }
        if(ret){ printf("n=%d word=%s j=%d ZERO time=%llu\n",n,word,j,(unsigned long long)t); fflush(stdout); continue; }
        if(und){ printf("n=%d word=%s j=%d UNDECIDED after %llu steps\n",n,word,j,(unsigned long long)t); fflush(stdout); continue; }
        int m=0; st y=hare; for(uint64_t i=0;i<lam;i++){ m|=codes(&y); st nx; step(&y,&nx); y=nx; }
        int rots=0; { st z=hare, nx; do{ rot1(&z,&nx); z=nx; rots++; }while(!eq(&z,&hare) && rots<=n); }
        printf("n=%d word=%s j=%d CYCLE length=%llu codes_mask=%d %s rotations_of_a_state=%d steps=%llu\n",n,word,j,(unsigned long long)lam,m,m==255?"rich":"POOR",rots,(unsigned long long)t);
        fflush(stdout);
    }
    return 0;
}
