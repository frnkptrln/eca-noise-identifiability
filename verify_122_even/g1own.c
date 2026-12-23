/* g1own.c -- verifying session, night of 22 to 23 December 2026.  Own code.
 * Rule 122, even n <= 62: the whole one-flip graph G1 without an array over the 2^n states, and (option) a census
 * that certifies the list of cycles without Theorem 122:thm:checker.
 *
 * Phase 1 (cycles).  {0} and CB are stored.  Then every rotation class of states without 010 is visited through its
 *   lexicographically least rotation (necklaces by the recursion of Ruskey, pruned at a prefix that contains 010).
 *   From such a state x the orbit is followed with Brent's cycle search; it stops when the orbit returns to x (x is
 *   periodic: its cycle and all rotations of it are stored in a hash table state -> cycle), when the number of odd runs
 *   has dropped below that of x (x is not periodic), when a stored periodic state is met, or when a cycle is closed
 *   (that cycle is stored).  Every cycle other than CB consists of states without 010 (Theorem 122:thm:checker), and the
 *   least rotation of each of its states is visited; so every cycle is stored, given that theorem.
 * Phase 2 (edges, forward).  For one cycle of every rotation class, every state y of it and every cell j, the orbit of
 *   y + e_j is followed until it meets a stored state.  The edges of the rotated cycles are the rotated edges.
 * Phase 3 (census, option).  Backward from every rotation class of periodic states: all preimages, one representative
 *   per rotation class of states (as in basin.c).  If the classes visited contain 2^n states, every state lies in the
 *   basin of a stored cycle; then the list of cycles is complete, and this does not use Theorem 122:thm:checker.
 *   During the census every single flip of every visited state is looked up in the table; this gives the edges of G1
 *   a second time ("backward"), and the two edge sets are compared.
 * Then: strongly connected components (Tarjan), closed classes, codes, degrees at {0} and CB, paths to {0}.
 * Usage: g1own n census(0|1)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef uint64_t W;
static inline int pc(W x){ return __builtin_popcountll(x); }
static inline int ctz(W x){ return __builtin_ctzll(x); }
static int n; static W mask, ODD, EVEN;
static inline W bit(int i){ return ((W)1)<<i; }
static inline W rl(W x){ return ((x<<1)|(x>>(n-1)))&mask; }
static inline W rr(W x){ return ((x>>1)|(x<<(n-1)))&mask; }
static inline W rotk(W x,int k){ return k?(((x<<k)|(x>>(n-k)))&mask):x; }
static inline W F(W x){ W A=rl(x),C=rr(x); return ((~x&(A|C))|(x&(A^C)))&mask; }
static W Fslow(W x){ W y=0; for(int i=0;i<n;i++){ int a=(int)((x>>((i+n-1)%n))&1), b=(int)((x>>i)&1), c=(int)((x>>((i+1)%n))&1);
    if((122>>(4*a+2*b+c))&1) y|=bit(i); } return y; }
static inline W iso(W x){ return x&~rl(x)&~rr(x)&mask; }
static int codes(W x){ W A=rl(x),C=rr(x); int r=0;
  for(int v=0;v<8;v++){ W t=((v&4)?A:~A)&((v&2)?x:~x)&((v&1)?C:~C)&mask; if(t) r|=1<<v; } return r; }
static int kappa(W x){ W w=(x^rr(x))&mask; if(!w) return 0; int first=ctz(w), prev=first, k=0; w&=w-1;
  while(w){ int i=ctz(w); w&=w-1; if((i-prev)&1) k++; prev=i; } if((first+n-prev)&1) k++; return k; }

/* ---- table state -> cycle */
static W *hk; static uint32_t *hv; static uint64_t hcap=0, hcnt=0;
static inline uint64_t hsh(W x){ x*=0x9E3779B97F4A7C15ull; return x^(x>>29); }
static void hput(W x,uint32_t v);
static void hgrow(void){ uint64_t oc=hcap; W *ok=hk; uint32_t *ov=hv; hcap=hcap?2*hcap:(1u<<16); hk=calloc(hcap,sizeof(W)); hv=malloc(hcap*4); hcnt=0;
  for(uint64_t i=0;i<oc;i++) if(ok[i]) hput(ok[i]-1,ov[i]); free(ok); free(ov); }
static void hput(W x,uint32_t v){ if(2*(hcnt+1)>hcap) hgrow(); uint64_t h=hsh(x)&(hcap-1); while(hk[h]){ if(hk[h]==x+1){ hv[h]=v; return; } h=(h+1)&(hcap-1);} hk[h]=x+1; hv[h]=v; hcnt++; }
static inline int64_t hget(W x){ uint64_t h=hsh(x)&(hcap-1); while(hk[h]){ if(hk[h]==x+1) return hv[h]; h=(h+1)&(hcap-1);} return -1; }

static uint32_t ncyc=0, capc=0, nclass=0; static W *crep; static uint32_t *clen,*ccls,*clsrep; static uint8_t *ccodes; static uint64_t nper=0;
static uint32_t newcyc(void){ if(ncyc==capc){ capc=capc?2*capc:4096; crep=realloc(crep,capc*sizeof(W)); clen=realloc(clen,capc*4); ccls=realloc(ccls,capc*4);
    clsrep=realloc(clsrep,capc*4); ccodes=realloc(ccodes,capc); } return ncyc++; }
static void add_cycle(W x){ /* x periodic */
  if(hget(x)>=0) return; uint32_t cls=nclass++;
  for(int s=0;s<n;s++){ W y=rotk(x,s); if(hget(y)>=0) continue;
    uint32_t id=newcyc(); crep[id]=y; ccls[id]=cls; if(s==0) clsrep[cls]=id; W z=y; uint32_t len=0; int cm=0;
    do{ hput(z,id); cm|=codes(z); len++; z=F(z); if(len>2000000000u){ fprintf(stderr,"add_cycle: not periodic\n"); exit(3);} }while(z!=y);
    clen[id]=len; ccodes[id]=(uint8_t)cm; nper+=len; } }

static uint64_t nstart=0, maxbrent=0;
static void visit(W x){
  nstart++; if(x==0||x==mask) return;
  int k0=kappa(x); W hare=F(x); if(hare==x){ add_cycle(x); return; }
  if(kappa(hare)<k0) return;
  if(hget(x)>=0) return;
  W tort=x; uint64_t power=1, lam=1, steps=1;
  for(;;){
    if(tort==hare){ add_cycle(hare); break; }
    if(power==lam){ tort=hare; power<<=1; lam=0; if(hare==0||hare==mask) break; if(kappa(hare)<k0) break; if(hget(hare)>=0) break; }
    hare=F(hare); lam++; steps++;
    if(hare==x){ add_cycle(x); break; }
  }
  if(steps>maxbrent) maxbrent=steps; }
static int a[80]; static W cur;
static inline int bad(int t){ return t>=3 && a[t-2]==0 && a[t-1]==1 && a[t]==0; }
static void gen(int t,int p){
  if(t>n){ if(n%p==0 && !(a[n-1]==0&&a[n]==1&&a[1]==0) && !(a[n]==0&&a[1]==1&&a[2]==0)) visit(cur); return; }
  a[t]=a[t-p]; cur=(cur&~bit(t-1))|((W)a[t]<<(t-1)); if(!bad(t)) gen(t+1,p);
  for(int j=a[t-p]+1;j<=1;j++){ a[t]=j; cur=(cur&~bit(t-1))|((W)j<<(t-1)); if(!bad(t)) gen(t+1,t); } }

/* ---- hash set of 64-bit keys */
typedef struct { uint64_t *k; uint64_t cap,cnt; } HS;
static void hsins(HS*s,uint64_t key){
  if(2*(s->cnt+1)>s->cap){ uint64_t oc=s->cap; uint64_t *o=s->k; s->cap=oc?2*oc:(1u<<16); s->k=malloc(s->cap*8); memset(s->k,0xFF,s->cap*8); s->cnt=0;
    for(uint64_t i=0;i<oc;i++) if(o[i]!=~0ull) hsins(s,o[i]); free(o); }
  uint64_t h=hsh(key)&(s->cap-1); while(s->k[h]!=~0ull){ if(s->k[h]==key) return; h=(h+1)&(s->cap-1);} s->k[h]=key; s->cnt++; }
static int cmp64(const void*x,const void*y){ uint64_t p=*(const uint64_t*)x,q=*(const uint64_t*)y; return p<q?-1:p>q; }
static uint32_t *rot1;
static uint64_t expand(HS*s,uint64_t **out){ /* all rotations of the representative edges, sorted, without repetition */
  uint64_t cnt=s->cnt*(uint64_t)n, k=0; uint64_t *E=malloc((cnt+1)*8);
  for(uint64_t i=0;i<s->cap;i++) if(s->k[i]!=~0ull){ uint32_t c=(uint32_t)(s->k[i]>>32), d=(uint32_t)s->k[i]; for(int r=0;r<n;r++){ E[k++]=((uint64_t)c<<32)|d; c=rot1[c]; d=rot1[d]; } }
  qsort(E,k,8,cmp64); uint64_t u=0; for(uint64_t i=0;i<k;i++) if(i==0||E[i]!=E[i-1]) E[u++]=E[i]; *out=E; return u; }

/* ---- preimages (as in basin.c) */
static uint8_t fT[8]; static uint16_t TB[2][65536], INIT[2][2];
static void mk(void){ for(int v=0;v<8;v++) fT[v]=(122>>v)&1;
  for(int y=0;y<2;y++) for(int M=0;M<65536;M++){ int r=0; for(int st=0;st<4;st++){ int V=(M>>(4*st))&15, nv=0;
      for(int a_=0;a_<2;a_++) for(int b=0;b<2;b++) for(int c=0;c<2;c++) if(fT[4*a_+2*b+c]==y && ((V>>(2*b+c))&1)) nv|=1<<(2*a_+b);
      r|=nv<<(4*st); } TB[y][M]=(uint16_t)r; }
  for(int y1=0;y1<2;y1++) for(int y0=0;y0<2;y0++){ int r=0; for(int st=0;st<4;st++){ int p=st>>1,q=st&1;
      for(int a_=0;a_<2;a_++) for(int b=0;b<2;b++) if(fT[4*a_+2*b+p]==y1 && fT[4*b+2*p+q]==y0) r|=1<<(4*st+2*a_+b); } INIT[y1][y0]=(uint16_t)r; } }
static W *pb; static size_t pbn, pbcap;
static void preimages(W y){ static uint16_t Ms[80]; static int si[80]; static W sx[80]; pbn=0;
  Ms[n-1]=INIT[(int)((y>>(n-1))&1)][(int)(y&1)];
  for(int i=n-2;i>=1;i--){ Ms[i]=TB[(int)((y>>i)&1)][Ms[i+1]]; if(!Ms[i]) return; }
  for(int st=0;st<4;st++){ if(!((Ms[1]>>(4*st+st))&1)) continue;
    int sp=1; si[0]=1; sx[0]=(W)(st>>1)|((W)(st&1)<<1);
    while(sp){ sp--; int i=si[sp]; W x=sx[sp];
      while(i<n-1){ int a_=(int)((x>>(i-1))&1), b=(int)((x>>i)&1), yi=(int)((y>>i)&1); int V=(Ms[i+1]>>(4*st))&15;
        int ok0=(fT[4*a_+2*b]==yi)&&((V>>(2*b))&1), ok1=(fT[4*a_+2*b+1]==yi)&&((V>>(2*b+1))&1);
        if(ok0&&ok1){ si[sp]=i+1; sx[sp]=x|bit(i+1); sp++; } else if(ok1) x|=bit(i+1); else if(!ok0){ fprintf(stderr,"dead end\n"); exit(2); }
        i++; }
      if(pbn==pbcap){ pbcap=pbcap?2*pbcap:1024; pb=realloc(pb,pbcap*sizeof(W)); } pb[pbn++]=x; } } }
static int ndiv, divs[64], nmaxd, maxd[8];
static int period(W x){ int sym=0; for(int i=0;i<nmaxd;i++) if(rotk(x,maxd[i])==x){ sym=1; break; } if(!sym) return n;
  for(int i=0;i<ndiv;i++) if(rotk(x,divs[i])==x) return divs[i]; return n; }
static inline W flipmask(W b){ W A=rl(b),C=rr(b),A2=rl(A),C2=rr(C), I=b&~A&~C&mask; W c0=~b&(A|C)&mask, c1=b&~(A&~A2)&~(C&~C2)&mask; int k=pc(I);
  if(k==0) return c0|c1; if(k==1) return (c0|c1)&(I|rl(I)|rr(I)); if(k==2) return c0&rl(I)&rr(I); return 0; }
typedef struct { W can, st; } CS;
static int cmpcs(const void*x,const void*y){ W p=((const CS*)x)->can,q=((const CS*)y)->can; return p<q?-1:p>q; }

int main(int argc,char**argv){
  n=atoi(argv[1]); int census=argc>2?atoi(argv[2]):0;
  if(n<4||(n&1)||n>62) return 1;
  mask=bit(n)-1; ODD=EVEN=0; for(int i=0;i<n;i++){ if(i&1) ODD|=bit(i); else EVEN|=bit(i); }
  for(int d=1;d<n;d++) if(n%d==0) divs[ndiv++]=d;
  { int t=n; for(int p=2;p<=t;p++) if(t%p==0){ maxd[nmaxd++]=n/p; while(t%p==0) t/=p; } }
  mk();
  { W x=0x123456789ABCDEFull; for(int k=0;k<1000;k++){ x=x*6364136223846793005ull+1442695040888963407ull; W y=(x^(x>>31))&mask; if(F(y)!=Fslow(y)){ printf("rule formula wrong\n"); return 1; } } }
  hgrow();
  /* phase 1 */
  add_cycle(0); add_cycle(ODD);
  a[0]=0; cur=0; gen(1,1);
  uint32_t Z=(uint32_t)hget(0), CB=(uint32_t)hget(ODD);
  int checker_ok=1; for(uint64_t i=0;i<hcap;i++) if(hk[i]){ W x=hk[i]-1; if(iso(x) && x!=ODD && x!=EVEN) checker_ok=0; }
  printf("rule=122\nn=%d\ncycles=%u\nperiodic_states=%llu\n",n,ncyc,(unsigned long long)nper);
  rot1=malloc(ncyc*4); for(uint32_t c=0;c<ncyc;c++){ int64_t r=hget(rotk(crep[c],1)); if(r<0){ printf("rotation of a cycle not stored\n"); return 1; } rot1[c]=(uint32_t)r; }
  /* phase 2: forward edges */
  HS HF={0,0,0}; uint64_t maxfollow=0;
  for(uint32_t cl=0;cl<nclass;cl++){ uint32_t c0=clsrep[cl]; W y=crep[c0];
    do{ for(int j=0;j<n;j++){ W z=y^bit(j); int64_t u; uint64_t st=0; while((u=hget(z))<0){ z=F(z); if(++st>100000000ull){ printf("orbit of a single flip does not meet a stored state\n"); return 1; } }
        if(st>maxfollow) maxfollow=st; if((uint32_t)u!=c0) hsins(&HF,((uint64_t)c0<<32)|(uint32_t)u); }
      y=F(y); }while(y!=crep[c0]); }
  uint64_t *E; uint64_t ne=expand(&HF,&E);
  printf("edges=%llu\n",(unsigned long long)ne);
  /* phase 3: census and backward edges */
  if(census){ HS HB={0,0,0}; uint64_t classes=0, states=0, badroot=0; size_t cap=1<<16, sp=0; W *stk=malloc(cap*sizeof(W));
    CS *cs=NULL; size_t csc=0;
    for(uint32_t cl=0;cl<nclass;cl++){ uint32_t c0=clsrep[cl]; uint32_t L=clen[c0]; if(L>csc){ csc=2*(size_t)L; cs=realloc(cs,csc*sizeof(CS)); }
      W y=crep[c0]; for(uint32_t i=0;i<L;i++){ W m_=y; for(int r=1;r<n;r++){ W t=rotk(y,r); if(t<m_) m_=t; } cs[i].can=m_; cs[i].st=y; y=F(y); }
      qsort(cs,L,sizeof(CS),cmpcs);
      for(uint32_t i=0;i<L;i++){ if(i>0 && cs[i].can==cs[i-1].can) continue; W root=cs[i].st; sp=0; stk[sp++]=root;
        while(sp){ W s=stk[--sp]; int d=period(s); classes++; states+=d;
          /* single flips of s that are periodic states of another cycle: edges into c0 */
          if(checker_ok){ W al=flipmask(s); if(pc(s^ODD)==1||pc(s^EVEN)==1){ if(CB!=c0) hsins(&HB,((uint64_t)CB<<32)|c0); }
            while(al){ int j=ctz(al); al&=al-1; int64_t u=hget(s^bit(j)); if(u>=0 && (uint32_t)u!=c0) hsins(&HB,((uint64_t)(uint32_t)u<<32)|c0); } }
          else for(int j=0;j<n;j++){ int64_t u=hget(s^bit(j)); if(u>=0 && (uint32_t)u!=c0) hsins(&HB,((uint64_t)(uint32_t)u<<32)|c0); }
          preimages(s); int isroot=(s==root), nperpre=0;
          for(size_t q=0;q<pbn;q++){ W x=pb[q]; if(isroot && hget(x)>=0){ nperpre++; continue; }
            if(d<n){ int keep=1; for(int k=d;k<n;k+=d) if(rotk(x,k)<x){ keep=0; break; } if(!keep) continue; }
            if(sp==cap){ cap*=2; stk=realloc(stk,cap*sizeof(W)); } stk[sp++]=x; }
          if(isroot && nperpre!=1) badroot++; } } }
    /* number of binary necklaces of length n */
    uint64_t neck=0; for(int d=1;d<=n;d++) if(n%d==0){ int phi=0; for(int k=1;k<=d;k++){ int g=k,h=d; while(h){ int t=g%h; g=h; h=t; } if(g==1) phi++; } neck+=(uint64_t)phi<<(n/d); } neck/=n;
    printf("census_rotation_classes=%llu (necklaces of length n: %llu)\ncensus_states=%llu (2^n = %llu)\ncensus_complete=%d\nroots_with_wrong_periodic_preimage_count=%llu\n",
      (unsigned long long)classes,(unsigned long long)neck,(unsigned long long)states,(unsigned long long)bit(n),states==bit(n)&&classes==neck,(unsigned long long)badroot);
    uint64_t *EB; uint64_t nb=expand(&HB,&EB); int same=(nb==ne); if(same) for(uint64_t i=0;i<ne;i++) if(E[i]!=EB[i]){ same=0; break; }
    printf("backward_edges=%llu\nforward_and_backward_edge_sets_equal=%d\n",(unsigned long long)nb,same); free(EB); }
  printf("all_periodic_states_without_010_except_CB=%d\n",checker_ok);
  /* strongly connected components, closed classes */
  uint32_t *off=calloc(ncyc+2,4); for(uint64_t i=0;i<ne;i++) off[(E[i]>>32)+1]++; for(uint32_t c=1;c<=ncyc;c++) off[c]+=off[c-1];
  uint32_t *idx=calloc(ncyc,4),*low=calloc(ncyc,4),*scc=calloc(ncyc,4),*stk2=malloc(ncyc*4),*cs2=malloc(ncyc*4),*ci=malloc(ncyc*4); uint8_t *onst=calloc(ncyc,1);
  uint32_t counter=0, sp2=0, nscc=0;
  for(uint32_t r=0;r<ncyc;r++) if(!idx[r]){ uint32_t cp=0; cs2[0]=r; ci[0]=off[r]; idx[r]=low[r]=++counter; stk2[sp2++]=r; onst[r]=1;
    while(1){ uint32_t v=cs2[cp]; if(ci[cp]<off[v+1]){ uint32_t w=(uint32_t)E[ci[cp]++];
        if(!idx[w]){ idx[w]=low[w]=++counter; stk2[sp2++]=w; onst[w]=1; cp++; cs2[cp]=w; ci[cp]=off[w]; }
        else if(onst[w] && idx[w]<low[v]) low[v]=idx[w]; }
      else { if(low[v]==idx[v]){ nscc++; uint32_t w; do{ w=stk2[--sp2]; onst[w]=0; scc[w]=nscc; }while(w!=v); }
        if(cp==0) break; cp--; if(low[v]<low[cs2[cp]]) low[cs2[cp]]=low[v]; } } }
  uint8_t *open=calloc(nscc+1,1); uint32_t *ssize=calloc(nscc+1,4); uint8_t *scodes=calloc(nscc+1,1);
  for(uint64_t i=0;i<ne;i++){ uint32_t c=(uint32_t)(E[i]>>32),d=(uint32_t)E[i]; if(scc[c]!=scc[d]) open[scc[c]]=1; }
  for(uint32_t c=0;c<ncyc;c++){ ssize[scc[c]]++; scodes[scc[c]]|=ccodes[c]; }
  uint32_t nclosed=0; for(uint32_t s=1;s<=nscc;s++) if(!open[s]) nclosed++;
  printf("sccs=%u\nclosed_classes=%u\n",nscc,nclosed);
  for(uint32_t s=1;s<=nscc;s++) if(!open[s]){ printf("closed_class: size=%u codes=",ssize[s]); for(int v=0;v<8;v++) if((scodes[s]>>v)&1) printf("%d",v);
     printf(" zero_in=%d cb_in=%d\n",scc[Z]==s,scc[CB]==s); }
  uint32_t indZ=0,indCB=0,outZ=0,outCB=0; for(uint64_t i=0;i<ne;i++){ uint32_t c=(uint32_t)(E[i]>>32),d=(uint32_t)E[i]; if(d==Z) indZ++; if(d==CB) indCB++; if(c==Z) outZ++; if(c==CB) outCB++; }
  /* cycles with a path to {0}: reverse search */
  uint32_t *roff=calloc(ncyc+2,4), *radj=malloc((ne+1)*4); for(uint64_t i=0;i<ne;i++) roff[((uint32_t)E[i])+1]++; for(uint32_t c=1;c<=ncyc;c++) roff[c]+=roff[c-1];
  { uint32_t *pos=malloc((ncyc+1)*4); memcpy(pos,roff,(ncyc+1)*4); for(uint64_t i=0;i<ne;i++) radj[pos[(uint32_t)E[i]]++]=(uint32_t)(E[i]>>32); free(pos); }
  uint8_t *reach=calloc(ncyc,1); uint32_t *qu=malloc(ncyc*4); uint32_t qh=0,qt=0; reach[Z]=1; qu[qt++]=Z;
  while(qh<qt){ uint32_t v=qu[qh++]; for(uint32_t i=roff[v];i<roff[v+1];i++){ uint32_t w=radj[i]; if(!reach[w]){ reach[w]=1; qu[qt++]=w; } } }
  printf("in_degree_of_zero=%u\ncycles_with_path_to_zero=%u\nin_degree_of_cb=%u\nout_degree_of_zero=%u\nout_degree_of_cb=%u\n",indZ,qt,indCB,outZ,outCB);
  printf("zero_in_closed=%d cb_in_closed=%d\n",!open[scc[Z]],!open[scc[CB]]);
#ifdef REVCHECK
  /* Added at 04:02 after the runs of out/g1own_N.txt; without -DREVCHECK the program is the one that wrote them.
     A second way to see that there is exactly one closed class, without the components: fix a cycle w of a closed
     class; if every cycle has a directed path to w, every closed class contains w. */
  { uint32_t w=0; for(uint32_t c=0;c<ncyc;c++) if(!open[scc[c]]){ w=c; break; }
    uint8_t *re2=calloc(ncyc,1); uint32_t h2=0,t2=0; re2[w]=1; qu[t2++]=w;
    while(h2<t2){ uint32_t v=qu[h2++]; for(uint32_t i=roff[v];i<roff[v+1];i++){ uint32_t x=radj[i]; if(!re2[x]){ re2[x]=1; qu[t2++]=x; } } }
    printf("cycles_with_path_to_one_cycle_of_a_closed_class=%u (all cycles: %u)\n",t2,ncyc); }
#endif
  printf("rotation_classes_of_cycles=%u\nstart_states=%llu\nmax_brent_steps=%llu\nmax_steps_of_a_single_flip_to_a_stored_state=%llu\n",nclass,(unsigned long long)nstart,(unsigned long long)maxbrent,(unsigned long long)maxfollow);
  return 0; }
