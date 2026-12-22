/* Rule 37: the whole one-flip graph from all 2^n states.  usage: ./graph37 NMIN NMAX [nballs]
   (1) closed classes (iterative Tarjan on the cycles);  codes of the closed class;
   (2) which cycles are quiet; does an edge lead from a quiet cycle to one that is not (Proposition 5 on all quiet cycles, any number of runs);
   (3) has every cycle a path to a quiet cycle (Lemma 4);
   (4) which quiet cycles the closed class contains, by the number of runs of ones (addition: all with floor(n/6) runs);
   (5) with the third argument: N(C) as Section 4 defines it - the least number of balls in a picture of a state whose orbit ends on C, 0 for {0,1} - and the claim of the
       proof of Lemma 4: every cycle that is not quiet has an edge to a cycle C' with N(C') <= N(C) - 2. */
#include "rule37.h"
#define UNS 0xFFFFFFFFu
#define TMP 0xFFFFFFFEu
static u32 *lab,*rep; static u32 m;
/* the least number of Z-intervals in a picture of x (number of balls / 2), by a cyclic parse of the word into
   Z-intervals  0^j (j>=1), 010, 01, 10  and O-intervals 1^j (j>=0) in turn, where a Z-interval "0" of type e has no empty neighbour (condition (2)) */
#define BIG 1000
static int minZ(u64 x){ int best=BIG; if(x==0||x==M) return 0;
  /* start a Z-interval at the cell s; W[i][e] = least number of Z-intervals for the cells s..s+i-1, a Z-interval ends there, e=1 if this last one is a single 0 of type e */
  static int W[70][2][3]; /* third index: 0 the first Z-interval is not a single 0; 1 it is */
  for(int s=0;s<n;s++){ for(int i=0;i<=n;i++) for(int e=0;e<2;e++) W[i][e][0]=W[i][e][1]=BIG;
    #define UPD(cell_,e_,f_,val_) { int*w_=&W[cell_][e_][f_]; if((val_)<*w_) *w_=(val_); }
    #define PUTZ(st,from,fe) { int s_=(st),v_=(from)+1,fe_=(fe); int c1_=cel(x,s+s_); \
        if(!c1_){ for(int z_=1;s_+z_<=n&&!cel(x,s+s_+z_-1);z_++){ int one_=(z_==1); if(one_&&emptyL) continue; UPD(s_+z_,one_,first?one_:fe_,v_) } \
          if(s_+2<=n&&cel(x,s+s_+1)){ UPD(s_+2,0,first?0:fe_,v_) if(s_+3<=n&&!cel(x,s+s_+2)) UPD(s_+3,0,first?0:fe_,v_) } } \
        else if(s_+2<=n&&!cel(x,s+s_+1)) UPD(s_+2,0,first?0:fe_,v_) }
    { int first=1,emptyL=0; PUTZ(0,0,0) }
    for(int i=1;i<=n;i++) for(int e=0;e<2;e++) for(int f=0;f<2;f++) if(W[i][e][f]<BIG){ int v=W[i][e][f];
        /* O-interval of length j >= 0 after it */ for(int j=0;i+j<=n;j++){ if(j&&!cel(x,s+i+j-1)) break; if(j==0&&e) continue; if(i+j==n){ /* closes the ring: the next Z-interval is the first one */ if(j==0&&f) continue; if(v<best) best=v; break; }
            { int first=0,emptyL=(j==0); PUTZ(i+j,v,f) } } } }
  return best; }
static u64 canon(u64 x){ u64 m1=x,y=x; for(int i=1;i<n;i++){ y=lft(y); if(y<m1) m1=y; } return m1; }
typedef struct { u32 c,x; int j; } frame;
int main(int ac,char**av){ selftest(); int balls=ac>3;
  if(ac>3&&!strcmp(av[3],"minballs")){ for(int k=atoi(av[1]);k<=atoi(av[2]);k++){ setn(k); for(u64 x=1;x<M;x++) printf("%d %llu %d\n",k,(unsigned long long)x,2*minZ(x)); } return 0; }
  for(int k=atoi(av[1]);k<=atoi(av[2]);k++){ setn(k); u64 N=1ull<<n; lab=malloc(N*4); memset(lab,0xFF,N*4); size_t cap=1<<16; rep=malloc(cap*4); m=0;
    for(u64 X=0;X<N;X++){ if(lab[X]!=UNS) continue; u32 y=X; while(lab[y]==UNS){ lab[y]=TMP; y=F(y); } u32 id; if(lab[y]==TMP){ if(m==cap){ cap*=2; rep=realloc(rep,cap*4); } id=m; rep[m++]=y; u32 z=y; do{ lab[z]=id; z=F(z); }while(z!=y); } else id=lab[y]; y=X; while(lab[y]==TMP){ lab[y]=id; y=F(y); } }
    int *q=malloc(m*4),*r1=malloc(m*4),*cd=malloc(m*4); u32 nq=0; u32 zc=lab[0];
    for(u32 c=0;c<m;c++){ u64 z=rep[c]; int k2=0,qq=1,rr=-1; do{ k2|=codes(z); if(!quiet(z)) qq=0; int t=runs1(z); if(rr<0) rr=t; else if(qq&&t!=rr){ puts("runs differ on a quiet cycle"); return 1; } z=F(z); }while(z!=rep[c]); q[c]=qq; r1[c]=rr; cd[c]=k2; nq+=qq; if(qq&&F(F(rep[c]))!=rep[c]){ puts("F F x != x"); return 1; } }
    /* Tarjan */
    u32 *idx=calloc(m,4),*low=calloc(m,4),*cls=calloc(m,4),*S=malloc((size_t)m*4); uint8_t *fl=calloc(m,1); frame*Q=malloc((size_t)(m+1)*sizeof(frame)); size_t sp=0,qp=0; u32 cnt=0,ncl=0,scc=0; u64 qn=0,edges=0;
    for(u32 r=0;r<m;r++){ if(idx[r]) continue; idx[r]=low[r]=++cnt; fl[r]=1; S[sp++]=r; Q[qp++]=(frame){r,rep[r],0};
      while(qp){ frame*f=&Q[qp-1]; u32 c=f->c; if(f->j==n){ f->x=F(f->x); f->j=0; if(f->x==rep[c]){ qp--; int own=0; if(low[c]==idx[c]){ own=1; scc++; int leak=0; size_t t=sp; do{ t--; leak|=fl[S[t]]&2; }while(S[t]!=c); if(!leak){ ncl++; for(size_t i=t;i<sp;i++) cls[S[i]]=ncl; } for(size_t i=t;i<sp;i++) fl[S[i]]&=~1; sp=t; } if(qp){ u32 p=Q[qp-1].c; if(own) fl[p]|=2; else if(low[c]<low[p]) low[p]=low[c]; } } continue; }
        u32 w=lab[f->x^(1u<<f->j)]; f->j++; if(w==c) continue; edges++; if(q[c]&&!q[w]) qn++; if(!idx[w]){ idx[w]=low[w]=++cnt; fl[w]=1; S[sp++]=w; Q[qp++]=(frame){w,rep[w],0}; } else if(fl[w]&1){ if(idx[w]<low[c]) low[c]=idx[w]; } else fl[c]|=2; } }
    /* paths to quiet cycles: backwards closure by repeated sweeps */
    uint8_t *ok=calloc(m,1); for(u32 c=0;c<m;c++) ok[c]=q[c]; int ch=1,sweeps=0; while(ch){ ch=0; sweeps++; for(u32 c=0;c<m;c++) if(!ok[c]){ u64 z=rep[c]; do{ for(int j=0;j<n&&!ok[c];j++) if(ok[lab[z^(1ull<<j)]]){ ok[c]=1; ch=1; } z=F(z); }while(z!=rep[c]&&!ok[c]); } }
    u32 nopath=0; for(u32 c=0;c<m;c++) nopath+=!ok[c];
    int cds=0; u64 kq=0,kn=0; u32 have[64]={0},all[64]={0}; for(u32 c=0;c<m;c++){ if(cls[c]){ cds|=cd[c]; if(q[c]) kq++; else kn++; } if(q[c]){ int r=c==zc?0:r1[c]; all[r]++; if(cls[c]) have[r]++; } }
    printf("n=%d (mod 6: %d): cycles %u, quiet %u; closed classes %u; in them quiet %llu, not quiet %llu; codes",n,n%6,m,nq,ncl,(unsigned long long)kq,(unsigned long long)kn); for(int v=0;v<8;v++) if(cds>>v&1) printf(" %d%d%d",v>>2,v>>1&1,v&1);
    printf("; flips from quiet cycles to others that are not quiet: %llu; cycles without a path to a quiet one: %u; quiet cycles by runs of ones (0 = {0,1}), in a closed class / all:",(unsigned long long)qn,nopath); for(int r=0;r<64;r++) if(all[r]) printf(" %d: %u/%u",r,have[r],all[r]);
    if(balls){ int *NC=malloc(m*4); for(u32 c=0;c<m;c++) NC[c]=1<<20; for(u64 X=1;X<N-1;X++) if(canon(X)==X){ int z=2*minZ(X); u64 y=X; for(int i=0;i<n;i++){ u32 l=lab[y]; if(z<NC[l]) NC[l]=z; y=lft(y); } } NC[zc]=0;
      u32 bad=0,nn=0; int mx=0; u32 l3=0; for(u32 c=0;c<m;c++){ if(NC[c]>mx) mx=NC[c]; if(q[c]) continue; nn++; if(3*NC[c]<n) l3++; int found=0; u64 z=rep[c]; do{ for(int j=0;j<n&&!found;j++) if(NC[lab[z^(1ull<<j)]]<=NC[c]-2) found=1; z=F(z); }while(z!=rep[c]&&!found); if(!found) bad++; }
      printf("; N(C) up to %d; cycles that are not quiet: %u, without an edge to N <= N(C)-2: %u, with 3 N(C) < n: %u",mx,nn,bad,l3); free(NC); }
    puts(""); fflush(stdout); free(lab);free(rep);free(q);free(r1);free(cd);free(idx);free(low);free(cls);free(S);free(fl);free(Q);free(ok); } }
