/* depth_walks.c -- verification session, own program (written before reading the author's depth22.c).
 *
 * Lemma II on every ring.  Let t be the repetition of a word of length p on Z (a state of a cycle
 * whose states are the rotations of t), and t' the rotation of t with F(t') = t.
 * Claim for a given D: every configuration w on Z with F^(D+1)(w) = t, all of whose windows lie on
 * two-sided infinite walks, has F^D(w) = t'.
 *
 * Graph: nodes (i mod p, word of length 2D+2 on the cells i-D-1 .. i+D); an edge for (i mod p, u),
 * u a word of length 2D+3 on the cells i-D-1 .. i+D+1 whose pyramid (D+1 steps of rule 22, each two
 * cells shorter) has t(i) on top; it goes from (i, first 2D+2 letters) to (i+1, last 2D+2 letters).
 * Nodes with no edge in or no edge out are removed until none is left to remove.  For each edge that
 * remains, the row after D steps (three cells: i-1, i, i+1) is compared with t'.
 *
 * usage: depth_walks WORD D
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static inline uint32_t stepw(uint32_t x,int len){ /* len -> len-2 */
    uint32_t a=x,b=x>>1,c=x>>2; return ((a^b^c)&~(a&b&c)) & ((len-2>=32)?0xffffffffu:((1u<<(len-2))-1));
}
int main(int argc,char**argv){
    const char*word=argv[1]; int D=atoi(argv[2]); int p=strlen(word);
    int W=2*D+3; if(W>27){fprintf(stderr,"D too large\n");return 1;}
    int t[64],tp[64];
    for(int i=0;i<p;i++) t[i]=word[i]-'0';
    /* t' : the rotation r of t with F(sigma^r t) = t */
    int found=-1;
    for(int r=0;r<p;r++){
        int ok=1;
        for(int i=0;i<p&&ok;i++){
            int a=t[((i-1-r)%p+p)%p], b=t[((i-r)%p+p)%p], c=t[((i+1-r)%p+p)%p];
            int f=(a+b+c==1); if(f!=t[i]) ok=0;
        }
        if(ok){ if(found>=0){fprintf(stderr,"two rotations map to t\n");return 1;} found=r; }
    }
    if(found<0){fprintf(stderr,"no rotation of t maps to t\n");return 1;}
    for(int i=0;i<p;i++) tp[i]=t[((i-found)%p+p)%p];
    printf("word=%s p=%d D=%d  t'= rotation of t by %d cells: ",word,p,D,found); for(int i=0;i<p;i++) printf("%d",tp[i]); printf("\n");
    uint32_t NW=1u<<W, NN=1u<<(W-1);
    /* top[u], and row D (3 bits) */
    uint8_t *top=malloc(NW), *rowD=malloc(NW);
    for(uint32_t u=0;u<NW;u++){ uint32_t x=u; int len=W; for(int s=0;s<D;s++){ x=stepw(x,len); len-=2; } rowD[u]=(uint8_t)x; x=stepw(x,len); top[u]=(uint8_t)(x&1); }
    /* alive edges: bit array per position */
    size_t ebytes=(size_t)p*NW; uint8_t *edge=malloc(ebytes);
    uint8_t *outd=calloc((size_t)p*NN,1), *ind=calloc((size_t)p*NN,1), *dead=calloc((size_t)p*NN,1);
    uint64_t nedges=0;
    for(int i=0;i<p;i++) for(uint32_t u=0;u<NW;u++){
        int ok=(top[u]==t[i]); edge[(size_t)i*NW+u]=ok;
        if(ok){ nedges++; outd[(size_t)i*NN+(u&(NN-1))]++; ind[(size_t)((i+1)%p)*NN+(u>>1)]++; }
    }
    printf("edges=%llu\n",(unsigned long long)nedges);
    /* trimming with a stack of nodes */
    size_t cap=(size_t)p*NN; uint32_t *stk=malloc(cap*sizeof(uint32_t)); size_t sp=0;   /* node id = i*NN+v fits in 32 bits? p*NN <= 11*2^22 < 2^32 */
    for(size_t v=0;v<cap;v++) if(outd[v]==0||ind[v]==0){ dead[v]=1; stk[sp++]=(uint32_t)v; }
    uint64_t removed_nodes=0;
    while(sp){
        uint32_t id=stk[--sp]; removed_nodes++;
        int i=id/NN; uint32_t v=id%NN;
        /* out-edges (i, u) with u = v | b<<(W-1) */
        for(uint32_t b=0;b<2;b++){ uint32_t u=v|(b<<(W-1)); size_t e=(size_t)i*NW+u;
            if(edge[e]){ edge[e]=0; nedges--; size_t to=(size_t)((i+1)%p)*NN+(u>>1); if(--ind[to]==0 && !dead[to]){ dead[to]=1; stk[sp++]=(uint32_t)to; } } }
        /* in-edges (i-1, u) with u = (v<<1) | b */
        int im=(i+p-1)%p;
        for(uint32_t b=0;b<2;b++){ uint32_t u=(v<<1)|b; size_t e=(size_t)im*NW+u;
            if(edge[e]){ edge[e]=0; nedges--; size_t fr=(size_t)im*NN+(u&(NN-1)); if(--outd[fr]==0 && !dead[fr]){ dead[fr]=1; stk[sp++]=(uint32_t)fr; } } }
    }
    uint64_t alive_nodes=0; for(size_t v=0;v<cap;v++) if(!dead[v]) alive_nodes++;
    uint64_t diff_centre=0, diff_any=0, rem=0;
    for(int i=0;i<p;i++) for(uint32_t u=0;u<NW;u++) if(edge[(size_t)i*NW+u]){
        rem++;
        int r=rowD[u]; int a=r&1, b=(r>>1)&1, c=(r>>2)&1;   /* cells i-1, i, i+1 */
        int da=(a!=tp[(i+p-1)%p]), db=(b!=tp[i]), dc=(c!=tp[(i+1)%p]);
        if(db) diff_centre++; if(da||db||dc) diff_any++;
    }
    printf("remaining_edges=%llu remaining_nodes=%llu differ_at_centre=%llu differ_at_any_of_three=%llu\n",
        (unsigned long long)rem,(unsigned long long)alive_nodes,(unsigned long long)diff_centre,(unsigned long long)diff_any);
    printf("RESULT D=%d word=%s: %s\n",D,word,diff_any==0?"every two-sided walk has F^D(w) = t'":"some remaining edge differs from t'");
    return 0;
}
