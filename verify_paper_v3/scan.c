/* scan.c -- one-flip graph G_1 of one elementary rule on a ring of n cells, from all 2^n states.
 * compile: gcc -O3 -march=native -DRULE=94 -o scan94 scan.c      usage: scan94 NMIN NMAX [STEP]
 * Written from Section 2 of the paper only.  No use of the rotation symmetry anywhere.
 *  label[x]  = number of the cycle on which the orbit of x ends (walk with a temporary mark)
 *  closed classes: iterative Tarjan on the cycles, the edges C -> label[x+e_j] (x in C, j a cell) generated on the fly;
 *                  a component is closed iff none of its nodes has an edge to another component ("leak").
 *  k_v for a unique closed class K (Theorem A: Sel = K, gmin = m-1):
 *     0 if a cycle of K contains v;  1 if a state on the orbit of a flip of a state of K contains v, or if a cycle with
 *     gamma = m contains v (these are the cycles reachable in G_1 from a cycle D with V(K,D)=2);  otherwise 2+ .
 */
#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <sys/mman.h>
#include <time.h>
#ifndef RULE
#error RULE
#endif
typedef uint32_t u32; typedef uint64_t u64;
static int n; static u64 N; static u32 M;
#define B(v) ((RULE>>(v))&1)
static inline u32 L_(u32 x){ return ((x<<1)|(x>>(n-1)))&M; }   /* bit i of L_ is x_{i-1} */
static inline u32 R_(u32 x){ return ((x>>1)|(x<<(n-1)))&M; }   /* bit i of R_ is x_{i+1} */
static inline u32 F(u32 x){ u32 a=L_(x),c=R_(x),na=~a,nb=~x,nc=~c,y=0;
  if(B(0)) y|=na&nb&nc; if(B(1)) y|=na&nb&c; if(B(2)) y|=na&x&nc; if(B(3)) y|=na&x&c;
  if(B(4)) y|=a&nb&nc;  if(B(5)) y|=a&nb&c;  if(B(6)) y|=a&x&nc;  if(B(7)) y|=a&x&c;  return y&M; }
static inline int codes(u32 x){ u32 a=L_(x),c=R_(x),na=~a&M,nb=~x&M,nc=~c&M; int m=0;
  if(na&nb&nc) m|=1; if(na&nb&c) m|=2; if(na&x&nc) m|=4; if(na&x&c) m|=8;
  if(a&nb&nc) m|=16; if(a&nb&c) m|=32; if(a&x&nc) m|=64; if(a&x&c) m|=128; return m; }
static void *big(size_t s){ void *p=mmap(0,s,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANONYMOUS|MAP_NORESERVE,-1,0); if(p==MAP_FAILED){perror("mmap");exit(1);} madvise(p,s,MADV_HUGEPAGE); return p; }
#define UNS 0xFFFFFFFFu
#define TMP 0xFFFFFFFEu
static u32 *label,*rep; static u32 m; static uint8_t *cc; static u32 *cls; /* cls: 0 = in no closed class */
static size_t repcap;
typedef struct { u32 c,x; int j; } frame;
static const char *kbits(int mask,char *b){ for(int v=0;v<8;v++) b[v]=(mask>>v)&1?'1':'0'; b[8]=0; return b; }
static int chi(u32 x){ int first=-1,last=-1,k=0; for(int i=0;i<n;i++) if((x>>i)&1){ if(first<0) first=i; else if((i-last)&1) k++; last=i; } if(first>=0&&last!=first&&((n+first-last)&1)) k++; return k; }
int main(int argc,char**argv){
  int a=atoi(argv[1]),b=atoi(argv[2]),st=argc>3?atoi(argv[3]):1;
  for(n=a;n<=b;n+=st){ clock_t t0=clock(); N=1ull<<n; M=(u32)(N-1);
    size_t LS=((N*4+(1<<21)-1)>>21)<<21; label=big(LS); memset(label,0xFF,N*4);
    repcap=1<<20; rep=malloc(repcap*4); m=0; u64 P=0;
    for(u64 X=0;X<N;X++){ if(label[X]!=UNS) continue; u32 y=(u32)X; while(label[y]==UNS){ label[y]=TMP; y=F(y); } u32 id;
      if(label[y]==TMP){ if(m==repcap){ repcap*=2; rep=realloc(rep,repcap*4);} id=m; rep[m++]=y; u32 z=y; do{ label[z]=id; z=F(z); P++; }while(z!=y); } else id=label[y];
      y=(u32)X; while(label[y]==TMP){ label[y]=id; y=F(y); } }
    cc=malloc(m); cls=calloc(m,4); u64 maxlen=0;
    for(u32 c=0;c<m;c++){ u32 z=rep[c]; int k=0; u64 l=0; do{ k|=codes(z); z=F(z); l++; }while(z!=rep[c]); cc[c]=k; if(l>maxlen) maxlen=l; }
    /* Tarjan */
    u32 *idx=calloc(m,4),*low=calloc(m,4); uint8_t *fl=calloc(m,1); /* 1 onstack, 2 leak */
    u32 *S=malloc((size_t)m*4); size_t sp=0; frame *Q=malloc((size_t)(m+1)*sizeof(frame)); size_t qp=0; u32 cnt=0,ncls=0;
    u64 edgesToZero=0; u32 zc=label[0]; int zeroPer=(F(0)==0);
    typedef struct { u64 size; int codes; int zero; int cb; u32 minrep; } CL; CL *cl=calloc(64,sizeof(CL)); 
    u32 alt=0; for(int i=0;i<n;i+=2) alt|=1u<<i; int even=!(n&1);
    for(u32 r=0;r<m;r++){ if(idx[r]) continue; idx[r]=low[r]=++cnt; fl[r]|=1; S[sp++]=r; Q[qp++]=(frame){r,rep[r],0};
      while(qp){ frame *f=&Q[qp-1]; u32 c=f->c;
        if(f->j==n){ f->x=F(f->x); f->j=0; if(f->x==rep[c]){ /* node done */ qp--; int own=0;
            if(low[c]==idx[c]){ own=1; int leak=0; size_t q=sp; do{ q--; leak|=fl[S[q]]&2; }while(S[q]!=c);
              if(!leak){ ncls++; if(ncls<64){ CL *k=&cl[ncls]; k->minrep=UNS; for(size_t i=q;i<sp;i++){ u32 w=S[i]; k->size++; k->codes|=cc[w]; if(w==zc) k->zero=1; if(even&&w==label[alt]&&F(F(alt))==alt) k->cb=1; if(rep[w]<k->minrep) k->minrep=rep[w]; } } for(size_t i=q;i<sp;i++) cls[S[i]]=ncls; }
              for(size_t i=q;i<sp;i++) fl[S[i]]&=~1; sp=q; }
            if(qp){ u32 p=Q[qp-1].c; if(own) fl[p]|=2; else if(low[c]<low[p]) low[p]=low[c]; } }
          continue; }
        u32 w=label[f->x^(1u<<f->j)]; f->j++; if(w==c) continue; if(w==zc) edgesToZero++;
        if(!idx[w]){ idx[w]=low[w]=++cnt; fl[w]|=1; S[sp++]=w; Q[qp++]=(frame){w,rep[w],0}; }
        else if(fl[w]&1){ if(idx[w]<low[c]) low[c]=idx[w]; } else fl[c]|=2; } }
    char bb[9]; printf("{\"rule\":%d,\"n\":%d,\"m\":%u,\"periodic_states\":%llu,\"max_period\":%llu,\"closed_classes\":%u",RULE,n,m,(unsigned long long)P,(unsigned long long)maxlen,ncls);
    printf(",\"classes\":["); for(u32 k=1;k<=ncls&&k<=6;k++) printf("%s{\"cycles\":%llu,\"codes000_111\":\"%s\",\"zero\":%d,\"CB\":%d}",k>1?",":"",(unsigned long long)cl[k].size,kbits(cl[k].codes,bb),cl[k].zero,cl[k].cb); printf("]");
    if(ncls==1){ int have=cl[1].codes; int kv[8]; for(int v=0;v<8;v++) kv[v]=(have>>v)&1?0:9; int need=(~have)&255;
      if(need){ int one=0; for(u32 c=0;c<m&&(need&~one);c++) if(cls[c]==1){ u32 z=rep[c]; do{ for(int j=0;j<n;j++){ u32 y=z^(1u<<j); while(1){ one|=codes(y); u32 l=label[y]; u32 g=F(y); /* stop on the cycle */ if(y==rep[l]) break; y=g; } } z=F(z); }while(z!=rep[c]&&(need&~one)); }
        for(int v=0;v<8;v++) if(kv[v]==9&&((one>>v)&1)) kv[v]=1; need&=~one;
        if(need){ /* cycles with gamma = m */ uint8_t *g=calloc(m,1); u32 *q=malloc((size_t)m*4); size_t h=0,t=0; int two=0;
          for(u32 c=0;c<m;c++) if(cls[c]==1){ u32 z=rep[c]; do{ for(int j=0;j<n;j++){ u32 y=z^(1u<<j); u32 l=label[y]; int seen=0; while(1){ for(int i=0;i<n;i++){ u32 w=label[y^(1u<<i)]; if(cls[w]!=1&&!g[w]){ g[w]=1; q[t++]=w; } two|=0; } if(y==rep[l]){ if(seen) break; seen=1; } y=F(y); } } z=F(z); }while(z!=rep[c]); }
          while(h<t){ u32 c=q[h++]; u32 z=rep[c]; two|=cc[c]; do{ for(int j=0;j<n;j++){ u32 w=label[z^(1u<<j)]; if(cls[w]!=1&&!g[w]){ g[w]=1; q[t++]=w; } } z=F(z); }while(z!=rep[c]); }
          for(int v=0;v<8;v++) if(kv[v]==9&&((two>>v)&1)) kv[v]=1;
          printf(",\"cycles_gamma_eq_m\":%zu",t);
          u32 w1=0,w2=0; for(u32 c=0;c<m;c++) if(cc[c]&128){ w1++; if(g[c]) w2++; } printf(",\"with111\":%u,\"with111_gamma_eq_m\":%u",w1,w2);
          free(g);free(q); } }
      int ks=0; printf(",\"k_v\":\""); for(int v=0;v<8;v++){ if(kv[v]>ks) ks=kv[v]; if(kv[v]==9) printf(">"); else printf("%d",kv[v]); } printf("\",\"kstar\":\"%s\"",ks==9?">=2":ks?"1":"0"); }
    printf(",\"edges_into_zero\":%llu,\"zero_is_periodic\":%d",(unsigned long long)edgesToZero,zeroPer);
    /* orbit of a single one */
    { u32 y=1; u64 t=0; while(t<=N && y!=0){ y=F(y); t++; if(t>200000000ull) break; if(y==rep[label[1]]&&y!=0){ break; } } printf(",\"seed_returns\":%d",label[1]==zc&&zeroPer); if(label[1]==zc&&zeroPer){ y=1; t=0; while(y){ y=F(y); t++; } printf(",\"seed_time\":%llu",(unsigned long long)t); } }
#if RULE==94
    { u64 e=0,eK=0,dbl=0,dblK=0; for(u32 c=0;c<m;c++) if(!(cc[c]&32)){ e++; if(cls[c]==1&&ncls==1) eK++; if(rep[c]!=0){ dbl++; if(cls[c]==1&&ncls==1) dblK++; } }
      printf(",\"cycles_without_101\":%llu,\"in_K\":%llu,\"nonzero_without_101\":%llu,\"nonzero_in_K\":%llu",(unsigned long long)e,(unsigned long long)eK,(unsigned long long)dbl,(unsigned long long)dblK);
      if(n%6==2&&n>=8){ /* Z = 111111 00 (111100)^((n-8)/6) from the cell 0 */ u32 Z=0x3F; for(int s=8;s+6<=n;s+=6) Z|=0xFu<<s; u32 cz=label[Z]; u32 rr=Z; int dist=0; u32 *seen=malloc(n*4); int per=0;
        for(int i=0;i<n;i++){ u32 l=label[rr]; int nw=1; for(int k=0;k<dist;k++) if(seen[k]==l) nw=0; if(nw) seen[dist++]=l; if(i&&!per&&l==cz) per=i; rr=L_(rr); }
        int allin=1; for(int k=0;k<dist;k++) if(ncls!=1||cls[seen[k]]!=1||(cc[seen[k]]&32)) allin=0;
        printf(",\"CZ_is_zero\":%d,\"distinct_rotations_CZ\":%d,\"least_i_with_same_cycle\":%d,\"all_rotations_in_K_without_101\":%d,\"set_equal\":%d",cz==zc,dist,per,allin,allin&&(u64)dist==eK); free(seen); } }
#endif
#if RULE==26
    if(!(n&1)){ u64 w=0,wK=0; int cmin=99,cmax=-1,dommax=0; for(u32 c=0;c<m;c++){ int x=chi(rep[c]); u32 z=rep[c]; do{ if(chi(z)!=x){ printf(",\"CHI_NOT_CONSTANT\":1"); break; } z=F(z); }while(z!=rep[c]); if(cc[c]&128){ w++; if(ncls==1&&cls[c]==1) wK++; if(x<cmin) cmin=x; if(x>cmax) cmax=x; } else if(x>dommax) dommax=x; }
      printf(",\"with_111\":%llu,\"with_111_in_K\":%llu,\"chi_111_min\":%d,\"chi_111_max\":%d,\"chi_no111_max\":%d",(unsigned long long)w,(unsigned long long)wK,w?cmin:-1,cmax,dommax);
      /* values of chi on the cycles with 111 */ int hh[64]={0}; for(u32 c=0;c<m;c++) if(cc[c]&128) hh[chi(rep[c])]++; printf(",\"chi_values_111\":["); int fi=1; for(int i=0;i<64;i++) if(hh[i]){ printf("%s%d",fi?"":",",i); fi=0; } printf("]");
      if(n%3==2&&n>=8){ /* carrier word 11100 (100)^((n-5)/3) */ u32 y=7; for(int s=5;s<n;s+=3) y|=1u<<s; u32 l=label[y]; u32 z=y; int per=0; do{ z=F(z); per++; if(z==y) break; }while(per<1000000); printf(",\"carrier_periodic\":%d,\"carrier_in_K\":%d",z==y,ncls==1&&cls[l]==1); }
      /* cycles with 111 that pass through a cyclic word over 11100 and 100 (at least one 11100) */
      u64 cw=0; for(u32 c=0;c<m;c++) if(cc[c]&128){ u32 z=rep[c]; int ok=0; do{ /* parse from every start */ for(int s=0;s<n&&!ok;s++){ int p=0,blk=0,big=0; while(p<n){ int q0=(z>>((s+p)%n))&1,q1=(z>>((s+p+1)%n))&1,q2=(z>>((s+p+2)%n))&1,q3=(z>>((s+p+3)%n))&1,q4=(z>>((s+p+4)%n))&1; if(q0&&q1&&q2&&!q3&&!q4&&p+5<=n){ p+=5; big++; } else if(q0&&!q1&&!q2&&p+3<=n){ p+=3; } else { p=-1; break; } blk++; } if(p==n&&big) ok=1; } z=F(z); }while(z!=rep[c]&&!ok); if(ok) cw++; }
      printf(",\"with_111_through_carrier_word\":%llu",(unsigned long long)cw); }
#endif
#if RULE==122
    { /* periodic states with 010 are checkerboards; cycles without a state that has both 011 and 100 */ u64 bad=0,exc=0; int excok=1; for(u32 c=0;c<m;c++){ u32 z=rep[c]; int both=0; do{ int k=codes(z); if((k&4)&&!(even&&(z==alt||z==(M^alt)))) bad++; if((k&8)&&(k&16)) both=1; z=F(z); }while(z!=rep[c]); if(!both){ exc++; int iszero=rep[c]==0, iscb=even&&(rep[c]==alt||rep[c]==(M^alt)); int is1110=0; if(n%4==0){ u32 w=0; for(int i=0;i<n;i++) if(i%4!=3) w|=1u<<i; for(int s=0;s<4;s++){ if(rep[c]==w) is1110=1; w=L_(w); } } if(!iszero&&!iscb&&!is1110) excok=0; } }
      printf(",\"periodic_with_010_not_CB\":%llu,\"cycles_without_state_with_011_and_100\":%llu,\"these_are_as_stated\":%d",(unsigned long long)bad,(unsigned long long)exc,excok); if(even) printf(",\"seed_ends_on_CB\":%d",label[1]==label[alt]); }
#endif
#if RULE==35
    { /* K = { kappa <= ceil(n/3) } */ int q=(n+2)/3,ok=1; u64 in=0; for(u32 c=0;c<m;c++){ u32 z=rep[c]; int kp=__builtin_popcount(z&~L_(z)); int inn=kp<=q; if((cls[c]==1)!=inn) ok=0; in+=inn; } printf(",\"K_is_kappa_le_ceil\":%d,\"count\":%llu",ok&&ncls==1,(unsigned long long)in); }
#endif
    printf(",\"sec\":%.1f}\n",(double)(clock()-t0)/CLOCKS_PER_SEC); fflush(stdout);
    munmap(label,LS); free(rep);free(cc);free(cls);free(idx);free(low);free(fl);free(S);free(Q);free(cl); }
}
