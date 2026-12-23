/* basin_nf.c -- verifying session.  basin.c with one change, written at 03:47 after the proofs were read:
 * with the option "allflips" a single flip z that contains 010 is no longer followed until a cycle closes, but only
 * until its orbit enters the set N of the states without 010.  This is exact and does not use Theorem
 * 122:thm:checker: F maps N into N (Lemma 1(b) of the document, three lines, read and tested on all states for
 * n <= 26), so a cycle lies in N or does not meet N; an orbit that starts outside N and enters N does not return to
 * its first state.  An orbit that stays outside N is followed with Brent's search as before.
 * The text below is that of basin.c; the change is in periodic().
 *
 * basin.c -- verifying session, night of 22 to 23 December 2026.  Own code, written before the author's programs were read.
 * Rule 122, even n.  Backward enumeration of the basin of the zero state (all states whose orbit reaches 0), one
 * representative per rotation class, and for every state b of the basin and every cell j the exact question:
 * is b + e_j a periodic state other than 0?  If never, no cycle other than {0} has an edge of G1 into {0}.
 *
 * Preimages: all x with F x = y, by a backward pass over the ring that keeps, for each of the four values of
 * (x_0, x_1), the set of pairs (x_{i-1}, x_i) that can be completed, and a forward pass that follows only such pairs.
 *
 * Rotation classes: 0 and 1 are processed first.  If the representative b has rotation period d < n, only the
 * preimages that are least in their orbit under sigma^d are kept; then every class of the basin is visited once.
 *
 * Periodicity of z = b + e_j (exact, three cases):
 *   z a checkerboard state: periodic.
 *   z contains 010 and is no checkerboard: not periodic (Theorem 122:thm:checker of the paper; with the option
 *     "allflips" this is not used and such z go through the orbit test below).
 *   z without 010, all runs even: z is D(y) or sigma D(y), and F^t D(y) = sigma^t D(Lambda^t y); z is periodic iff
 *     for every residue r modulo 2^(a+1), the exact power of two dividing n, the number of ones of z on the cells
 *     congruent to r is even (own derivation, see the report).
 *   z without 010, some run odd: follow the orbit of z with Brent's cycle search.  z is periodic iff the orbit
 *     returns to z; it is not periodic if a cycle is closed without a return to z, or if the number of odd runs has
 *     dropped (it never increases on states without 010, own derivation), or a constant state is reached.
 *     A step limit gives "undecided", which is counted and must be 0.
 * Usage: basin n [stop_at_first_hit=0] [allflips=0] ; basin -t n  (self test of the periodicity test on all states)
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#ifdef WIDE
typedef unsigned __int128 W;
static inline int pc(W x){ return __builtin_popcountll((uint64_t)x)+__builtin_popcountll((uint64_t)(x>>64)); }
static inline int ctz(W x){ uint64_t lo=(uint64_t)x; return lo?__builtin_ctzll(lo):64+__builtin_ctzll((uint64_t)(x>>64)); }
#else
typedef uint64_t W;
static inline int pc(W x){ return __builtin_popcountll(x); }
static inline int ctz(W x){ return __builtin_ctzll(x); }
#endif
static int n; static W mask, ODD, EVEN;
static inline W bit(int i){ return ((W)1)<<i; }
static inline W rl(W x){ return ((x<<1)|(x>>(n-1)))&mask; }  /* (rl x)_i = x_{i-1} */
static inline W rr(W x){ return ((x>>1)|(x<<(n-1)))&mask; }  /* (rr x)_i = x_{i+1} */
static inline W rotk(W x,int k){ return k?(((x<<k)|(x>>(n-k)))&mask):x; }
static inline W F(W x){ W A=rl(x),C=rr(x); return ((~x&(A|C))|(x&(A^C)))&mask; }
static W Fslow(W x){ W y=0; for(int i=0;i<n;i++){ int a=(int)((x>>((i+n-1)%n))&1), b=(int)((x>>i)&1), c=(int)((x>>((i+1)%n))&1);
    if((122>>(4*a+2*b+c))&1) y|=bit(i); } return y; }
static inline W iso(W x){ return x&~rl(x)&~rr(x)&mask; }
static int kappa(W x){ W w=(x^rr(x))&mask; if(!w) return 0; int first=ctz(w), prev=first, k=0; w&=w-1;
  while(w){ int i=ctz(w); w&=w-1; if((i-prev)&1) k++; prev=i; } if((first+n-prev)&1) k++; return k; }
static void pr(W x){ for(int i=0;i<n;i++) putchar('0'+(int)((x>>i)&1)); }

static int fw;            /* 2^(a+1), the exact power of two dividing n */
static uint64_t CAP=200000000ull, maxsteps=0, nlin=0, nbrent=0, nund=0;
static int allflips=0;
static int periodic(W z){
  if(z==0) return 1; if(z==mask) return 0; if(z==ODD||z==EVEN) return 1;
  int inN=(iso(z)==0);
  if(!inN && !allflips) return 0;
  int k0=-1;
  if(inN){ k0=kappa(z);
    if(k0==0){ nlin++; W f=0, t=z; for(int s=0;s<n;s+=fw){ f^=t; t>>=fw; } f&=(fw>=128)?mask:(bit(fw)-1); if(fw>=n) f=z; return f==0; } }
  nbrent++;
  W tort=z, hare=F(z); uint64_t power=1, lam=1, steps=1; int r=0;
  if(hare==z) return 1;
  if(!inN && iso(hare)==0) return 0;            /* the orbit has entered N */
  while(tort!=hare){
    if(power==lam){ tort=hare; power<<=1; lam=0; if(hare==0||hare==mask){ r=0; goto done; } if(inN && kappa(hare)<k0){ r=0; goto done; } }
    hare=F(hare); lam++; steps++;
    if(hare==z){ r=1; goto done; }
    if(!inN && iso(hare)==0){ r=0; goto done; }   /* the orbit has entered N */
    if(steps>CAP){ r=-1; goto done; }
  }
  r=0;
done: if(steps>maxsteps) maxsteps=steps; return r; }

static uint8_t fT[8]; static uint16_t TB[2][65536], INIT[2][2];
static void mk(void){ for(int v=0;v<8;v++) fT[v]=(122>>v)&1;
  for(int y=0;y<2;y++) for(int M=0;M<65536;M++){ int r=0; for(int st=0;st<4;st++){ int V=(M>>(4*st))&15, nv=0;
      for(int a=0;a<2;a++) for(int b=0;b<2;b++) for(int c=0;c<2;c++) if(fT[4*a+2*b+c]==y && ((V>>(2*b+c))&1)) nv|=1<<(2*a+b);
      r|=nv<<(4*st); } TB[y][M]=(uint16_t)r; }
  for(int y1=0;y1<2;y1++) for(int y0=0;y0<2;y0++){ int r=0; for(int st=0;st<4;st++){ int p=st>>1,q=st&1;
      for(int a=0;a<2;a++) for(int b=0;b<2;b++) if(fT[4*a+2*b+p]==y1 && fT[4*b+2*p+q]==y0) r|=1<<(4*st+2*a+b); } INIT[y1][y0]=(uint16_t)r; } }
static W *pb; static size_t pbn, pbcap;
static void preimages(W y){ /* fills pb[0..pbn-1] */
  static uint16_t Ms[140]; static int si[140]; static W sx[140];
  pbn=0;
  Ms[n-1]=INIT[(int)((y>>(n-1))&1)][(int)(y&1)];
  for(int i=n-2;i>=1;i--){ Ms[i]=TB[(int)((y>>i)&1)][Ms[i+1]]; if(!Ms[i]) return; }
  for(int st=0;st<4;st++){ if(!((Ms[1]>>(4*st+st))&1)) continue;
    int sp=0; si[0]=1; sx[0]=(W)(st>>1)|((W)(st&1)<<1); sp=1;
    while(sp){ sp--; int i=si[sp]; W x=sx[sp];
      for(;;){ if(i==n-1){ if(pbn==pbcap){ pbcap=pbcap?2*pbcap:1024; pb=realloc(pb,pbcap*sizeof(W)); } pb[pbn++]=x; break; }
        int a=(int)((x>>(i-1))&1), b=(int)((x>>i)&1), yi=(int)((y>>i)&1); int V=(Ms[i+1]>>(4*st))&15;
        int ok0=(fT[4*a+2*b]==yi)&&((V>>(2*b))&1), ok1=(fT[4*a+2*b+1]==yi)&&((V>>(2*b+1))&1);
        if(n-1==i+0){ break; }
        if(i+1<=n-1){ if(ok0&&ok1){ si[sp]=i+1; sx[sp]=x|bit(i+1); sp++; i++; } else if(ok1){ x|=bit(i+1); i++; } else if(ok0){ i++; }
          else { fprintf(stderr,"dead end in the forward pass\n"); exit(2); } } } } } }

static int ndiv, divs[64], nmaxd, maxd[8];
static int period(W x){ int sym=0; for(int i=0;i<nmaxd;i++) if(rotk(x,maxd[i])==x){ sym=1; break; } if(!sym) return n;
  for(int i=0;i<ndiv;i++) if(rotk(x,divs[i])==x) return divs[i]; return n; }

static uint64_t classes=0, states=0, cands=0, hits=0; static int stopfirst=0;
static void test_flips(W b){
  W A=rl(b),C=rr(b),A2=rl(A),C2=rr(C), I=b&~A&~C&mask, allowed;
  if(pc(b^ODD)==1||pc(b^EVEN)==1){ hits++; if(hits<=5){ printf("HIT (a checkerboard state next to the basin) b="); pr(b); printf("\n"); } }
  if(allflips) allowed=mask;
  else { W c0=~b&(A|C)&mask, c1=b&~(A&~A2)&~(C&~C2)&mask; int k=pc(I);
    if(k==0) allowed=c0|c1; else if(k==1) allowed=(c0|c1)&(I|rl(I)|rr(I)); else if(k==2) allowed=c0&rl(I)&rr(I); else allowed=0; }
  while(allowed){ int j=ctz(allowed); allowed&=allowed-1; W z=b^bit(j); if(z==0) continue; cands++;
    int r=periodic(z);
    if(r==1){ hits++; if(hits<=5){ printf("HIT b="); pr(b); printf(" j=%d z=",j); pr(z); printf("\n"); } }
    else if(r<0) nund++; } }

int main(int argc,char**argv){
  if(argc>=3 && !strcmp(argv[1],"-t")){ /* self test: periodic() against the truth on all states */
    n=atoi(argv[2]); if(n>22||n<4||(n&1)) return 1; mask=bit(n)-1; ODD=EVEN=0; for(int i=0;i<n;i++){ if(i&1) ODD|=bit(i); else EVEN|=bit(i);} fw=1; while(n%(2*fw)==0) fw*=2;
    uint32_t NS=1u<<n; uint32_t *deg=calloc(NS,4), *q=malloc(NS*4); uint8_t *np=calloc(NS,1); uint32_t qh=0,qt=0;
    for(uint32_t x=0;x<NS;x++){ if(F(x)!=Fslow(x)){ printf("rule formula wrong\n"); return 1; } deg[(uint32_t)F(x)]++; }
    for(uint32_t x=0;x<NS;x++) if(!deg[x]) q[qt++]=x;
    while(qh<qt){ uint32_t x=q[qh++]; np[x]=1; uint32_t y=(uint32_t)F(x); if(--deg[y]==0) q[qt++]=y; }
    uint64_t bad=0, nper=0; for(int af=0;af<2;af++){ allflips=af; for(uint32_t x=1;x<NS;x++){ int r=periodic(x); if(r!=(np[x]?0:1)) bad++; if(af==0 && !np[x]) nper++; } }
    /* preimage enumeration against the truth */
    mk(); uint64_t badp=0; uint32_t *cnt=calloc(NS,4); for(uint32_t x=0;x<NS;x++) cnt[(uint32_t)F(x)]++;
    for(uint32_t y=0;y<NS;y++){ preimages(y); if(pbn!=cnt[y]) badp++; for(size_t i=0;i<pbn;i++) if(F(pb[i])!=y) badp++; for(size_t i=1;i<pbn;i++) for(size_t k=0;k<i;k++) if(pb[i]==pb[k]) badp++; }
    printf("selftest n=%d: periodic states (0 excluded) %llu, disagreements of periodic() %llu, disagreements of preimages() %llu, max orbit steps %llu\n",n,(unsigned long long)nper,(unsigned long long)bad,(unsigned long long)badp,(unsigned long long)maxsteps);
    return bad||badp; }
  n=atoi(argv[1]); if(argc>2) stopfirst=atoi(argv[2]); if(argc>3) allflips=atoi(argv[3]);
  if(n<4||(n&1)||n>(int)(8*sizeof(W))-2){ fprintf(stderr,"even n, 4 <= n <= %d\n",(int)(8*sizeof(W))-2); return 1; }
  mask=bit(n)-1; ODD=EVEN=0; for(int i=0;i<n;i++){ if(i&1) ODD|=bit(i); else EVEN|=bit(i); }
  fw=1; while(n%(2*fw)==0) fw*=2;
  for(int d=1;d<n;d++) if(n%d==0) divs[ndiv++]=d;
  { int t=n; for(int p=2;p<=t;p++) if(t%p==0){ maxd[nmaxd++]=n/p; while(t%p==0) t/=p; } }
  mk();
  { W x=0x123456789ABCDEFull; for(int k=0;k<1000;k++){ x=(x*6364136223846793005ull+1442695040888963407ull); W y=(x^(x<<31))&mask; if(F(y)!=Fslow(y)){ printf("rule formula wrong\n"); return 1; } } }
  if(F(0)!=0||F(mask)!=0){ printf("F(0), F(1) wrong\n"); return 1; }
  size_t cap=1<<16, sp=0; W *stk=malloc(cap*sizeof(W));
  classes=1; states=1; test_flips(0);
  stk[sp++]=mask;
  while(sp && !(stopfirst && hits)){
    W b=stk[--sp]; int d=period(b); classes++; states+=d;
    test_flips(b);
    preimages(b);
    for(size_t i=0;i<pbn;i++){ W x=pb[i]; if(x==b) continue; /* only 0 is its own preimage, and 0 is not on the stack */
      if(d<n){ int keep=1; for(int k=d;k<n;k+=d) if(rotk(x,k)<x){ keep=0; break; } if(!keep) continue; }
      if(sp==cap){ cap*=2; stk=realloc(stk,cap*sizeof(W)); } stk[sp++]=x; }
  }
  printf("n=%d\nrotation_classes_of_basin=%llu\nstates_of_basin=%llu\nflips_tested=%llu (by the even-run criterion %llu, by the orbit %llu)\nundecided=%llu\nmax_orbit_steps=%llu\nhits=%llu\nstopped_at_first_hit=%d\nallflips=%d\n",
    n,(unsigned long long)classes,(unsigned long long)states,(unsigned long long)cands,(unsigned long long)nlin,(unsigned long long)nbrent,(unsigned long long)nund,(unsigned long long)maxsteps,(unsigned long long)hits,stopfirst&&hits,allflips);
  printf("verdict: %s\n", hits?"a periodic state other than 0 has a single flip in the basin of 0: an edge into {0} exists":(nund?"UNDECIDED":"no cycle other than {0} has an edge of G1 into {0}"));
  return 0; }
