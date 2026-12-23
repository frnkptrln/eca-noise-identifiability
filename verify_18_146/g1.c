/* g1.c -- verification of proofs_18_146, written by the verifying session.
 * All 2^n states of rule 18 or 146 (bit-parallel step), n <= 26.
 * Finds the cycles, the cycle on which every orbit ends, the one-flip graph G1 by Lemma 2.3 of the paper
 * (edge C -> C' iff the orbit of some flip of some state of C ends on C' != C), and reports:
 *   Z(n): every cycle has a directed path of G1 to {0};
 *   the closed classes of G1; whether {0} has an out-edge;
 *   kinks per cycle (constant on a cycle?), rotation classes by number of kinks, classes with an edge to {0};
 *   n even: the cycles on one parity; whether they form a closed class;
 *   the "descent" that the proof of Theorem 12 implies: G1' = edges that come from flips x + e_j without 111;
 *   every cycle with kappa >= 1 kinks has a path of G1' through cycles with kappa kinks whose last edge goes to
 *   a cycle with fewer kinks;
 *   Corollary 10: n + kappa is not a power of two for every cycle other than {0}, {1}.
 * usage: g1 RULE N
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int n, rule; static uint32_t NS, MASK;
static inline uint32_t step(uint32_t x){
  uint32_t L=((x<<1)|(x>>(n-1)))&MASK;   /* bit i = x_(i-1) */
  uint32_t R=((x>>1)|(x<<(n-1)))&MASK;   /* bit i = x_(i+1) */
  uint32_t y=(~x)&(L^R);
  if(rule==146) y|=x&L&R;
  return y&MASK;
}
static inline int has111(uint32_t x){
  uint32_t L=((x<<1)|(x>>(n-1)))&MASK, R=((x>>1)|(x<<(n-1)))&MASK; return (x&L&R)!=0;
}
static int kinks(uint32_t x){ /* number of gaps of even length; 0 for the zero state */
  if(x==0) return 0; int first=-1,last=-1,k=0;
  for(int i=0;i<n;i++) if((x>>i)&1){ if(first<0) first=i; else if(((i-last-1)&1)==0) k++; last=i; }
  if((((first+n-last-1))&1)==0) k++;
  return k;
}
static uint32_t canon(uint32_t x){ uint32_t b=x; for(int i=1;i<n;i++){ x=((x<<1)|(x>>(n-1)))&MASK; if(x<b) b=x; } return b; }
int main(int argc,char **argv){
  rule=atoi(argv[1]); n=atoi(argv[2]); NS=1u<<n; MASK=NS-1;
  if(rule!=18 && rule!=146){ fprintf(stderr,"rule 18 or 146\n"); return 2; }
  int32_t *ends=malloc(4*(size_t)NS); for(uint32_t x=0;x<NS;x++) ends[x]=-1;
  uint8_t *per=calloc(NS/8+1,1);
  size_t cap=1<<20, sp; uint32_t *stk=malloc(4*cap);
  int m=0, mcap=1024; uint32_t *rep=malloc(4*mcap); long *len=malloc(sizeof(long)*mcap);
  for(uint32_t s=0;s<NS;s++){
    if(ends[s]!=-1) continue;
    sp=0; uint32_t x=s;
    while(ends[x]==-1){ ends[x]=-2; if(sp==cap){ cap*=2; stk=realloc(stk,4*cap);} stk[sp++]=x; x=step(x); }
    int id;
    if(ends[x]>=0) id=ends[x];
    else { /* ends[x]==-2: x lies on the current path, new cycle */
      if(m==mcap){ mcap*=2; rep=realloc(rep,4*mcap); len=realloc(len,sizeof(long)*mcap); }
      id=m++; rep[id]=x; len[id]=0; uint32_t y=x;
      do{ per[y>>3]|=1u<<(y&7); if(y<rep[id]) rep[id]=y; len[id]++; y=step(y); }while(y!=x);
    }
    while(sp) ends[stk[--sp]]=id;
  }
  long nper=0; for(int i=0;i<m;i++) nper+=len[i];
  int zero=ends[0]; int one=(per[MASK>>3]>>(MASK&7))&1 ? ends[MASK] : -1;
  /* per-cycle data */
  int *kap=malloc(sizeof(int)*m); uint32_t *key=malloc(4*m); char *onepar=malloc(m); int kconst=1, has111per=0;
  uint32_t ev=0x55555555u&MASK, od=0xAAAAAAAAu&MASK;
  for(int c=0;c<m;c++){
    kap[c]=kinks(rep[c]); key[c]=canon(rep[c]); onepar[c]=!(n&1);
    uint32_t y=rep[c];
    do{ if(kinks(y)!=kap[c]) kconst=0; uint32_t k2=canon(y); if(k2<key[c]) key[c]=k2;
        if((y&ev)&&(y&od)) onepar[c]=0; if(c!=one && has111(y)) has111per=1; y=step(y); }while(y!=rep[c]);
  }
  /* edges */
  char *adj=calloc((size_t)m*m,1), *adjp=calloc((size_t)m*m,1);
  for(uint32_t x=0;x<NS;x++) if((per[x>>3]>>(x&7))&1){ int a=ends[x];
    for(int j=0;j<n;j++){ uint32_t z=x^(1u<<j); int b=ends[z]; if(b!=a){ adj[(size_t)a*m+b]=1; if(!has111(z)) adjp[(size_t)a*m+b]=1; } } }
  long nedges=0; for(size_t i=0;i<(size_t)m*m;i++) nedges+=adj[i];
  /* backward reachability to zero in G1 */
  char *rz=calloc(m,1); int *q=malloc(sizeof(int)*m); int qh=0,qt=0; rz[zero]=1; q[qt++]=zero;
  while(qh<qt){ int b=q[qh++]; for(int a=0;a<m;a++) if(adj[(size_t)a*m+b] && !rz[a]){ rz[a]=1; q[qt++]=a; } }
  int Z=1; for(int a=0;a<m;a++) if(!rz[a]) Z=0;
  /* forward reachability from zero */
  char *fz=calloc(m,1); qh=qt=0; fz[zero]=1; q[qt++]=zero;
  while(qh<qt){ int a=q[qh++]; for(int b=0;b<m;b++) if(adj[(size_t)a*m+b] && !fz[b]){ fz[b]=1; q[qt++]=b; } }
  int nfz=0, zeroout=0; for(int b=0;b<m;b++){ nfz+=fz[b]; zeroout+=adj[(size_t)zero*m+b]; }
  /* one parity: closed? equal to the set reachable from zero? */
  int nop=0, opclosed=1, opequalsfz=1;
  for(int a=0;a<m;a++){ if(onepar[a]){ nop++; for(int b=0;b<m;b++) if(adj[(size_t)a*m+b] && !onepar[b]) opclosed=0; } if(onepar[a]!=fz[a]) opequalsfz=0; }
  /* descent in G1': good[c] = c has an edge of G1' to a cycle with fewer kinks, or to a good cycle with the same kappa */
  char *good=calloc(m,1); int changed=1;
  for(int a=0;a<m;a++) if(kap[a]>=1) for(int b=0;b<m;b++) if(adjp[(size_t)a*m+b] && kap[b]<kap[a]){ good[a]=1; break; }
  (void)changed; qh=qt=0; for(int a=0;a<m;a++) if(good[a]) q[qt++]=a;
  while(qh<qt){ int b=q[qh++]; for(int a=0;a<m;a++) if(!good[a] && kap[a]==kap[b] && adjp[(size_t)a*m+b]){ good[a]=1; q[qt++]=a; } }
  int descent=1, ndesc=0; for(int a=0;a<m;a++) if(a!=one && kap[a]>=1){ ndesc++; if(!good[a]) descent=0; }
  /* an edge of G1' never raises kappa?  (not claimed by the document; reported for information) */
  int raises=0; for(int a=0;a<m;a++) for(int b=0;b<m;b++) if(adjp[(size_t)a*m+b] && kap[b]>kap[a]) raises++;
  /* Corollary 10 */
  int cor10=1; for(int a=0;a<m;a++) if(a!=zero && a!=one){ int N=n+kap[a]; if((N&(N-1))==0) cor10=0; }
  /* rotation classes by kappa; classes other than {0},{1} with an edge to {0}; classes with no edge to fewer kinks */
  int *cls=malloc(sizeof(int)*m); int ncls=0; uint32_t *ckey=malloc(4*m);
  for(int a=0;a<m;a++){ int f=-1; for(int i=0;i<ncls;i++) if(ckey[i]==key[a]){ f=i; break; } if(f<0){ ckey[ncls]=key[a]; f=ncls++; } cls[a]=f; }
  int *ck=calloc(ncls,sizeof(int)), *ce=calloc(ncls,sizeof(int)), *cd=calloc(ncls,sizeof(int)), *cz=calloc(ncls,sizeof(int)), *cop=calloc(ncls,sizeof(int));
  for(int a=0;a<m;a++){ ck[cls[a]]=kap[a]; if(adj[(size_t)a*m+zero]) ce[cls[a]]=1; if(a==zero||a==one) cz[cls[a]]=1; if(onepar[a]) cop[cls[a]]=1;
    for(int b=0;b<m;b++) if(adj[(size_t)a*m+b] && kap[b]<kap[a]) cd[cls[a]]=1; }
  int hist[64]={0}, nother=0, nedge0=0, nnodown=0, noedge0_k[64]={0}, nopcls=0;
  for(int i=0;i<ncls;i++){ if(cop[i]) nopcls++; if(cz[i]) continue; nother++; hist[ck[i]]++; if(ce[i]) nedge0++; else noedge0_k[ck[i]]++; if(!cd[i]) nnodown++; }
  printf("rule %d n %d cycles %d periodic_states %ld classes %d edges %ld\n",rule,n,m,nper,ncls,nedges);
  printf("Z %d reachable_from_zero %d out_edges_of_zero %d closed_class_is_zero_alone %d\n",Z,nfz,zeroout,(Z&&nfz==1));
  printf("kappa_constant_on_cycles %d periodic_state_with_111_other_than_one %d cor10 %d\n",kconst,has111per,cor10);
  printf("one_parity_cycles %d one_parity_classes %d one_parity_closed %d one_parity_equals_reachable_from_zero %d\n",nop,nopcls,opclosed,opequalsfz);
  printf("descent_cycles %d descent_holds %d edges_without_111_that_raise_kappa %d\n",ndesc,descent,raises);
  printf("classes_other %d with_edge_to_zero %d without_edge_to_fewer_kinks %d kappa_hist",nother,nedge0,nnodown);
  for(int k=0;k<64;k++) if(hist[k]) printf(" %d:%d",k,hist[k]);
  printf(" no_edge_to_zero_by_kappa"); for(int k=0;k<64;k++) if(noedge0_k[k]) printf(" %d:%d",k,noedge0_k[k]);
  printf("\n\n");
  return 0;
}
