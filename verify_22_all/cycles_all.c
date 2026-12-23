/* cycles_all.c -- verification session, own program.
 * Rule 22 on a ring of n cells (3 <= n <= 28), all 2^n states.
 * Finds every cycle, the union of the codes of its states, and for every cycle
 * other than {0} that lacks a code ("poor"): its states as words, the largest
 * number of preimages of one of its states, the height of the tree of transient
 * states that ends on it, and the size of its basin.
 * Bit i of a state is cell i.  Code index = 4*x_(i-1) + 2*x_i + x_(i+1).
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int n; static uint32_t M;
static inline uint32_t rotl(uint32_t x){ return ((x<<1)|(x>>(n-1)))&M; }   /* y_i = x_(i-1) */
static inline uint32_t rotr(uint32_t x){ return ((x>>1)|(x<<(n-1)))&M; }   /* y_i = x_(i+1) */
static inline uint32_t F(uint32_t x){
    uint32_t a=rotl(x), c=rotr(x), b=x;
    /* exactly one of a,b,c */
    return (a^b^c) & ~(a&b&c) & M;
}
static inline int codes(uint32_t x){
    uint32_t a=rotl(x), c=rotr(x), b=x; int m=0;
    for(int v=0;v<8;v++){
        uint32_t t = ((v&4)?a:~a) & ((v&2)?b:~b) & ((v&1)?c:~c) & M;
        if(t) m|=1<<v;
    }
    return m;
}
static void word(uint32_t x,char*s){ for(int i=0;i<n;i++) s[i]='0'+((x>>i)&1); s[n]=0; }
static int minper(uint32_t x){ uint32_t y=x; for(int p=1;p<=n;p++){ y=rotl(y); if(y==x && n%p==0) return p; } return n; }
/* least rotation of the first p symbols of the word of x, as a string */
static void canon(uint32_t x,int p,char*out){
    char w[64]; word(x,w); char best[64]; best[0]=0;
    for(int r=0;r<p;r++){ char t[64]; for(int i=0;i<p;i++) t[i]=w[(r+i)%p]; t[p]=0; if(!best[0]||strcmp(t,best)<0) strcpy(best,t); }
    strcpy(out,best);
}
int main(int argc,char**argv){
    n=atoi(argv[1]); if(n<3||n>28){fprintf(stderr,"n\n");return 1;}
    uint64_t S=1ull<<n; M=(uint32_t)(S-1);
    uint32_t *indeg=calloc(S,4), *indeg0;
    for(uint64_t x=0;x<S;x++) indeg[F((uint32_t)x)]++;
    indeg0=NULL;
    uint8_t *rem=calloc(S,1);
    /* keep a copy of the in-degrees only for periodic states later: store max per need -> keep copy */
    indeg0=malloc(S*4); memcpy(indeg0,indeg,S*4);
    for(uint64_t x0=0;x0<S;x0++){
        uint32_t x=(uint32_t)x0;
        while(!rem[x] && indeg[x]==0){ rem[x]=1; uint32_t y=F(x); indeg[y]--; x=y; }
    }
    free(indeg);
    /* cycles */
    int32_t *cid=malloc(S*4); for(uint64_t x=0;x<S;x++) cid[x]=-1;
    uint16_t *dist=calloc(S,2);
    int ncyc=0, cap=1024; 
    int *clen=malloc(cap*sizeof(int)), *cmask=malloc(cap*sizeof(int)); uint32_t *crep=malloc(cap*4);
    uint64_t nper=0;
    for(uint64_t x0=0;x0<S;x0++){
        if(rem[x0]||cid[x0]>=0) continue;
        if(ncyc==cap){cap*=2; clen=realloc(clen,cap*sizeof(int)); cmask=realloc(cmask,cap*sizeof(int)); crep=realloc(crep,cap*4);}
        uint32_t x=(uint32_t)x0; int len=0, m=0;
        do{ cid[x]=ncyc; m|=codes(x); len++; x=F(x);}while(x!=(uint32_t)x0);
        clen[ncyc]=len; cmask[ncyc]=m; crep[ncyc]=(uint32_t)x0; ncyc++; nper+=len;
    }
    /* transient states: distance to the cycle and the cycle */
    uint32_t *stk=malloc(4*(size_t)70000); int maxtrans=0;
    for(uint64_t x0=0;x0<S;x0++){
        if(cid[x0]>=0) continue;
        int sp=0; uint32_t x=(uint32_t)x0;
        while(cid[x]<0){ if(sp>=70000){fprintf(stderr,"stack\n");return 2;} stk[sp++]=x; x=F(x); }
        int c=cid[x]; int d=dist[x];
        while(sp>0){ uint32_t y=stk[--sp]; d++; if(d>65535){fprintf(stderr,"dist\n");return 3;} dist[y]=(uint16_t)d; cid[y]=c; }
    }
    uint64_t *basin=calloc(ncyc,8); int *depth=calloc(ncyc,sizeof(int)); uint32_t *maxin=calloc(ncyc,4);
    for(uint64_t x=0;x<S;x++){ int c=cid[x]; basin[c]++; if(dist[x]>depth[c]) depth[c]=dist[x]; if(dist[x]>maxtrans) maxtrans=dist[x];
        if(!rem[x] && indeg0[x]>maxin[c]) maxin[c]=indeg0[x]; }
    int npoor=0, nrich=0, zero_c=cid[0];
    for(int c=0;c<ncyc;c++){ if(cmask[c]==255) nrich++; else if(c!=zero_c) npoor++; }
    printf("n=%d cycles=%d periodic_states=%llu rich=%d poor_nonzero=%d max_transient=%d zero_basin=%llu zero_depth=%d\n",
        n,ncyc,(unsigned long long)nper,nrich,npoor,maxtrans,(unsigned long long)basin[zero_c],depth[zero_c]);
    /* the cycle of the seed, and whether the seed returns */
    { int c=cid[1]; printf("seed n=%d ends_on_zero=%d dist=%d cycle_len=%d mask=%d\n",n,c==zero_c,dist[1],clen[c],cmask[c]); }
    for(int c=0;c<ncyc;c++){
        if(cmask[c]==255||c==zero_c) continue;
        printf("poor n=%d len=%d lacks=",n,clen[c]);
        for(int v=0;v<8;v++) if(!((cmask[c]>>v)&1)) printf("%d%d%d,",(v>>2)&1,(v>>1)&1,v&1);
        printf(" max_preimages=%u tree_height=%d basin=%llu words=",maxin[c],depth[c],(unsigned long long)basin[c]);
        uint32_t x=crep[c];
        /* distinct canonical primitive words of the states of the cycle */
        char seen[64][64]; int ns=0;
        for(int i=0;i<clen[c];i++){ char cw[64]; int p=minper(x); canon(x,p,cw); int f=0; for(int k=0;k<ns;k++) if(!strcmp(seen[k],cw)) f=1; if(!f&&ns<64) strcpy(seen[ns++],cw); x=F(x);}        
        for(int k=0;k<ns;k++) printf("%s%s",k?"|":"",seen[k]);
        printf("\n");
    }
    return 0;
}
