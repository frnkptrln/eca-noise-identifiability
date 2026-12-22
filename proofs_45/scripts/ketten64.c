/* Rule 45 on 64 cells: do the orbits of e_0 (chain 0) and 1 + e_0 (chain 1) end on {0,1}?  Many orbits at once (AVX-512VL, 4 per thread: 0.82 ns per step for all four; 8 in one register would be more than twice as slow here).
   Two different states have the same image only if both vanish on all cells of one parity class and differ on all cells of the other (or are alternating).
   Such states are called marked.  So two orbits (or rotations of orbits) can only run into each other at the image z = G(x) of a marked state x.
   Every marked state on a chain is recorded with its step; the node is the least rotation of G(x).  If a chain meets a node of a chain (itself or another
   one), it is linked there: from then on it is a rotation of what follows there.  The question is decided for chain 0 or 1 when its links lead back
   to a chain already passed (then the orbit is periodic up to rotation, and never constant) or to a chain that becomes constant.
   Files: log (append only): "s k x" start of chain k, "m k step x" marked state, "l k step x k2 i2" link to node i2 of chain k2, "c k step x" becomes constant;
   lanes (every minute): "k step x".     Usage: ketten64 log lanes seconds [threads] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
#include <pthread.h>
#include <immintrin.h>
typedef uint64_t u;
#define E 0x5555555555555555ull
#define O 0xaaaaaaaaaaaaaaaaull
static inline u rl(u x){return x<<1|x>>63;} static inline u rr(u x){return x>>1|x<<63;}
static inline u G(u x){return rl(x)^(x|~rr(x));}
static u slow(u x){ u a=rl(x),c=rr(x),y=0; for(int v=0;v<8;v++) if(45>>v&1) y|=((v&4)?a:~a)&((v&2)?x:~x)&((v&1)?c:~c); return y; }
static u canon(u x){ u b=x; for(int j=1;j<64;j++){ x=rl(x); if(x<b) b=x; } return b; }
#define W 4
static inline __m256i Gv(__m256i x){ return _mm256_ternarylogic_epi64(_mm256_rol_epi64(x,1),x,_mm256_ror_epi64(x,1),45); }
#define LD(p) _mm256_loadu_si256((const void*)(p))
#define ST(p,x) _mm256_storeu_si256((void*)(p),x)
typedef struct { u *s,*x; long m,cap; int linked; long k2,i2; int konst; } chain;
static chain *C; static long nc=0,capc=0;
static u *HK; static uint32_t *HC,*HI; static long H=1l<<24, used=0;               /* hash: node -> chain, index */
static FILE *logf_; static pthread_mutex_t mu=PTHREAD_MUTEX_INITIALIZER; static volatile int stop=0; static const char *lanefile; static double t0,limit; static int fertig=0;
typedef struct { long k[W]; u base[W]; u x[W]; u steps; } gang; static gang L[16]; static int nth=2; static u rnd_=0x9E3779B97F4A7C15ull;
static u rnd(void){ rnd_^=rnd_<<13; rnd_^=rnd_>>7; rnd_^=rnd_<<17; return rnd_*0x2545F4914F6CDD1Dull; }
static long find(u c){ u h=(c*0x9E3779B97F4A7C15ull)>>40; while(HK[h]){ if(HK[h]==c) return h; h=(h+1)&(H-1); } return -1; }
static void put(u c,long k,long i){ u h=(c*0x9E3779B97F4A7C15ull)>>40; while(HK[h]) h=(h+1)&(H-1); HK[h]=c; HC[h]=k; HI[h]=i; if(++used>H/2) exit(9); }
static long newchain(void){ if(nc==capc){ capc=capc?2*capc:1024; C=realloc(C,capc*sizeof(chain)); } memset(&C[nc],0,sizeof(chain)); return nc++; }
static void addmark(long k,u s,u x){ chain*c=&C[k]; if(c->m==c->cap){ c->cap=c->cap?2*c->cap:64; c->s=realloc(c->s,8*c->cap); c->x=realloc(c->x,8*c->cap); } c->s[c->m]=s; c->x[c->m]=x; put(canon(G(x)),k,c->m); c->m++; }
/* 0 open, 1 closed (periodic up to rotation), 2 becomes constant */
static int status(long k){ char *seen=calloc(nc,1); int r; for(;;){ if(C[k].konst){r=2;break;} if(!C[k].linked){r=0;break;} if(seen[k]){r=1;break;} seen[k]=1; k=C[k].k2; } free(seen); return r; }
static u start(long *kk){ u x; do{ u r=rnd(); x=(r&1)?_pdep_u64(r>>32,E):_pdep_u64(r>>32,O); } while(x==0||G(x)==~0ull||find(canon(G(x)))>=0); long k=newchain(); fprintf(logf_,"s %ld %016llx\nm %ld 0 %016llx\n",k,(unsigned long long)x,k,(unsigned long long)x); addmark(k,0,x); *kk=k; return x; }
/* chain k is at the marked state x at its step s; returns 1 if the lane needs a new chain */
static int event(long k,u s,u x){ chain*c=&C[k]; if(c->m&&s<=c->s[c->m-1]){ for(long i=c->m-1;i>=0;i--) if(c->s[i]==s){ if(c->x[i]!=x){printf("WRONG: chain %ld step %llu\n",k,(unsigned long long)s); exit(8);} return 0; } if(c->m) { printf("WRONG: unknown mark, chain %ld step %llu\n",k,(unsigned long long)s); exit(8);} }
  u z=G(x); if(z==0||z==~0ull||x==0){ c->konst=1; fprintf(logf_,"c %ld %llu %016llx\n",k,(unsigned long long)s,(unsigned long long)x); fflush(logf_); printf("chain %ld becomes constant at step %llu\n",k,(unsigned long long)s); }
  else { long h=find(canon(z)); if(h<0){ addmark(k,s,x); fprintf(logf_,"m %ld %llu %016llx\n",k,(unsigned long long)s,(unsigned long long)x); return 0; }
    c->linked=1; c->k2=HC[h]; c->i2=HI[h]; fprintf(logf_,"l %ld %llu %016llx %ld %ld\n",k,(unsigned long long)s,(unsigned long long)x,c->k2,c->i2); fflush(logf_);
    printf("link: chain %ld (%ld marks) -> chain %ld at %ld of %ld\n",k,c->m,c->k2,c->i2,C[c->k2].m); }
  for(long q=0;q<2&&q<nc;q++){ int r=status(q); if(r){ printf("DECIDED: chain %ld (%s) %s\n",q,q?"1 + e_0":"e_0",r==1?"is periodic up to rotation and never constant":"ends on {0,1}"); if(r==1) fertig=1; } }
  fflush(stdout); return 1; }
static void save(void){ char tmp[600]; snprintf(tmp,600,"%s.neu",lanefile); FILE*f=fopen(tmp,"w"); for(int g=0;g<nth;g++) for(int i=0;i<W;i++) fprintf(f,"%ld %llu %016llx\n",L[g].k[i],(unsigned long long)(L[g].base[i]+L[g].steps),(unsigned long long)L[g].x[i]); fclose(f); rename(tmp,lanefile); fflush(logf_); }
static void *work(void *a){ gang*g=a; __m256i x=LD(g->x); const __m256i M=_mm256_set1_epi64x(0xaaaaaaaa55555555ull),VE=_mm256_set1_epi64x(E),VO=_mm256_set1_epi64x(O); u st=0; static double last=0;
  while(!stop){
    for(long b=0;b<(1l<<23);b++){                                                   /* blocks of 16 steps */
      __m256i x0=x; __mmask8 k1=0xff,k2=0xff;
#define S1 x=Gv(x); k1=_mm256_mask_test_epi32_mask(k1,x,M);
#define S2 x=Gv(x); k2=_mm256_mask_test_epi32_mask(k2,x,M);
      S1 S2 S1 S2 S1 S2 S1 S2 S1 S2 S1 S2 S1 S2 S1 S2
      if(__builtin_expect((k1&k2)!=0xff,0)){ x=x0; for(int t=1;t<=16;t++){ x=Gv(x); __mmask8 e=_mm256_testn_epi64_mask(x,VE)|_mm256_testn_epi64_mask(x,VO);
          if(e){ u y[W]; ST(y,x); pthread_mutex_lock(&mu); for(int i=0;i<W;i++) if(e>>i&1) if(event(g->k[i],g->base[i]+st+t,y[i])){ y[i]=start(&g->k[i]); g->base[i]=0-(st+t); }
            if(fertig) stop=1; memcpy(g->x,y,8*W); g->steps=st+t; pthread_mutex_unlock(&mu); x=LD(y); } } }
      st+=16; }
    pthread_mutex_lock(&mu); ST(g->x,x); g->steps=st; double t=time(0);
    if(g==&L[0]&&(t-last>=60||t-t0>limit)){ last=t; save(); long T=0,off=0; for(long k=0;k<nc;k++){T+=C[k].m; off+=!C[k].linked&&!C[k].konst;}
      printf("%.0f s: %ld chains, %ld nodes, %ld links, %.3f ns per step\n",t-t0,nc,T,nc-off,(t-t0)*1e9/st); fflush(stdout); if(t-t0>limit) stop=1; } pthread_mutex_unlock(&mu); }
  pthread_mutex_lock(&mu); ST(g->x,x); g->steps=st; pthread_mutex_unlock(&mu); return 0; }
int main(int argc,char**argv){ const char*fn=argv[1]; lanefile=argv[2]; limit=atof(argv[3]); if(argc>4) nth=atoi(argv[4]); HK=calloc(H,8); HC=calloc(H,4); HI=calloc(H,4); t0=time(0); rnd_^=(u)time(0)*0x9E3779B97F4A7C15ull; for(int i=0;i<20;i++) rnd();
  for(int i=0;i<1000000;i++){ u r=rnd(),v[W]; if(G(r)!=slow(r)) return 1; ST(v,Gv(_mm256_set1_epi64x(r))); if(v[3]!=slow(r)) return 1; }
  FILE*f=fopen(fn,"r"); if(f){ char line[200]; while(fgets(line,200,f)){ long k,k2,i2; unsigned long long s,x; if(line[0]=='s'){ if(sscanf(line+1,"%ld %llx",&k,&x)!=2||newchain()!=k) return 2; } else if(line[0]=='m'){ if(sscanf(line+1,"%ld %llu %llx",&k,&s,&x)!=3) return 2; addmark(k,s,x); }
      else if(line[0]=='l'){ if(sscanf(line+1,"%ld %llu %llx %ld %ld",&k,&s,&x,&k2,&i2)!=5) return 2; C[k].linked=1; C[k].k2=k2; C[k].i2=i2; } else if(line[0]=='c'){ if(sscanf(line+1,"%ld %llu %llx",&k,&s,&x)!=3) return 2; C[k].konst=1; } } fclose(f); }
  logf_=fopen(fn,"a"); int n=0; f=fopen(lanefile,"r"); if(f){ long k; unsigned long long s,x; while(n<W*nth&&fscanf(f,"%ld %llu %llx",&k,&s,&x)==3){ if(C[k].linked||C[k].konst) continue; L[n/W].k[n%W]=k; L[n/W].base[n%W]=s; L[n/W].x[n%W]=x; n++; } fclose(f); }
  for(long k=0;k<nc&&n<W*nth;k++) if(!C[k].linked&&!C[k].konst&&C[k].m){ int da=0; for(int i=0;i<n;i++) da|=L[i/W].k[i%W]==k; if(da) continue;      /* open chains without a lane go on from their last mark */
    L[n/W].k[n%W]=k; L[n/W].base[n%W]=C[k].s[C[k].m-1]; L[n/W].x[n%W]=C[k].x[C[k].m-1]; n++; }
  for(;n<W*nth;n++){ L[n/W].x[n%W]=start(&L[n/W].k[n%W]); L[n/W].base[n%W]=0; }
  printf("%ld chains, %ld nodes read\n",nc,used); fflush(stdout); pthread_t th[16]; for(int g=0;g<nth;g++) pthread_create(&th[g],0,work,&L[g]); for(int g=0;g<nth;g++) pthread_join(th[g],0); save(); printf("stopped after %.0f s, %ld chains, %ld nodes\n",time(0)-t0,nc,used); return fertig?0:3; }
