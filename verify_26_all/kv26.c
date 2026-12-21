/* kv26.c -- all k_v of rule 26 from the definitions of Section 2 of the paper: resistances V(C,C') and R(C -> D_v) for all cycles,
 * gamma(C) as the least weight of a spanning in-tree for every root, k_v = min_C [gamma(C) + R(C -> D_v)] - gamma_min.
 * Resistances: 0-1 breadth-first search from the states of C, a step x -> Fx at cost 0, a flip at cost 1.  This is exact: a step
 * x -> y of the chain costs H(Fx, y), that is Fx and then H(Fx, y) flips; and a flip of a state x of C itself is a flip after the step
 * from the predecessor of x in C.  (tested against the full matrix H(Fx, y) in kv_small.py)
 * In-trees: own Chu-Liu/Edmonds with contraction (tested against exhaustive search over all in-trees in kv_small.py).
 * usage: kv26 n [dump]    dump: prints the matrix V and R for kv_small.py */
#include "rule26.h"
#define INF 1000000
static int m; static int *V;            /* V[i*m+j] */
static int intree(const int*W0,int k,int root){     /* k nodes, dense weights, every node but root chooses an out-edge; no circuits */
    int*W=malloc(sizeof(int)*k*k); memcpy(W,W0,sizeof(int)*k*k); long total=0;
    for(;;){
        int*best=malloc(sizeof(int)*k),*to=malloc(sizeof(int)*k),*mark=calloc(k,sizeof(int)),*comp=malloc(sizeof(int)*k);
        for(int i=0;i<k;i++){ best[i]=INF; to[i]=-1; if(i!=root) for(int j=0;j<k;j++) if(j!=i&&W[i*k+j]<best[i]){ best[i]=W[i*k+j]; to[i]=j; } }
        for(int i=0;i<k;i++) if(i!=root) total+=best[i];
        for(int i=0;i<k;i++) comp[i]=-1;
        int nc=0,circ=0;
        for(int i=0;i<k;i++) if(!mark[i]){ int j=i; while(j!=-1&&!mark[j]){ mark[j]=i+1; j= j==root?-1:to[j]; }
            if(j!=-1&&mark[j]==i+1&&comp[j]<0){ circ++; int q=j; do{ comp[q]=nc; q=to[q]; }while(q!=j); nc++; } }
        if(!circ){ free(best);free(to);free(mark);free(comp);free(W); return (int)total; }
        for(int i=0;i<k;i++) if(comp[i]<0) comp[i]=nc++;
        int*N=malloc(sizeof(int)*nc*nc); for(int i=0;i<nc*nc;i++) N[i]=INF;
        for(int i=0;i<k;i++) if(i!=root) for(int j=0;j<k;j++) if(comp[i]!=comp[j]){ int w=W[i*k+j]-best[i]; int*q=&N[comp[i]*nc+comp[j]]; if(w<*q) *q=w; }
        root=comp[root]; free(W); W=N; k=nc; free(best);free(to);free(mark);free(comp);
    }
}
int main(int argc,char**argv){
    ring(atoi(argv[1])); long N=MASK+1; int*id=malloc(sizeof(int)*N); for(long i=0;i<N;i++) id[i]=-1; uint8_t*seen=calloc(N,1);
    u64*rep=malloc(sizeof(u64)*N); m=0;
    for(long x=0;x<N;x++) if(!seen[x]){ u64 y=x; while(!seen[y]){ seen[y]=1; y=F(y); } if(seen[y]==1){ u64 z=y; do{ id[z]=m; z=F(z);}while(z!=y); rep[m++]=y; } for(y=x;seen[y]==1;y=F(y)) seen[y]=2; }
    V=malloc(sizeof(int)*m*m); int(*R)[8]=malloc(sizeof(int)*8*m); int*dist=malloc(sizeof(int)*N); uint32_t*cur=malloc(4*N),*nxt=malloc(4*N);
    for(int c=0;c<m;c++){
        for(long i=0;i<N;i++) dist[i]=INF;
        for(int j=0;j<m;j++) V[c*m+j]=INF;
        for(int v=0;v<8;v++) R[c][v]=INF;
        long nc=0; u64 z=rep[c]; do{ dist[z]=0; cur[nc++]=z; z=F(z); }while(z!=rep[c]);
        for(int d=0;nc;d++){                                    /* closed under F at cost d, then one flip */
            for(long q=0;q<nc;q++){ u64 f=F(cur[q]); if(dist[f]>d){ dist[f]=d; cur[nc++]=f; } }
            long nn=0; for(long q=0;q<nc;q++){ u64 x=cur[q]; if(id[x]>=0&&V[c*m+id[x]]>d) V[c*m+id[x]]=d;
                for(int i=0;i<n;i++){ int v=((x>>((i+n-1)%n)&1)<<2)|((x>>i&1)<<1)|(x>>((i+1)%n)&1); if(R[c][v]>d) R[c][v]=d; }
                for(int i=0;i<n;i++){ u64 y=x^(1ULL<<i); if(dist[y]>d+1){ dist[y]=d+1; nxt[nn++]=y; } } }
            uint32_t*t=cur; cur=nxt; nxt=t; nc=nn; }
    }
    int*g=malloc(sizeof(int)*m),gm=INF; for(int c=0;c<m;c++){ g[c]= m==1?0:intree(V,m,c); if(g[c]<gm) gm=g[c]; }
    int k[8],ks=0; for(int v=0;v<8;v++){ k[v]=INF; for(int c=0;c<m;c++) if(g[c]+R[c][v]<k[v]) k[v]=g[c]+R[c][v]; k[v]-=gm; if(k[v]>ks) ks=k[v]; }
    int nsel=0,sel111=0; for(int c=0;c<m;c++) if(g[c]==gm){ nsel++; u64 z=rep[c]; int h=0; do{h|=has111(z);z=F(z);}while(z!=rep[c]); sel111+=h; }
    int pow2=!(n&(n-1)), pow4=pow2&&(__builtin_ctz(n)%2==0), th= pow4?2:(inW(n)&&!pow2)?0:1;
    printf("n=%d: cycles %d, gamma_min %d (m-1 = %d), selected cycles %d (with 111: %d), zero state selected %d; k_v (000..111) =",n,m,gm,m-1,nsel,sel111,g[id[0]]==gm);
    for(int v=0;v<8;v++) printf(" %d",k[v]);
    int others=0; for(int v=0;v<7;v++) if(k[v]) others=1;
    printf("; k* = %d, Theorem 6: %d %s; k* = k_111: %s; k_v = 0 for v != 111: %s\n",ks,th,ks==th?"ok":"DIFFERENT",ks==k[7]?"yes":"NO",others?"no":"yes");
    if(argc>2){ printf("DUMP %d\n",m); for(int i=0;i<m;i++){ for(int j=0;j<m;j++) printf("%d ",V[i*m+j]); for(int v=0;v<8;v++) printf("%d ",R[i][v]); printf("%llu %d\n",(unsigned long long)rep[i],g[i]); } }
    return ks!=th;
}
