/* defs.c -- k_v, k*, gamma, Sel from the definitions of Section 2, nothing else (no closed classes used).
 * usage: defs RULE NMIN NMAX [v]
 * V(C,C') = least resistance of a path: 0-1 breadth-first search on two layers.
 *   layer 0: a state x of the path;  layer 1: F(x) with some cells already flipped.
 *   x(0) -> F(x)(1) cost 0;  z(1) -> z+e_j (1) cost 1;  z(1) -> z(0) cost 0.
 * gamma(C): minimum weight in-tree rooted at C, by the algorithm of Chu-Liu and Edmonds (dense, for every root).
 * R(C -> D_v): least layer-0 distance over the states that contain v (path of length 0 allowed).
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define INF 1000000
static int rule,n; static uint32_t N,mask;
static inline int cell(uint32_t x,int i){ i%=n; if(i<0)i+=n; return (x>>i)&1; }
static uint32_t F(uint32_t x){ uint32_t y=0; for(int i=0;i<n;i++){ int v=4*cell(x,i-1)+2*cell(x,i)+cell(x,i+1); if((rule>>v)&1) y|=1u<<i; } return y; }
static int codes(uint32_t x){ int m=0; for(int i=0;i<n;i++) m|=1<<(4*cell(x,i-1)+2*cell(x,i)+cell(x,i+1)); return m; }
/* Edmonds: in-tree towards root on nodes 0..k-1 with weights w[u][v] (edge u->v). returns weight */
static long edmonds(int k,int root,int **w0){
  int *id=malloc(k*sizeof(int)),*vis=malloc(k*sizeof(int)),*out=malloc(k*sizeof(int)); long *mn=malloc(k*sizeof(long));
  long **w=malloc(k*sizeof(long*)); for(int i=0;i<k;i++){ w[i]=malloc(k*sizeof(long)); for(int j=0;j<k;j++) w[i][j]= i==j?INF:w0[i][j]; }
  long res=0; int K=k;
  while(1){
    for(int u=0;u<k;u++){ mn[u]=INF; out[u]=-1; if(u==root) continue; for(int v=0;v<k;v++) if(v!=u && w[u][v]<mn[u]){ mn[u]=w[u][v]; out[u]=v; } }
    for(int u=0;u<k;u++) if(u!=root) res+=mn[u];
    for(int u=0;u<k;u++){ id[u]=-1; vis[u]=-1; }
    int cnt=0;
    for(int u=0;u<k;u++){ int v=u; while(vis[v]!=u && id[v]==-1 && v!=root){ vis[v]=u; v=out[v]; }
      if(v!=root && id[v]==-1){ /* circuit */ int x=out[v]; id[v]=cnt; while(x!=v){ id[x]=cnt; x=out[x]; } cnt++; } }
    if(cnt==0) break;
    for(int u=0;u<k;u++) if(id[u]==-1) id[u]=cnt++;
    long **nw=malloc(cnt*sizeof(long*)); for(int i=0;i<cnt;i++){ nw[i]=malloc(cnt*sizeof(long)); for(int j=0;j<cnt;j++) nw[i][j]=INF; }
    for(int u=0;u<k;u++) for(int v=0;v<k;v++) if(u!=v && id[u]!=id[v]){ long c=w[u][v]-(u==root?0:mn[u]); if(c<nw[id[u]][id[v]]) nw[id[u]][id[v]]=c; }
    for(int i=0;i<k;i++) free(w[i]); free(w); w=nw; root=id[root]; k=cnt;
  }
  for(int i=0;i<k;i++) free(w[i]); free(w); free(id);free(vis);free(out);free(mn); (void)K; return res;
}
int main(int argc,char**argv){
  rule=atoi(argv[1]); int a=atoi(argv[2]),b=atoi(argv[3]); int verb=argc>4;
  for(n=a;n<=b;n++){
    N=1u<<n; mask=N-1; uint32_t *f=malloc(N*4); int *cd=malloc(N*4),*lab=malloc(N*4); int m=0; uint32_t *rep=malloc(N*4);
    for(uint32_t x=0;x<N;x++){ f[x]=F(x); cd[x]=codes(x); lab[x]=-1; }
    for(uint32_t x=0;x<N;x++){ uint32_t y=x; for(int t=0;t<(int)N && t<=(int)N;t++){ y=f[y]; if(y==x) break; if(t>4000000) break; }
      if(y==x && lab[x]<0){ uint32_t z=x; do{ lab[z]=m; z=f[z]; }while(z!=x); rep[m++]=x; } }
    /* note: the test "F^t x = x for some t<=N" above is the definition of a periodic state */
    int **V=malloc(m*sizeof(int*)); int (*R)[8]=malloc(m*sizeof *R); int *d=malloc(2*N*4); uint32_t *dq=malloc((size_t)(8*N*(n+3))*4); size_t cap=(size_t)8*N*(n+3);
    for(int c=0;c<m;c++){ V[c]=malloc(m*sizeof(int)); for(int i=0;i<m;i++) V[c][i]=INF; for(int v=0;v<8;v++) R[c][v]=INF;
      for(uint32_t i=0;i<2*N;i++) d[i]=INF; size_t h=cap/2,t=cap/2; uint32_t z=rep[c]; do{ d[z]=0; dq[t++]=z; z=f[z]; }while(z!=rep[c]);
      while(h<t){ uint32_t q=dq[h++]; int dist=d[q]; if(q<N){ uint32_t r=N+f[q]; if(dist<d[r]){ d[r]=dist; dq[--h]=r; } }
        else { uint32_t s=q-N; if(dist<d[s]){ d[s]=dist; dq[--h]=s; } for(int j=0;j<n;j++){ uint32_t r=N+(s^(1u<<j)); if(dist+1<d[r]){ d[r]=dist+1; dq[t++]=r; } } }
        if(h<8||t+n+8>cap){ fprintf(stderr,"queue\n"); return 1; } }
      for(uint32_t x=0;x<N;x++){ if(lab[x]>=0 && d[x]<V[c][lab[x]]) V[c][lab[x]]=d[x]; for(int v=0;v<8;v++) if((cd[x]>>v)&1) if(d[x]<R[c][v]) R[c][v]=d[x]; } }
    long *g=malloc(m*sizeof(long)),gm=1L<<40; for(int c=0;c<m;c++){ g[c]= m==1?0:edmonds(m,c,V); if(g[c]<gm) gm=g[c]; }
    int kv[8],ks=0; for(int v=0;v<8;v++){ long best=1L<<40; for(int c=0;c<m;c++) if(g[c]+R[c][v]<best) best=g[c]+R[c][v]; kv[v]=(int)(best-gm); if(kv[v]>ks) ks=kv[v]; }
    int ns=0,cs=0,zs=0; for(int c=0;c<m;c++) if(g[c]==gm){ ns++; if(rep[c]==0) zs=1; uint32_t z=rep[c]; do{ cs|=cd[z]; z=f[z]; }while(z!=rep[c]); }
    printf("rule %3d n %2d m %4d gmin %4ld (gmin-(m-1)=%ld) selected %4d zero_selected %d codes_of_Sel %02x k_v[000..111] %d%d%d%d%d%d%d%d kstar %d\n",rule,n,m,gm,gm-(m-1),ns,zs,cs,kv[0],kv[1],kv[2],kv[3],kv[4],kv[5],kv[6],kv[7],ks);
    if(verb) for(int c=0;c<m;c++){ printf("   cycle %d rep ",c); for(int i=0;i<n;i++) putchar('0'+cell(rep[c],i)); printf(" gamma-gmin %ld  V:",g[c]-gm); if(m<=12) for(int i=0;i<m;i++) if(i!=c) printf(" %d:%d",i,V[c][i]); puts(""); }
    fflush(stdout);
    for(int c=0;c<m;c++) free(V[c]); free(V);free(R);free(d);free(dq);free(g);free(f);free(cd);free(lab);free(rep);
  }
}
