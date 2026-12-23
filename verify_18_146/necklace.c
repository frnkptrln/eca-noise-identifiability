/* necklace.c -- verification of proofs_18_146, written by the verifying session.
 * Independent recomputation of the cycles of rule 18 and of the one-flip graphs of rules 18 and 146 up to rotation,
 * for n <= 32, by a method without a bitmap over the 2^n states:
 *   Phase 1: for every state x without 111 that is the least of its rotations (one start per necklace), follow
 *     the orbit under rule 18 with Brent's cycle detection until it meets a periodic state that is already known
 *     or closes a new cycle.  A new cycle is stored with all its rotations.  Every cycle of rule 18 consists of
 *     states without 111 (an image under rule 18 has none), and the set of cycles is invariant under rotation, so
 *     every cycle is found from the least rotation of one of its states or earlier.
 *   Phase 2: for one cycle of every rotation class, every state y of it and every cell j: the class of the cycle on
 *     which the orbit of y + e_j ends, under rule 18 and under rule 146 (node "ones" = {1}).  Reachability to and
 *     from {0} on the classes.
 * usage: necklace N CLASSFILE [EDGEFILE]    stdout: summary;  EDGEFILE: the edges of G1 up to rotation, "rule key_from key_to";
 *   CLASSFILE: one line per rotation class, sorted by key:
 *   key length cycles_in_class codes kinks reach0_18 from0_18 reach0_146 from0_146 edge0_18 edge0_146 fewer_18 fewer_146
 *   (key = least state of all cycles of the class; edge0 = an edge of G1 to {0}; fewer = an edge to a class with fewer kinks)
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int n; static uint32_t MASK;
static inline uint32_t rl(uint32_t x){ return ((x<<1)|(x>>(n-1)))&MASK; }
static inline uint32_t rr(uint32_t x){ return ((x>>1)|(x<<(n-1)))&MASK; }
static inline uint32_t s18(uint32_t x){ return (~x)&(rl(x)^rr(x))&MASK; }
static inline uint32_t s146(uint32_t x){ uint32_t l=rl(x), r=rr(x); return (((~x)&(l^r))|(x&l&r))&MASK; }
static inline int has111(uint32_t x){ return (x&rl(x)&rr(x))!=0; }
static int kinks(uint32_t x){ if(!x) return 0; int cnt=0, prev=-1, first=-1;
  for(int i=0;i<n;i++) if((x>>i)&1){ if(prev<0) first=i; else if(((i-prev-1)%2)==0) cnt++; prev=i; }
  if(((first+n-prev-1)%2)==0) cnt++; return cnt; }
static int codes(uint32_t x){ int c=0; for(int i=0;i<n;i++){ int a=(x>>((i+n-1)%n))&1, b=(x>>i)&1, d=(x>>((i+1)%n))&1; c|=1<<(4*a+2*b+d); } return c; }
static uint32_t least_rot(uint32_t x){ uint32_t b=x; for(int i=1;i<n;i++){ x=rl(x); if(x<b) b=x; } return b; }
/* hash of periodic states -> class */
#define HB 23
static uint32_t *hkey, *hval; static uint64_t hcount=0;
static inline uint32_t hslot(uint32_t x){ return (uint32_t)(((uint64_t)x*0xD6E8FEB86659FD93ull)>>(64-HB)); }
static inline int hfind(uint32_t x){ uint32_t h=hslot(x); while(hval[h]){ if(hkey[h]==x) return (int)hval[h]-1; h=(h+1)&((1u<<HB)-1); } return -1; }
static void hins(uint32_t x,int cl){ uint32_t h=hslot(x); while(hval[h]){ if(hkey[h]==x) return; h=(h+1)&((1u<<HB)-1); } hkey[h]=x; hval[h]=cl+1; hcount++; if(hcount>(1u<<(HB-1))){ fprintf(stderr,"hash full\n"); exit(3);} }
typedef struct { uint32_t key, rep; long len; int size, codes, kap; } cls_t;
static cls_t *cl; static int ncl=0, capcl=0; static long ncyc=0;
static int endclass(int rule,uint32_t z){ long steps=0;
  for(;;){ if(rule==146 && z==MASK) return ncl; int c=hfind(z); if(c>=0) return c; z=(rule==18)?s18(z):s146(z); if(++steps>2000000000L){ fprintf(stderr,"step limit\n"); exit(4);} } }
static int cmpkey(const void *a,const void *b){ uint32_t x=((const cls_t*)a)->key, y=((const cls_t*)b)->key; return x<y?-1:(x>y); }
int main(int argc,char **argv){
  n=atoi(argv[1]); MASK=(n==32)?0xFFFFFFFFu:((1u<<n)-1u);
  hkey=calloc(1u<<HB,4); hval=calloc(1u<<HB,4);
  uint64_t NS=1ull<<n, starts=0, steps=0, with111=0, no111=0; long maxtrans=0;
  for(uint64_t x0=0;x0<NS;x0++){
    uint32_t x=(uint32_t)x0;
    if(has111(x)){ with111++; continue; }
    no111++;
    /* least of its rotations? */
    { uint32_t r=x; int least=1; for(int i=1;i<n;i++){ r=rl(r); if(r<x){ least=0; break; } } if(!least) continue; }
    starts++;
    uint32_t y=x, saved=x; long power=1, lam=0, tr=0;
    for(;;){
      if(hfind(y)>=0) break;
      y=s18(y); lam++; tr++; steps++;
      if(y==saved){ /* new cycle of length lam through y */
        uint32_t *st=malloc(4*(size_t)lam); uint32_t z=y, key=0xFFFFFFFFu, rep=0xFFFFFFFFu; int cc=0;
        for(long i=0;i<lam;i++){ st[i]=z; uint32_t q=least_rot(z); if(q<key) key=q; if(z<rep) rep=z; cc|=codes(z); z=s18(z); }
        if(z!=y){ fprintf(stderr,"cycle length error\n"); exit(5); }
        if(ncl==capcl){ capcl=capcl?2*capcl:256; cl=realloc(cl,sizeof(cls_t)*capcl); }
        cl[ncl].key=key; cl[ncl].rep=rep; cl[ncl].len=lam; cl[ncl].size=0; cl[ncl].codes=cc; cl[ncl].kap=kinks(y);
        for(long i=0;i<lam;i++) if(kinks(st[i])!=cl[ncl].kap){ fprintf(stderr,"kinks not constant on a cycle\n"); exit(6); }
        /* all rotations of the cycle */
        for(int r=0;r<n;r++){
          if(hfind(st[0])<0){ cl[ncl].size++; ncyc++; for(long i=0;i<lam;i++) hins(st[i],ncl); }
          for(long i=0;i<lam;i++) st[i]=rl(st[i]);
        }
        free(st); ncl++; break;
      }
      if(lam==power){ saved=y; power*=2; lam=0; }
    }
    if(tr>maxtrans) maxtrans=tr;
  }
  printf("n %d states_with_111 %llu states_without_111 %llu necklace_starts %llu steps %llu longest_walk %ld\n",n,(unsigned long long)with111,(unsigned long long)no111,(unsigned long long)starts,(unsigned long long)steps,maxtrans);
  printf("cycles_rule18 %ld periodic_states_rule18 %llu rotation_classes_rule18 %d\n",ncyc,(unsigned long long)hcount,ncl);
  int zc=hfind(0); if(zc<0){ fprintf(stderr,"zero not found\n"); return 7; }
  int M=ncl+1; char *adj=malloc((size_t)M*M), *adjp=malloc((size_t)M*M); char *res=calloc((size_t)ncl*8,1); int *q=malloc(sizeof(int)*M); char *seen=malloc(M);
  int rules[2]={18,146};
  for(int ri=0;ri<2;ri++){
    int rule=rules[ri], nodes=(rule==146)?M:ncl; memset(adj,0,(size_t)M*M); memset(adjp,0,(size_t)M*M);
    /* adjp: the edges that come from flips without 111 (the only flips that the proof of Theorem 12 uses) */
    for(int a=0;a<ncl;a++){ uint32_t s=cl[a].rep; do{ for(int j=0;j<n;j++){ uint32_t z=s^(1u<<j); int b=endclass(rule,z); adj[(size_t)a*M+b]=1; if(!has111(z)) adjp[(size_t)a*M+b]=1; } s=s18(s); }while(s!=cl[a].rep); }
    /* descent: every class with kappa >= 1 kinks has a path of such edges through classes with kappa kinks whose last edge goes to a class with fewer kinks */
    { char *good=calloc(M,1); int qh2=0, qt2=0, nd=0, ok=1;
      for(int a=0;a<ncl;a++) if(cl[a].kap>=1) for(int b=0;b<ncl;b++) if(adjp[(size_t)a*M+b] && cl[b].kap<cl[a].kap){ good[a]=1; q[qt2++]=a; break; }
      while(qh2<qt2){ int b=q[qh2++]; for(int a=0;a<ncl;a++) if(!good[a] && cl[a].kap==cl[b].kap && adjp[(size_t)a*M+b]){ good[a]=1; q[qt2++]=a; } }
      for(int a=0;a<ncl;a++) if(cl[a].kap>=1){ nd++; if(!good[a]) ok=0; }
      int cor10=1; for(int a=0;a<ncl;a++) if(cl[a].key!=0){ int NN=n+cl[a].kap; if((NN&(NN-1))==0) cor10=0; }
      printf("rule %d classes_with_kinks %d descent_holds %d corollary10_holds %d\n",rule,nd,ok,cor10); free(good); }
    if(rule==146){ int b=endclass(146,MASK^1u); adj[(size_t)ncl*M+b]=1; }
    long ce=0; for(int a=0;a<nodes;a++) for(int b=0;b<nodes;b++) if(a!=b && adj[(size_t)a*M+b]) ce++;
    if(argc>=4){ /* optional EDGEFILE: rule key_from key_to, the node {1} written as "ones" */
      FILE *ef=fopen(argv[3], ri==0?"w":"a");
      for(int a=0;a<nodes;a++) for(int b=0;b<nodes;b++) if(a!=b && adj[(size_t)a*M+b]){
        fprintf(ef,"%d ",rule); if(a==ncl) fprintf(ef,"ones "); else fprintf(ef,"%u ",cl[a].key); if(b==ncl) fprintf(ef,"ones\n"); else fprintf(ef,"%u\n",cl[b].key); }
      fclose(ef); }
    /* to zero */
    memset(seen,0,M); int qh=0,qt=0; seen[zc]=1; q[qt++]=zc;
    while(qh<qt){ int b=q[qh++]; for(int a=0;a<nodes;a++) if(!seen[a] && adj[(size_t)a*M+b]){ seen[a]=1; q[qt++]=a; } }
    long cyreach=0; for(int a=0;a<nodes;a++) if(seen[a]){ cyreach+=(a==ncl)?1:cl[a].size; if(a<ncl) res[a*8+ri]=1; }
    int nreach=qt;
    /* from zero */
    memset(seen,0,M); qh=qt=0; seen[zc]=1; q[qt++]=zc;
    while(qh<qt){ int a=q[qh++]; for(int b=0;b<nodes;b++) if(!seen[b] && adj[(size_t)a*M+b]){ seen[b]=1; q[qt++]=b; } }
    long cyfrom=0; int codesK=0, onesK=0; for(int a=0;a<nodes;a++) if(seen[a]){ if(a==ncl){ onesK=1; cyfrom++; } else { cyfrom+=cl[a].size; codesK|=cl[a].codes; res[a*8+2+ri]=1; } }
    int zout=0; for(int b=0;b<nodes;b++) if(b!=zc && adj[(size_t)zc*M+b]) zout=1;
    for(int a=0;a<ncl;a++){ if(adj[(size_t)a*M+zc]) res[a*8+4+ri]=1; for(int b=0;b<ncl;b++) if(adj[(size_t)a*M+b] && cl[b].kap<cl[a].kap) res[a*8+6+ri]=1; }
    long total=ncyc+(rule==146);
    printf("rule %d cycles %ld classes %d class_edges %ld cycles_with_path_to_zero %ld classes_with_path_to_zero %d every_cycle_has_path_to_zero %d edge_leaves_zero %d cycles_reached_from_zero %ld classes_reached_from_zero %d codes_reached_from_zero_mask %d ones_reached_from_zero %d\n",
      rule,total,nodes,ce,cyreach,nreach,(cyreach==total),zout,cyfrom,qt,codesK,onesK);
  }
  /* class file sorted by key; res must follow the sort: sort an index */
  int *ord=malloc(sizeof(int)*ncl); for(int i=0;i<ncl;i++) ord[i]=i;
  for(int i=1;i<ncl;i++){ int t=ord[i], j=i-1; while(j>=0 && cl[ord[j]].key>cl[t].key){ ord[j+1]=ord[j]; j--; } ord[j+1]=t; }
  (void)cmpkey;
  if(argc>=3){ FILE *f=fopen(argv[2],"w");
    for(int i=0;i<ncl;i++){ int a=ord[i]; fprintf(f,"%u %ld %d %d %d %d %d %d %d %d %d %d %d\n",cl[a].key,cl[a].len,cl[a].size,cl[a].codes,cl[a].kap,
      res[a*8+0],res[a*8+2],res[a*8+1],res[a*8+3],res[a*8+4],res[a*8+5],res[a*8+6],res[a*8+7]); }
    fclose(f); }
  return 0;
}
