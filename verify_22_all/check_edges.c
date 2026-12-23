/* check_edges.c -- verification session, own program.
 * Reads the author's classes22_N.txt and edges22_N.txt and checks every line by simulation:
 *  class line  "id rep t r P g L codes dist inK":  rep (hex) is the least rotation of itself, F^t rep = sigma^r rep
 *              with t least, rep has P rotations, the cycle of rep has length L, its states carry the codes;
 *              and rep is the least rotation among all states of its cycle;
 *  edge line   "from to y j":  y lies on a cycle of the class 'from' (the least rotation among the states of the
 *              cycle of y is rep(from)), and the orbit of y + e_j ends on a cycle of the class 'to'.
 * Then R(n) from the checked edges: every class reaches the class of {0}.
 * usage: check_edges N CLASSFILE EDGEFILE
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int n; static uint64_t M;
static inline uint64_t rl(uint64_t x){ return ((x<<1)|(x>>(n-1)))&M; }
static inline uint64_t rr(uint64_t x){ return ((x>>1)|(x<<(n-1)))&M; }
static inline uint64_t F(uint64_t x){ uint64_t a=rl(x), c=rr(x); return (a^x^c)&~(a&x&c)&M; }
static inline uint64_t least_rot(uint64_t y){ uint64_t b=y, r=y; for(int i=1;i<n;i++){ r=rr(r); if(r<b) b=r; } return b; }
static int codes(uint64_t x){ uint64_t a=rl(x), c=rr(x); int m=0; for(int v=0;v<8;v++){ uint64_t t=((v&4)?a:~a)&((v&2)?x:~x)&((v&1)?c:~c)&M; if(t) m|=1<<v; } return m; }
/* least rotation among the states of the cycle of the periodic state x; *len = its length; *mask = its codes */
static uint64_t cycle_min(uint64_t x, uint64_t *len, int *mask){ uint64_t y=x, b=least_rot(x), L=0; int m=0; do{ uint64_t c=least_rot(y); if(c<b) b=c; m|=codes(y); y=F(y); L++; }while(y!=x); *len=L; *mask=m; return b; }
int main(int argc,char**argv){
    n=atoi(argv[1]); M=(1ULL<<n)-1;
    FILE*fc=fopen(argv[2],"r"), *fe=fopen(argv[3],"r"); if(!fc||!fe) return 1;
    static uint64_t rep[100000]; int ncl=0, bad=0, zero=-1;
    unsigned long long id, r_, t_, L_; int rr_, P_, g_, cm_, d_, k_;
    while(fscanf(fc,"%llu %llx %llu %d %d %d %llu %d %d %d",&id,&r_,&t_,&rr_,&P_,&g_,&L_,&cm_,&d_,&k_)==10){
        uint64_t x=r_; rep[ncl]=x; if(id!=(unsigned long long)ncl) bad++;
        if(least_rot(x)!=x) bad++;
        /* least t with F^t x a rotation of x */
        uint64_t y=x; unsigned long long t=0; do{ y=F(y); t++; }while(least_rot(y)!=x && t<=(unsigned long long)t_+1);
        if(t!=t_) bad++;
        uint64_t z=x; int r=0; while(z!=y && r<=n){ z=rl(z); r++; } if(r!=rr_) bad++;
        int P=1; z=rl(x); while(z!=x){ z=rl(z); P++; } if(P!=P_) bad++;
        uint64_t L; int m; if(cycle_min(x,&L,&m)!=x) bad++; if(L!=L_||m!=cm_) bad++;
        if((uint64_t)P_*t_!=(uint64_t)g_*L_) bad++;
        if(x==0) zero=ncl;
        ncl++;
    }
    static unsigned char *adj; adj=calloc((size_t)ncl*ncl,1);
    unsigned long long a,b,yy; int j, ne=0, bade=0;
    while(fscanf(fe,"%llu %llu %llx %d",&a,&b,&yy,&j)==4){
        ne++;
        uint64_t y=yy, L; int m;
        /* y periodic? follow at most a bounded number of steps */
        uint64_t z=y; uint64_t steps=0; do{ z=F(z); steps++; }while(z!=y && steps<200000000ULL);
        if(z!=y){ bade++; continue; }
        if(cycle_min(y,&L,&m)!=rep[a]){ bade++; continue; }
        uint64_t w=y^(1ULL<<j), tort=w, hare=F(w), pw=1, lam=1;
        while(tort!=hare){ if(pw==lam){ tort=hare; pw<<=1; lam=0; } hare=F(hare); lam++; }
        if(cycle_min(hare,&L,&m)!=rep[b] || a==b){ bade++; continue; }
        adj[a*ncl+b]=1;
    }
    /* R(n) from the checked edges */
    int *dist=malloc(ncl*sizeof(int)), *qu=malloc(ncl*sizeof(int)); for(int c=0;c<ncl;c++) dist[c]=-1;
    int qh=0, qt=0; dist[zero]=0; qu[qt++]=zero;
    while(qh<qt){ int v=qu[qh++]; for(int u=0;u<ncl;u++) if(dist[u]<0 && adj[(size_t)u*ncl+v]){ dist[u]=dist[v]+1; qu[qt++]=u; } }
    int maxd=0; for(int c=0;c<ncl;c++) if(dist[c]>maxd) maxd=dist[c];
    printf("n=%d classes=%d class_lines_with_a_deviation=%d edges=%d edge_lines_with_a_deviation=%d classes_with_a_path_to_zero=%d largest_distance=%d\n",n,ncl,bad,ne,bade,qt,maxd);
    return 0;
}
