/* neck_graph.c -- verification session, own program (own code; the idea "one representative per rotation class"
 * is the one that the rules of the night name).
 * Rule 22 on a ring of n cells, 3 <= n <= 40: every cycle up to rotation, the one-flip graph on rotation classes
 * of cycles, R(n), the distance of every class to the class of {0}, the classes reachable from {0}, their codes.
 *
 * Phase 1.  All necklaces (states that are the least of their n rotations, cell n-1 = first letter = highest bit)
 *   are produced in increasing order by the successor rule on prenecklaces: add one at the last zero, repeat the
 *   prefix.  For a necklace x the orbit F x, F^2 x, ... is followed until a state has a rotation smaller than x
 *   (x is dropped), or is a rotation of x (x is recorded: it is periodic and no state of its cycle has a smaller
 *   rotation), or the orbit is seen to close (x is dropped).
 * Phase 2.  For every recorded x, every state of its orbit segment and every cell j, the orbit of the flipped
 *   state is followed to a periodic state; the least rotation of that state is looked up in the sorted table of
 *   the least rotations of all periodic states.
 * usage: neck_graph N
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
static int n; static uint64_t M;
static inline uint64_t rl(uint64_t x){ return ((x<<1)|(x>>(n-1)))&M; }
static inline uint64_t rr(uint64_t x){ return ((x>>1)|(x<<(n-1)))&M; }
static inline uint64_t F(uint64_t x){ uint64_t a=rl(x), c=rr(x); return (a^x^c)&~(a&x&c)&M; }
static inline uint64_t least_rot(uint64_t y){ uint64_t b=y, r=y; for(int i=1;i<n;i++){ r=rr(r); if(r<b) b=r; } return b; }
/* 0: some rotation of y is smaller than x; 1: y is a rotation of x (and none smaller); 2: all rotations larger */
static inline int rel_plain(uint64_t y, uint64_t x){ uint64_t r=y; int e=2; for(int i=0;i<n;i++){ if(r<x) return 0; if(r==x) e=1; r=rr(r); } return e; }
#ifdef FASTREL
/* the same relation, decided first by the longest run of zeros: a necklace x != 0 begins with its longest run of
 * zeros, of length zx; if y has a longer run, a rotation of y is smaller than x; if all runs of y are shorter,
 * every rotation of y is larger; only for equal lengths the rotations are compared. */
static int zx_of_x=0; static uint64_t zx_for=~0ULL;
static inline int rel(uint64_t y, uint64_t x){
    if(x==0) return y==0?1:2;
    if(y==0) return 0;
    if(zx_for!=x){ int z=0; while(!((x>>(n-1-z))&1)) z++; zx_of_x=z; zx_for=x; }
    int zx=zx_of_x;
    uint64_t t=~y&M;                       /* the zeros of y */
    if(zx==0) return rel_plain(y,x);       /* x = 1...1 only */
    for(int i=1;i<zx;i++){ t&=rl(t); if(!t) return 2; }   /* now t marks runs of at least zx zeros */
    if(t&rl(t)) return 0;                  /* a run of more than zx zeros */
    return rel_plain(y,x);
}
#else
static inline int rel(uint64_t y, uint64_t x){ return rel_plain(y,x); }
#endif
static int codes(uint64_t x){ uint64_t a=rl(x), c=rr(x); int m=0; for(int v=0;v<8;v++){ uint64_t t=((v&4)?a:~a)&((v&2)?x:~x)&((v&1)?c:~c)&M; if(t) m|=1<<v; } return m; }
typedef struct { uint64_t rep, t; int mask; uint64_t nstates, ncycles, len; int dist, inK; } cl_t;
static cl_t *cl; static size_t ncl=0, capcl=0;
typedef struct { uint64_t key; int id; } ent_t;
static int cmpent(const void*a,const void*b){ uint64_t x=((const ent_t*)a)->key, y=((const ent_t*)b)->key; return x<y?-1:(x>y?1:0); }
int main(int argc,char**argv){
    n=atoi(argv[1]); if(n<3||n>40) return 1; M=(1ULL<<n)-1;
    uint64_t w=0, nneck=0;
    for(;;){
        /* w is a prenecklace; it is a necklace iff its period p divides n.  p is tracked below. */
        static int p=1;  /* period of the current prenecklace as produced by the successor rule; for w = 0, p = 1 */
        if(n%p==0){
            nneck++;
            uint64_t x=w, y=x, saved=x, pw=1, lam=0, k=0; int rec=0;
            for(;;){
                y=F(y); k++;
                int e=rel(y,x);
                if(e==0) break;
                if(e==1){ rec=1; break; }
                if(y==saved) break;
                if(++lam==pw){ saved=y; pw<<=1; lam=0; }
            }
            if(rec){
                if(ncl==capcl){ capcl=capcl?2*capcl:256; cl=realloc(cl,capcl*sizeof(cl_t)); }
                cl[ncl].rep=x; cl[ncl].t=k; ncl++;
            }
        }
        /* successor: t = number of trailing ones */
        int t=0; while(t<n && ((w>>t)&1)) t++;
        if(t==n) break;
        p=n-t;                                   /* new prefix length */
        uint64_t P=(w>>t)|1ULL;                  /* the first p letters, last one raised to 1 */
        u128 big=0; int q=0; while(q*p<n){ big=(big<<p)|P; q++; }
        w=(uint64_t)(big>>(q*p-n))&M;
    }
    /* table of periodic states up to rotation */
    uint64_t tot=0; for(size_t c=0;c<ncl;c++) tot+=cl[c].t;
    ent_t *tab=malloc((tot+1)*sizeof(ent_t)); uint64_t nt=0; int zero=-1;
    uint64_t ncyc=0, nper=0;
    for(size_t c=0;c<ncl;c++){
        uint64_t x=cl[c].rep, y=x; int m=0;
        for(uint64_t i=0;i<cl[c].t;i++){ m|=codes(y); tab[nt].key=least_rot(y); tab[nt].id=(int)c; nt++; y=F(y); }
        cl[c].mask=m;
        uint64_t rots=1, z=rr(x); while(z!=x){ z=rr(z); rots++; }
        uint64_t L=0; y=x; do{ y=F(y); L++; }while(y!=x);
        cl[c].nstates=rots*cl[c].t; cl[c].len=L; cl[c].ncycles=cl[c].nstates/L;
        if(cl[c].nstates%L){ fprintf(stderr,"class size not a multiple of the cycle length\n"); return 2; }
        ncyc+=cl[c].ncycles; nper+=cl[c].nstates; if(x==0) zero=(int)c;
        cl[c].dist=-1; cl[c].inK=0;
    }
    qsort(tab,nt,sizeof(ent_t),cmpent);
    for(uint64_t i=1;i<nt;i++) if(tab[i].key==tab[i-1].key){ fprintf(stderr,"a periodic state in two classes\n"); return 2; }
    /* phase 2 */
    uint8_t *adj=calloc(ncl*ncl,1); uint64_t nedges=0, nflips=0;
    for(size_t c=0;c<ncl;c++){
        uint64_t s=cl[c].rep;
        for(uint64_t i=0;i<cl[c].t;i++){
            for(int j=0;j<n;j++){
                uint64_t z=s^(1ULL<<j); nflips++;
                uint64_t tort=z, hare=F(z), pw=1, lam=1;
                while(tort!=hare){ if(pw==lam){ tort=hare; pw<<=1; lam=0; } hare=F(hare); lam++; }
                uint64_t key=least_rot(hare);
                uint64_t lo=0, hi=nt; int d=-1;
                while(lo<hi){ uint64_t mid=(lo+hi)/2; if(tab[mid].key<key) lo=mid+1; else hi=mid; }
                if(lo<nt && tab[lo].key==key) d=tab[lo].id;
                if(d<0){ fprintf(stderr,"a periodic state that is in no recorded class: %llx (n=%d)\n",(unsigned long long)hare,n); return 3; }
                if((size_t)d!=c && !adj[c*ncl+d]){ adj[c*ncl+d]=1; nedges++; }
            }
            s=F(s);
        }
    }
    /* distances to zero, and K */
    int *qu=malloc(ncl*sizeof(int)); size_t qh=0, qt=0; cl[zero].dist=0; qu[qt++]=zero;
    while(qh<qt){ int v=qu[qh++]; for(size_t u=0;u<ncl;u++) if(cl[u].dist<0 && adj[u*ncl+v]){ cl[u].dist=cl[v].dist+1; qu[qt++]=(int)u; } }
    int Rn=(qt==ncl), maxd=0; for(size_t c=0;c<ncl;c++) if(cl[c].dist>maxd) maxd=cl[c].dist;
    qh=qt=0; cl[zero].inK=1; qu[qt++]=zero;
    while(qh<qt){ int v=qu[qh++]; for(size_t u=0;u<ncl;u++) if(!cl[u].inK && adj[v*ncl+u]){ cl[u].inK=1; qu[qt++]=(int)u; } }
    uint64_t Kc=0, Kcl=0; int Km=0; for(size_t c=0;c<ncl;c++) if(cl[c].inK){ Kc+=cl[c].ncycles; Kcl++; Km|=cl[c].mask; }
    printf("n=%d necklaces=%llu classes=%zu cycles=%llu periodic_states=%llu class_edges=%llu R=%d max_distance_to_zero=%d K_classes=%llu K_cycles=%llu codes_on_K_mask=%d flips=%llu\n",
        n,(unsigned long long)nneck,ncl,(unsigned long long)ncyc,(unsigned long long)nper,(unsigned long long)nedges,Rn,maxd,(unsigned long long)Kcl,(unsigned long long)Kc,Km,(unsigned long long)nflips);
    for(size_t c=0;c<ncl;c++) if(cl[c].mask!=255 && cl[c].rep!=0){
        /* least period word of the representative */
        int per=n; for(int d=1;d<n;d++) if(n%d==0){ uint64_t z=cl[c].rep; for(int i=0;i<d;i++) z=rr(z); if(z==cl[c].rep){ per=d; break; } }
        printf("poor n=%d word=",n); for(int i=per-1;i>=0;i--) printf("%d",(int)((cl[c].rep>>i)&1));
        printf(" cycles=%llu len=%llu lacks=",(unsigned long long)cl[c].ncycles,(unsigned long long)cl[c].len);
        for(int v=0;v<8;v++) if(!((cl[c].mask>>v)&1)) printf("%d%d%d,",(v>>2)&1,(v>>1)&1,v&1);
        printf(" dist=%d inK=%d\n",cl[c].dist,cl[c].inK);
    }
    return 0;
}
