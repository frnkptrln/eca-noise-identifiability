/* sample128.c -- verification of proofs_18_146, written by the verifying session.
 * Samples of cycles of rule 18 or 146 on a ring of n <= 128 cells (128-bit words) and, for every sampled cycle
 * other than {0}, a search for a directed path of G1 to {0} with at most two edges.  The search can only confirm
 * a path.  Own code; it shares nothing with the author's sample64.c (which stops at 64 cells).
 * usage: sample128 N RULE KIND COUNT SEED
 *   KIND 0: random states, every cell 1 with probability 1/2, 1/4, 1/16 in turn
 *   KIND 1: random states without 111 given by gaps (numbers of zeros between consecutive ones) drawn from
 *           {0,1,2,3}, no two consecutive gaps 0, total length N
 *   KIND 2: gaps alternately from {2,3} and from {0,1}, total length N (the family of the author's sample B)
 * The sampled cycle is the cycle on which the orbit of the state ends (Brent).  A cycle is identified by its
 * least state.  Edge to {0}: some flip y + e_j of one of the first LCAP states y of the cycle has an orbit that
 * reaches the zero state within STEPCAP steps.  Two edges: a flip of one of the first NBSTATES states ends on
 * another cycle (at most NB of them are kept) that has an edge to {0} in this sense.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
#define STEPCAP 200000ull
#define BRENTCAP 50000000ull
#define LCAP 64
#define NBSTATES 4
#define NB 48
#define IDCAP 4000000ull
static int n, rule; static u128 MASK;
static inline u128 rl(u128 x){ return ((x<<1)|(x>>(n-1)))&MASK; }
static inline u128 rr(u128 x){ return ((x>>1)|(x<<(n-1)))&MASK; }
static inline u128 st(u128 x){ u128 l=rl(x), r=rr(x), y=(~x)&(l^r); if(rule==146) y|=x&l&r; return y&MASK; }
static uint64_t sm;
static uint64_t rnd(void){ uint64_t z=(sm+=0x9E3779B97F4A7C15ull); z=(z^(z>>30))*0xBF58476D1CE4E5B9ull; z=(z^(z>>27))*0x94D049BB133111EBull; return z^(z>>31); }
static u128 rnd128(void){ u128 a=rnd(); return ((a<<64)|rnd())&MASK; }
static int kinks(u128 x){ if(!x) return 0; int k=0, first=-1, prev=-1;
  for(int i=0;i<n;i++) if((x>>i)&1){ if(prev<0) first=i; else if(((i-prev-1)%2)==0) k++; prev=i; }
  if(((first+n-prev-1)%2)==0) k++; return k; }
/* 0: the orbit reaches the zero state; 1: it closes a cycle of states other than 0 (*py on it, *pl its length); 2: neither within cap steps */
static int fate(u128 x, uint64_t cap, u128 *py, uint64_t *pl){
  u128 saved=x; uint64_t power=1, lam=0;
  for(uint64_t t=0;t<cap;t++){
    if(x==0) return 0;
    x=st(x); lam++;
    if(x==saved){ if(x==0) return 0; *py=x; *pl=lam; return 1; }
    if(lam==power){ saved=x; power<<=1; lam=0; }
  }
  return x==0?0:2;
}
static u128 cycle_id(u128 y, uint64_t len){ u128 m=y; for(uint64_t k=0;k<len;k++){ if(y<m) m=y; y=st(y); } return m; }
static int edge_to_zero(u128 y, uint64_t len){
  uint64_t lim=len<LCAP?len:LCAP;
  for(uint64_t k=0;k<lim;k++){
    for(int j=0;j<n;j++){ u128 py; uint64_t pl; if(fate(y^((u128)1<<j),STEPCAP,&py,&pl)==0) return 1; }
    y=st(y);
  }
  return 0;
}
static int search(u128 y0, uint64_t len, u128 selfid){
  if(edge_to_zero(y0,len)) return 1;
  u128 ny[NB], nid[NB]; uint64_t nl[NB]; int nnb=0;
  u128 y=y0; uint64_t lim=len<NBSTATES?len:NBSTATES;
  for(uint64_t k=0;k<lim;k++){
    for(int j=0;j<n && nnb<NB;j++){ u128 py; uint64_t pl; if(fate(y^((u128)1<<j),BRENTCAP,&py,&pl)!=1 || pl>IDCAP) continue;
      u128 id=cycle_id(py,pl); if(id==selfid) continue; int dup=0; for(int i=0;i<nnb;i++) if(nid[i]==id) dup=1;
      if(!dup){ ny[nnb]=py; nl[nnb]=pl; nid[nnb]=id; nnb++; } }
    y=st(y);
  }
  for(int i=0;i<nnb;i++) if(edge_to_zero(ny[i],nl[i])) return 2;
  return 0;
}
int main(int argc,char **argv){
  if(argc<6){ fprintf(stderr,"usage: sample128 N RULE KIND COUNT SEED\n"); return 1; }
  n=atoi(argv[1]); rule=atoi(argv[2]); int kind=atoi(argv[3]); long count=atol(argv[4]); sm=strtoull(argv[5],NULL,10);
  if(n<4||n>128||(rule!=18&&rule!=146)){ fprintf(stderr,"bad arguments\n"); return 1; }
  MASK=(n==128)?~(u128)0:((((u128)1)<<n)-1);
  u128 *ids=malloc(sizeof(u128)*(size_t)count); long nids=0;
  long tozero=0, over=0, rep=0, searched=0, d1=0, d2=0, none=0, toolong=0, notperiod2=0; uint64_t maxlen=0; int maxk=0, mink=1000;
  for(long s=0;s<count;s++){
    u128 x=0;
    if(kind==0){ int d=s%3; x=rnd128(); if(d>=1) x&=rnd128(); if(d==2){ x&=rnd128(); x&=rnd128(); } }
    else for(;;){
      int pos=0, ok=0, lastg=-1, firstg=-1, phase=0; x=0;
      while(pos<n){ int g;
        if(kind==1){ g=(int)(rnd()>>40)&3; if(g==0 && lastg==0) g=1+(int)((rnd()>>40)%3); }
        else { g=(phase==0)? 2+(int)((rnd()>>40)&1) : (int)((rnd()>>40)&1); phase^=1; }
        if(firstg<0) firstg=g;
        x|=((u128)1)<<pos; pos+=g+1; lastg=g; }
      if(pos==n){ ok=1; if(kind==1 && lastg==0 && firstg==0) ok=0; if(kind==2 && phase!=0) ok=0; }
      if(ok) break;
    }
    if(kind==2 && st(st(x))!=x) notperiod2++;
    u128 py; uint64_t pl; int f=fate(x,BRENTCAP,&py,&pl);
    if(f==0){ tozero++; continue; }
    if(f==2){ over++; continue; }
    if(pl>IDCAP){ toolong++; continue; }
    u128 id=cycle_id(py,pl); int dup=0; for(long i=0;i<nids;i++) if(ids[i]==id){ dup=1; break; }
    if(dup){ rep++; continue; }
    ids[nids++]=id; searched++; if(pl>maxlen) maxlen=pl; int k=kinks(py); if(k>maxk) maxk=k; if(k<mink) mink=k;
    int r=search(py,pl,id); if(r==1) d1++; else if(r==2) d2++; else none++;
  }
  printf("n=%d rule=%d kind=%d count=%ld seed=%s ending_on_zero=%ld over_the_step_limit=%ld cycle_too_long=%ld cycle_seen_before=%ld cycles_searched=%ld one_edge=%ld two_edges=%ld no_path_found=%ld longest_cycle=%llu least_kinks=%d most_kinks=%d",
    n,rule,kind,count,argv[5],tozero,over,toolong,rep,searched,d1,d2,none,(unsigned long long)maxlen,searched?mink:0,maxk);
  if(kind==2) printf(" not_of_period_2=%ld",notperiod2);
  printf("\n");
  return 0;
}
