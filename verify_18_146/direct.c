/* direct.c -- verification of proofs_18_146, written by the verifying session.
 * Everything from the definitions of Section 2 of the paper, on all 2^n states:
 *   cycles; V(C,C') and R(C -> D_v) by a 0-1 breadth-first search from every cycle
 *   (moves: x -> F x at cost 0, x -> x + e_j at cost 1; from a cycle this is the resistance of the paper);
 *   gamma(C) for every cycle by Edmonds' algorithm (minimum in-tree rooted at C);
 *   k_v by display (1) of the paper; the one-flip graph G1 (edges of weight 1), its closed classes,
 *   and whether every cycle reaches {0} in G1.
 * usage: direct RULE N      output: one block of "key value" lines on stdout
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>

static int n, rule; static uint32_t NS, MASK;
static uint32_t *F; static int32_t *cyc; static uint8_t *cm, *dist;

static uint32_t step(uint32_t x){
  uint32_t y=0;
  for(int i=0;i<n;i++){
    int a=(x>>((i+n-1)%n))&1, b=(x>>i)&1, c=(x>>((i+1)%n))&1;
    if((rule>>(4*a+2*b+c))&1) y|=1u<<i;
  }
  return y;
}
static uint8_t codes(uint32_t x){
  uint8_t r=0;
  for(int i=0;i<n;i++){
    int a=(x>>((i+n-1)%n))&1, b=(x>>i)&1, c=(x>>((i+1)%n))&1;
    r|=1u<<(4*a+2*b+c);
  }
  return r;
}
/* Edmonds / Chu-Liu: minimum arborescence rooted at root, edges u->v, every non-root node gets one incoming edge */
typedef struct {int u,v; long w;} edge;
static long dmst(int root,int V,int E,edge *e0){
  edge *e=malloc(sizeof(edge)*E); memcpy(e,e0,sizeof(edge)*E);
  long res=0; long *in=malloc(sizeof(long)*V); int *pre=malloc(sizeof(int)*V),*id=malloc(sizeof(int)*V),*vis=malloc(sizeof(int)*V);
  for(;;){
    for(int i=0;i<V;i++) in[i]=-1;
    for(int i=0;i<E;i++) if(e[i].u!=e[i].v && (in[e[i].v]<0 || e[i].w<in[e[i].v])){ in[e[i].v]=e[i].w; pre[e[i].v]=e[i].u; }
    for(int i=0;i<V;i++) if(i!=root && in[i]<0){ fprintf(stderr,"no arborescence\n"); exit(2); }
    int cnt=0; for(int i=0;i<V;i++){ id[i]=-1; vis[i]=-1; } in[root]=0;
    for(int i=0;i<V;i++){
      res+=in[i]; int v=i;
      while(vis[v]!=i && id[v]==-1 && v!=root){ vis[v]=i; v=pre[v]; }
      if(v!=root && id[v]==-1){ for(int u=pre[v];u!=v;u=pre[u]) id[u]=cnt; id[v]=cnt++; }
    }
    if(cnt==0) break;
    for(int i=0;i<V;i++) if(id[i]==-1) id[i]=cnt++;
    for(int i=0;i<E;i++){ int v=e[i].v; e[i].u=id[e[i].u]; e[i].v=id[e[i].v]; if(e[i].u!=e[i].v) e[i].w-=in[v]; }
    V=cnt; root=id[root];
  }
  free(e); free(in); free(pre); free(id); free(vis); return res;
}

int main(int argc,char **argv){
  rule=atoi(argv[1]); n=atoi(argv[2]); NS=1u<<n; MASK=NS-1;
  F=malloc(4*(size_t)NS); cyc=malloc(4*(size_t)NS); cm=malloc(NS); dist=malloc(NS);
  int32_t *ends=malloc(4*(size_t)NS); uint32_t *stk=malloc(4*(size_t)NS); int32_t *mark=malloc(4*(size_t)NS);
  for(uint32_t x=0;x<NS;x++){ F[x]=step(x); cm[x]=codes(x); cyc[x]=-1; ends[x]=-1; mark[x]=-1; }
  /* cycles */
  int m=0; uint32_t *rep=NULL; int *len=NULL;
  for(uint32_t s=0;s<NS;s++){
    if(ends[s]>=0) continue;
    uint32_t sp=0; uint32_t x=s;
    while(ends[x]<0 && mark[x]!=(int32_t)s){ mark[x]=s; stk[sp++]=x; x=F[x]; }
    int id;
    if(ends[x]>=0) id=ends[x];
    else { /* new cycle through x */
      id=m++; rep=realloc(rep,4*m); len=realloc(len,sizeof(int)*m); rep[id]=x; len[id]=0;
      uint32_t y=x; do{ cyc[y]=id; if(y<rep[id]) rep[id]=y; len[id]++; y=F[y]; }while(y!=x);
    }
    while(sp) ends[stk[--sp]]=id;
  }
  long nper=0; for(int i=0;i<m;i++) nper+=len[i];
  int zero=cyc[0], one=cyc[MASK];   /* one = -1 if the state 1 is not periodic */
  /* V and R(C -> D_v) */
  long *V=malloc(sizeof(long)*m*m); int *RD=malloc(sizeof(int)*m*8);
  uint32_t *cur=malloc(4*(size_t)NS), *nxt=malloc(4*(size_t)NS);
  for(int c=0;c<m;c++){
    memset(dist,255,NS); uint32_t nc=0, nn=0;
    uint32_t y=rep[c]; do{ dist[y]=0; cur[nc++]=y; y=F[y]; }while(y!=rep[c]);
    for(int d=0; nc>0; d++){
      for(uint32_t i=0;i<nc;i++){ uint32_t z=F[cur[i]]; if(dist[z]>d){ dist[z]=d; cur[nc++]=z; } }
      nn=0;
      for(uint32_t i=0;i<nc;i++) for(int j=0;j<n;j++){ uint32_t z=cur[i]^(1u<<j); if(dist[z]==255){ dist[z]=d+1; nxt[nn++]=z; } }
      uint32_t *t=cur; cur=nxt; nxt=t; nc=nn;
    }
    for(int c2=0;c2<m;c2++) V[c*m+c2]=dist[rep[c2]];
    for(int v=0;v<8;v++) RD[c*8+v]=1000;
    for(uint32_t x=0;x<NS;x++) for(int v=0;v<8;v++) if((cm[x]>>v)&1) if(dist[x]<RD[c*8+v]) RD[c*8+v]=dist[x];
  }
  /* gamma */
  int E=0; edge *e=malloc(sizeof(edge)*(size_t)m*m);
  for(int a=0;a<m;a++) for(int b=0;b<m;b++) if(a!=b){ e[E].u=b; e[E].v=a; e[E].w=V[a*m+b]; E++; }  /* reversed: in-tree */
  long *gam=malloc(sizeof(long)*m), gmin=-1;
  for(int c=0;c<m;c++){ gam[c]= (m==1)?0:dmst(c,m,E,e); if(gmin<0||gam[c]<gmin) gmin=gam[c]; }
  int nsel=0; for(int c=0;c<m;c++) if(gam[c]==gmin) nsel++;
  long k[8], kst=0;
  for(int v=0;v<8;v++){ long b=-1; for(int c=0;c<m;c++){ if(RD[c*8+v]>=1000) continue; long t=gam[c]+RD[c*8+v]; if(b<0||t<b) b=t; } k[v]=b-gmin; if(k[v]>kst) kst=k[v]; }
  /* G1: reach[c] = cycle c reaches {0} along edges of weight 1; closed classes */
  char *adj=calloc((size_t)m*m,1);
  for(int a=0;a<m;a++) for(int b=0;b<m;b++) if(a!=b && V[a*m+b]==1) adj[a*m+b]=1;
  /* cross-check Lemma 2.3: edge iff the orbit of some flip of some state of a ends on b */
  long mism=0; char *adj2=calloc((size_t)m*m,1);
  for(uint32_t x=0;x<NS;x++) if(cyc[x]>=0) for(int j=0;j<n;j++){ int b=ends[x^(1u<<j)]; if(b!=cyc[x]) adj2[cyc[x]*m+b]=1; }
  for(long i=0;i<(long)m*m;i++) if(adj[i]!=adj2[i]) mism++;
  /* transitive closure */
  char *rc=malloc((size_t)m*m); memcpy(rc,adj,(size_t)m*m); for(int a=0;a<m;a++) rc[a*m+a]=1;
  for(int k2=0;k2<m;k2++) for(int a=0;a<m;a++) if(rc[a*m+k2]) for(int b=0;b<m;b++) if(rc[k2*m+b]) rc[a*m+b]=1;
  int allreach=1; for(int a=0;a<m;a++) if(!rc[a*m+zero]) allreach=0;
  /* closed classes: scc of a is closed iff every b reachable from a reaches a */
  int nclosed=0, inclosed=0; int *clid=malloc(sizeof(int)*m); for(int a=0;a<m;a++) clid[a]=-1;
  for(int a=0;a<m;a++){
    int closed=1; for(int b=0;b<m;b++) if(rc[a*m+b] && !rc[b*m+a]) closed=0;
    if(closed){ inclosed++; if(clid[a]<0){ for(int b=0;b<m;b++) if(rc[a*m+b]) clid[b]=nclosed; nclosed++; } }
  }
  int selclosed=1; for(int a=0;a<m;a++){ int closed=(clid[a]>=0); if((gam[a]==gmin)!=closed) selclosed=0; }
  int zeroout=0; for(int b=0;b<m;b++) if(adj[zero*m+b]) zeroout++;
  /* selected cycles: on one parity? contain which codes */
  int selcodes=0, sel_onepar=1, n_onepar_cycles=0, onepar_all_selected=1;
  for(int c=0;c<m;c++){
    int cc=0, op=1; uint32_t y=rep[c];
    do{ cc|=cm[y]; uint32_t ev=0x55555555u&MASK, od=0xAAAAAAAAu&MASK; if((n&1) || ((y&ev)&&(y&od))) op=0; y=F[y]; }while(y!=rep[c]);
    if(gam[c]==gmin){ selcodes|=cc; if(!op) sel_onepar=0; }
    if(op){ n_onepar_cycles++; if(gam[c]!=gmin) onepar_all_selected=0; }
  }
  printf("rule %d n %d\n",rule,n);
  long ne=0; for(long i=0;i<(long)m*m;i++) ne+=adj[i];
  printf("cycles %d periodic_states %ld gamma_min %ld m_minus_1 %d selected %d g1_edges %ld\n",m,nper,gmin,m-1,nsel,ne);
  printf("k"); for(int v=0;v<8;v++) printf("%c%ld",v?'-':' ',k[v]); printf(" kstar %ld\n",kst);
  printf("zero_selected %d zero_selected_alone %d out_edges_of_zero %d\n",gam[zero]==gmin,(gam[zero]==gmin)&&nsel==1,zeroout);
  printf("every_cycle_reaches_zero_in_G1 %d closed_classes %d cycles_in_closed_classes %d selected_equals_closed %d lemma23_mismatches %ld\n",allreach,nclosed,inclosed,selclosed,mism);
  printf("codes_on_selected_cycles %d selected_all_on_one_parity %d cycles_on_one_parity %d all_of_them_selected %d\n",selcodes,sel_onepar,n_onepar_cycles,onepar_all_selected);
  if(one>=0){
    long minv=1000; for(int a=0;a<m;a++) if(a!=one && V[a*m+one]<minv) minv=V[a*m+one];
    int exE=0; for(int a=0;a<m;a++) if(a!=one && gam[one]>=gam[a]+V[a*m+one]-1) exE=1;   /* Lemma 2(c) of the document */
    printf("state_one_periodic 1 gamma_one_minus_gamma_min %ld min_V_to_one %ld V_zero_to_one %ld contains111_on_selected %d exists_E_of_Lemma_2c %d\n",gam[one]-gmin,minv,V[zero*m+one],(selcodes>>7)&1,exE);
  } else printf("state_one_periodic 0 contains111_on_selected %d\n",(selcodes>>7)&1);
  printf("\n");
  return 0;
}
