/* sim.c -- simulations on rings of up to 128 cells for statements of Sections 5, 6.2 and 6.3 (own code).
 * gcc -O3 -march=native -o sim sim.c ; sim cz NMAX LIMIT | sim n64seed | sim n64two | sim n64rand SAMPLES SEED | sim seed22 NMAX LIMIT | sim r122 NMAX | sim w122 NMAX | sim carrier NMAX */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 W; typedef uint64_t u64;
static int n; static W M;
static void setn(int k){ n=k; M=(k==128)?~(W)0:(((W)1<<k)-1); }
static inline W Lft(W x){ return ((x<<1)|(x>>(n-1)))&M; }  /* bit i = x_{i-1} */
static inline W Rgt(W x){ return ((x>>1)|(x<<(n-1)))&M; }  /* bit i = x_{i+1} */
static inline W step(int rule,W x){ W a=Lft(x),c=Rgt(x),y=0; for(int v=0;v<8;v++) if((rule>>v)&1){ W t=((v&4)?a:~a)&((v&2)?x:~x)&((v&1)?c:~c); y|=t; } return y&M; }
static inline int codes(W x){ W a=Lft(x),c=Rgt(x); int m=0; for(int v=0;v<8;v++){ W t=((v&4)?a:~a)&((v&2)?x:~x)&((v&1)?c:~c)&M; if(t) m|=1<<v; } return m; }
static int pop(W x){ return __builtin_popcountll((u64)x)+__builtin_popcountll((u64)(x>>64)); }
/* Brent: returns period, *in = a state on the cycle; 0 if above limit */
static u64 cyc(int rule,W x,W *in,u64 limit){ u64 p=1,l=1; W t=x,h=step(rule,x); while(t!=h){ if(p==l){ t=h; p*=2; l=0; if(p>limit) return 0; } h=step(rule,h); l++; } *in=h; return l; }
static inline W s26(W x){ W a=Lft(x),c=Rgt(x); /* 001,011,100 */ return ((~a&c)|(a&~x&~c))&M; }
static u64 cyc26(W x,W *in){ u64 p=1,l=1; W t=x,h=s26(x); while(t!=h){ if(p==l){ t=h; p*=2; l=0; } h=s26(h); l++; } *in=h; return l; }
static inline int has111(W x){ return (x&Lft(x)&Rgt(x))!=0; }
static int cycle111(W x){ W c; cyc26(x,&c); W z=c; do{ if(has111(z)) return 1; z=s26(z); }while(z!=c); return 0; }
static u64 rs; static u64 rnd(void){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs*0x2545F4914F6CDD1Dull; }
int main(int argc,char**argv){ const char*m=argv[1];
  /* tests of the fast step for rule 26 */
  setn(64); rs=88172645463325252ull; for(int i=0;i<100000;i++){ W x=((W)rnd()); if(s26(x)!=step(26,x)){ puts("s26 wrong"); return 1; } }
  if(!strcmp(m,"cz")){ int N=atoi(argv[2]); u64 lim=strtoull(argv[3],0,10);
    for(int k=8;k<=N;k+=6){ setn(k); W Z=0x3F; for(int s=8;s+6<=k;s+=6) Z|=(W)0xF<<s; W c; u64 p=cyc(94,Z,&c,lim); if(!p){ printf("n=%d not followed (period above %llu)\n",k,(unsigned long long)lim); continue; }
      /* which rotations of c are on the cycle */ W r[128]; char hit[128]={0}; r[0]=c; for(int i=1;i<k;i++) r[i]=Lft(r[i-1]); W z=c; int has101=0; do{ if(codes(z)&32) has101=1; for(int i=0;i<k;i++) if(z==r[i]) hit[i]=1; z=step(94,z); }while(z!=c);
      printf("n=%d period %llu C_Z=%s stabiliser {",k,(unsigned long long)p,c==0?"{0}":"nonzero"); int cnt=0; for(int i=0;i<k;i++) if(hit[i]){ cnt++; if(cnt<=6) printf("%d ",i); } printf("} size %d, contains 101: %d, distinct rotations %d%s\n",cnt,has101,k/cnt,(c!=0&&cnt==2&&hit[0]&&hit[k/2]&&!has101)?"  = n/2 OK":(c==0?"  zero":"  ??")); fflush(stdout); } }
  if(!strcmp(m,"n64seed")){ for(int k=8;k<=64;k*=2){ setn(k); long st=0,hit=0; W x=1; for(int t=0;t<=k/2;t++){ for(int j=0;j<k;j++){ st++; hit+=cycle111(x^((W)1<<j)); } x=s26(x); } printf("n=%d states F^t(e_0)+e_j, 0<=t<=n/2: %ld, ending on a cycle with 111: %ld; F^(n/2+1)(e_0)=0: %d\n",k,st,hit,x==0); } }
  if(!strcmp(m,"n64two")){ setn(64); long st=0,fl=0,hit=0,bad=0; for(int d=3;d<=61;d+=2){ int fr[31],f=0; for(int k=2;k<d;k+=2) fr[f++]=k; for(int k=2;k<64-d;k+=2) fr[f++]=d+k; W base=1|((W)1<<d);
      for(int a=-1;a<f;a++) for(int b=(a<0?-1:a+1);b<f||b<0;b++){ if(a>=0&&b<0) continue; for(int c=(b<0?-1:b+1);c<f||c<0;c++){ (void)c; break; } break; }
      /* subsets of size 0..3 */
      for(int a=0;a<=f;a++) for(int b=a;b<=f;b++) for(int c=b;c<=f;c++){ /* f = absent; require strictly increasing among present */ if(a==f){ if(b!=f||c!=f) continue; } else { if(b!=f&&b<=a) continue; if(b==f&&c!=f) continue; if(c!=f&&c<=b) continue; }
        W x=base; if(a<f) x|=(W)1<<fr[a]; if(b<f) x|=(W)1<<fr[b]; if(c<f) x|=(W)1<<fr[c]; st++; if(has111(x)) bad++; for(int j=0;j<64;j++){ fl++; hit+=cycle111(x^((W)1<<j)); } } }
    printf("n=64 two domains, first source at 0, <=3 ones on free cells: states %ld flips %ld hits %ld (states with 111: %ld)\n",st,fl,hit,bad); }
  if(!strcmp(m,"n64rand")){ long S=atol(argv[2]); rs=strtoull(argv[3],0,10); int K=argc>4?atoi(argv[4]):64; setn(K); long fl=0,hit=0; for(long s=0;s<S;s++){ /* random even number of domains, odd lengths>=3 */ int g=2*(1+(int)(rnd()%(K/6))); int len[64]; for(int i=0;i<g;i++) len[i]=3; int rest=(K-3*g)/2; for(int i=0;i<rest;i++) len[rnd()%g]+=2; W x=0; int p=0; u64 dens=rnd()%3; for(int i=0;i<g;i++){ x|=(W)1<<p; for(int k=2;k<len[i];k+=2){ int one= dens==0? (rnd()&1): dens==1? (rnd()%8==0):(rnd()%4==0); if(one) x|=(W)1<<(p+k); } p+=len[i]; } int r=rnd()%K; for(int i=0;i<r;i++) x=Lft(x);
      for(int j=0;j<K;j++){ fl++; hit+=cycle111(x^((W)1<<j)); } } printf("n=%d random domain states %ld flips %ld hits %ld\n",K,S,fl,hit); }
  if(!strcmp(m,"seed22")){ int N=atoi(argv[2]); u64 lim=strtoull(argv[3],0,10); printf("rule 22: seed returns at n ="); int ok=1; char nf[4096]=""; for(int k=3;k<=N;k++){ setn(k); W c; u64 p=cyc(22,1,&c,lim); if(!p){ char b[16]; sprintf(b," %d",k); strcat(nf,b); continue; }
        if(c==0){ W x=1; int t=0; while(x){ x=step(22,x); t++; } printf(" %d(t=%d)",k,t); } 
        if(k%4==0){ int pw=!(k&(k-1)); if((c==0)!=pw) ok=0; if(c!=0){ int cd=0,two=0; int d=k&-k; W z=c; do{ cd|=codes(z); if(pop(z)==2){ int i=0; while(!((z>>i)&1)) i++; int j=i+1; while(!((z>>j)&1)) j++; if(j-i==d||k-(j-i)==d) two=1; } z=step(22,z); }while(z!=c); if(cd!=255||!two) { ok=0; printf(" [n=%d codes %02x two %d]",k,cd,two); } } } fflush(stdout); }
      printf("\n4|n, n<=%d: returns iff power of two, C_seed has all eight codes and a state with exactly two ones at distance = 2-part of n: %s; not followed:%s\n",N,ok?"yes":"NO",nf); }
  if(!strcmp(m,"r122")){ int N=atoi(argv[2]); int ok1=1,ok2=1,ok3=1; for(int k=3;k<=N;k++){ setn(k); W x=1; int cd=codes(x); if(k&1){ for(int t=0;t<k;t++){ x=step(122,x); cd|=codes(x); if(t+1==k-1){ int p2=((k+1)&k)==0; if((x==M)!=p2){ ok3=0; } } if(t+1==k){ int p2=((k+1)&k)==0; if(p2&&x!=0) ok3=0; } } if(cd!=255) ok1=0; } else { W alt=0; for(int i=0;i<k;i+=2) alt|=(W)1<<i; int r=0; for(int t=0;t<=k;t++){ if(x==alt||x==(M^alt)){ r=1; if(t>k/2) ok2=0; break; } x=step(122,x); } if(!r) ok2=0; } }
      printf("rule 122, n<=%d: odd n: all eight codes in the orbit of e_0 up to time n: %d; even n: a checkerboard is reached by time n/2: %d; odd n: F^(n-1)(e_0)=1 iff n=2^k-1, then F^n(e_0)=0: %d\n",N,ok1,ok2,ok3); }
  if(!strcmp(m,"w122")){ int N=atoi(argv[2]); int ok=1; for(int k=4;k<=N;k+=4){ setn(k); W w=0; for(int i=0;i<k;i++) if(i%4!=3) w|=(W)1<<i; W f=step(122,w); if(f!=Lft(Lft(w))||step(122,f)!=w) ok=0; if(codes(w)!=((1<<3)|(1<<7)|(1<<6)|(1<<5))) ok=0; int one=0,orb=0; for(int j=0;j<4;j++){ W y=w^((W)1<<j); one|=codes(y); for(int t=0;t<4*k;t++){ orb|=codes(y); y=step(122,y); } } if((one|codes(w))!=0xFE||orb!=255) ok=0; } printf("rule 122, 4|n<=%d: F W = sigma^2 W, codes of W = 011,101,110,111; single flips add all codes but 000; 000 occurs on the orbit of a flip: %d\n",N,ok); }
  if(!strcmp(m,"carrier")){ int N=atoi(argv[2]); int ok=1,c0=0; for(int k=8;k<=N;k+=6){ setn(k); W y=7; for(int s=5;s<k;s+=3) y|=(W)1<<s; W x=y^2; W cx,cy; cyc26(x,&cx); cyc26(y,&cy); /* periodic: x lies on its cycle */ W z=cx; int px=0,h=0; do{ if(z==x) px=1; if(has111(z)) h=1; z=s26(z); }while(z!=cx); z=cy; int py=0,hy=0; do{ if(z==y) py=1; if(has111(z)) hy=1; z=s26(z); }while(z!=cy); if(!px||!py||h||!hy) ok=0; if(s26(s26(y))!=Lft(y)) ok=0; c0++; } printf("rule 26, n=6s+2<=%d (%d ring sizes): x=10100(100)^r and y=x+e_1 periodic, no 111 on the cycle of x, 111 on the cycle of y, F^2y=sigma y: %d\n",N,c0,ok); }
}
