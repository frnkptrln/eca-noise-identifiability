/* chkclasses.c -- verifying session.  Own code.  A check of the author's stored list of cycles
 * (proofs_122_even/out/q122_N.classes.txt: class, a state of the cycle in hex, period, number of rotated cycles,
 * codes, ...) that does not use the author's program and not Theorem 122:thm:checker:
 *  (1) every listed state is periodic with exactly the listed period; the listed number of rotated cycles and the
 *      listed codes are right; the classes are different from each other; the sums give the numbers of cycles and of
 *      periodic states of q122_N.txt (passed as arguments);
 *      and the two columns of the table "cycles by kappa" of Section 9 are printed from the list (kappa = number of
 *      runs of odd length, which must be the same for all states of a cycle; second column: classes marked closed);
 *  (2) S pseudo-random states of the 2^n: the orbit of each is followed to its cycle (Brent), and the rotation class
 *      of that cycle must be in the list.  This is a sample: a cycle with a small basin is unlikely to be met.
 * A rotation class of cycles is named by the least number among all rotations of all its states.
 * Usage: chkclasses n classfile cycles periodic_states S
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t W;
static int n; static W mask;
static inline W rl(W x){ return ((x<<1)|(x>>(n-1)))&mask; }
static inline W rr(W x){ return ((x>>1)|(x<<(n-1)))&mask; }
static inline W rotk(W x,int k){ return k?(((x<<k)|(x>>(n-k)))&mask):x; }
static inline W F(W x){ W A=rl(x),C=rr(x); return ((~x&(A|C))|(x&(A^C)))&mask; }
static W Fslow(W x){ W y=0; for(int i=0;i<n;i++){ int a=(int)((x>>((i+n-1)%n))&1), b=(int)((x>>i)&1), c=(int)((x>>((i+1)%n))&1); if((122>>(4*a+2*b+c))&1) y|=((W)1)<<i; } return y; }
static int codes(W x){ W A=rl(x),C=rr(x); int r=0; for(int v=0;v<8;v++){ W t=((v&4)?A:~A)&((v&2)?x:~x)&((v&1)?C:~C)&mask; if(t) r|=1<<v; } return r; }
static int kappa(W x){ W w=(x^rr(x))&mask; if(!w) return 0; int first=__builtin_ctzll(w), prev=first, k=0; w&=w-1;
  while(w){ int i=__builtin_ctzll(w); w&=w-1; if((i-prev)&1) k++; prev=i; } if((first+n-prev)&1) k++; return k; }
static int cmpw(const void*a,const void*b){ W x=*(const W*)a,y=*(const W*)b; return x<y?-1:x>y; }
static W canon_cycle(W z,uint64_t *len){ W m=~(W)0, y=z; uint64_t L=0; do{ W t=y; for(int r=0;r<n;r++){ if(t<m) m=t; t=rl(t); } y=F(y); L++; }while(y!=z); if(len) *len=L; return m; }
int main(int argc,char**argv){
  if(argc<6) return 1; n=atoi(argv[1]); mask=(((W)1)<<n)-1; uint64_t wantc=strtoull(argv[3],0,10), wantp=strtoull(argv[4],0,10), S=strtoull(argv[5],0,10);
  { W x=88172645463325252ull; for(int k=0;k<1000;k++){ x^=x<<13; x^=x>>7; x^=x<<17; if(F(x&mask)!=Fslow(x&mask)){ printf("rule formula wrong\n"); return 1; } } }
  FILE *f=fopen(argv[2],"r"); if(!f){ printf("no class file\n"); return 1; }
  size_t cap=1024, nc=0; W *ids=malloc(cap*sizeof(W)); uint64_t sumc=0,sump=0,bad=0; W *cyc=NULL; size_t ccap=0;
  unsigned long long cl,rep,per,orb,cd,scc,closed,outd; W idzero=~(W)0, idcb=~(W)0; static unsigned long long h1[130], h2[130]; uint64_t badk=0;
  while(fscanf(f,"%llu %llx %llu %llu %llu %llu %llu %llu",&cl,&rep,&per,&orb,&cd,&scc,&closed,&outd)==8){
    W z=rep; if(per>ccap){ ccap=2*per; cyc=realloc(cyc,ccap*sizeof(W)); }
    W y=z; int cm=0; uint64_t L=0; int okp=1; int kp=kappa(z); for(uint64_t i=0;i<per;i++){ if(i>0 && y==z) okp=0; if(kappa(y)!=kp) badk++; cyc[i]=y; cm|=codes(y); y=F(y); L++; } if(y!=z) okp=0;
    h1[kp]+=orb; if(closed) h2[kp]+=orb;
    qsort(cyc,per,sizeof(W),cmpw); int o=n; for(int a=1;a<n;a++){ W t=rotk(z,a); if(bsearch(&t,cyc,per,sizeof(W),cmpw)){ o=a; break; } }
    if(!okp || (unsigned long long)cm!=cd || (unsigned long long)o!=orb) bad++;
    if(nc==cap){ cap*=2; ids=realloc(ids,cap*sizeof(W)); } ids[nc]=canon_cycle(z,NULL); if(z==0) idzero=ids[nc]; if((z&(z>>1))==0 && (z|(z>>1)|(z<<1))==(mask|(mask<<1)|0) && per==2) idcb=ids[nc]; nc++;
    sumc+=orb; sump+=per*orb; }
  fclose(f);
  qsort(ids,nc,sizeof(W),cmpw); uint64_t dup=0; for(size_t i=1;i<nc;i++) if(ids[i]==ids[i-1]) dup++;
  printf("n=%d\nlisted_classes=%zu\nlines_with_a_wrong_period_orbit_or_codes=%llu\nclasses_listed_twice=%llu\nsum_of_orbits=%llu (cycles of q122_N.txt: %llu)\nsum_of_period_times_orbit=%llu (periodic states of q122_N.txt: %llu)\n",
    n,nc,(unsigned long long)bad,(unsigned long long)dup,(unsigned long long)sumc,(unsigned long long)wantc,(unsigned long long)sump,(unsigned long long)wantp);
  printf("cycles_with_a_number_of_odd_runs_that_is_not_constant=%llu\nkappa_line: %d |",(unsigned long long)badk,n);
  { int first=1; for(int k=0;k<130;k++) if(h1[k]){ printf("%s%d: %llu",first?" ":"  ",k,h1[k]); first=0; } printf(" |"); first=1; for(int k=0;k<130;k++) if(h2[k]){ printf("%s%d: %llu",first?" ":"  ",k,h2[k]); first=0; } printf("\n"); }
  uint64_t in=0,out=0,toz=0,maxper=0; W r=0x243F6A8885A308D3ull; (void)idcb;
  for(uint64_t i=0;i<S;i++){ r+=0x9E3779B97F4A7C15ull; W z=r; z=(z^(z>>30))*0xBF58476D1CE4E5B9ull; z=(z^(z>>27))*0x94D049BB133111EBull; z^=z>>31; W x=z&mask;
    W tort=x,hare=F(x); uint64_t power=1,lam=1; while(tort!=hare){ if(power==lam){ tort=hare; power<<=1; lam=0; } hare=F(hare); lam++; }
    uint64_t L; W id=canon_cycle(hare,&L); if(L>maxper) maxper=L; if(bsearch(&id,ids,nc,sizeof(W),cmpw)) in++; else out++; if(id==idzero) toz++; }
  printf("sampled_states=%llu\nsampled_orbits_ending_on_a_listed_cycle=%llu\nsampled_orbits_ending_on_a_cycle_not_listed=%llu\nsampled_orbits_ending_on_zero=%llu\nlargest_period_met=%llu\n",
    (unsigned long long)S,(unsigned long long)in,(unsigned long long)out,(unsigned long long)toz,(unsigned long long)maxper);
  printf("check=%s\n",(bad==0&&dup==0&&sumc==wantc&&sump==wantp&&out==0)?"ok":"FAILED");
  return 0; }
