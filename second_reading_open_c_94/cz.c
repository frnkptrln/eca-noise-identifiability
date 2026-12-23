// C_Z for n=6k+2 by rule-94 dynamics on the full ring. y0 := F^(2n)Z; follow until F^s y0 = sigma^i y0 (first s>0).
// Then Stab(C_Z) = <i, Stab(y0)>. Own code.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u; int n,W; u top;
typedef struct{u w[4];}S;
static inline S up(S x){S r;u c=(x.w[W-1]>>((n-1)&63))&1;for(int i=0;i<W;i++){u d=x.w[i]>>63;r.w[i]=x.w[i]<<1|c;c=d;}r.w[W-1]&=top;return r;}
static inline S dn(S x){S r;for(int i=0;i<W;i++)r.w[i]=x.w[i]>>1|(i+1<W?x.w[i+1]<<63:0);r.w[(n-1)>>6]|=(x.w[0]&1)<<((n-1)&63);return r;}
static inline S F(S x){S l=up(x),r=dn(x),o;/* cell 1 -> 0 iff both nbrs 1; cell 0 -> 1 iff nbrs differ */
 for(int i=0;i<W;i++)o.w[i]=(x.w[i]&~(l.w[i]&r.w[i]))|(~x.w[i]&(l.w[i]^r.w[i]));o.w[W-1]&=top;return o;}
static int eq(S a,S b){for(int i=0;i<W;i++)if(a.w[i]!=b.w[i])return 0;return 1;}
int gcd(int a,int b){return b?gcd(b,a%b):a;}
int main(int c,char**v){int lo=atoi(v[1]),hi=atoi(v[2]);u cap=strtoull(v[3],0,10);
 for(n=lo;n<=hi;n+=6){W=(n+63)/64;top=(n&63)?((u)1<<(n&63))-1:~(u)0;S z;memset(&z,0,sizeof z);
  for(int i=0;i<n;i++){int b=i<6?1:i<8?0:((i-8)%6<4);if(b)z.w[i>>6]|=(u)1<<(i&63);}
  for(int t=0;t<2*n;t++)z=F(z);
  int nz=0;for(int i=0;i<W;i++)nz|=z.w[i]!=0;
  if(!nz){printf("n=%d C_Z={0}\n",n);fflush(stdout);continue;}
  S R[256];static uint8_t f[65536];memset(f,0,sizeof f);R[0]=z;for(int i=1;i<n;i++)R[i]=up(R[i-1]);
  int g=n;for(int i=1;i<n;i++)if(eq(R[i],z))g=gcd(g,i);
  int sy=g;for(int i=0;i<n;i++)f[R[i].w[0]&65535]=1;
  S y=z;u s;int hit=-1;for(s=1;s<=cap;s++){y=F(y);if(f[y.w[0]&65535]){for(int i=0;i<n;i++)if(eq(y,R[i])){hit=i;break;}if(hit>=0)break;}}
  if(hit<0)printf("n=%d no return in %llu steps\n",n,(unsigned long long)cap);
  else{g=gcd(g,hit);printf("n=%d s=%llu i=%d stab(y0)=<%d> Stab=<%d> n/2=%d %s\n",n,(unsigned long long)s,hit,sy,g,n/2,g==n/2?"OK":"FAIL");}
  fflush(stdout);}
}
