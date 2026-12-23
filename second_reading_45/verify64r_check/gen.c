/* synthetic chain for the test: rule 45 on 64 cells, start with spatial period 32 (short cycle). own map: table on cells, bit form checked against it.
   gen seed nseg minlen maxlen chain  -> log on stdout */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t w;
static w L(w x,int k){k&=63;return k?(x<<k)|(x>>(64-k)):x;}
static w F(w x){ w b=L(x,63)&~x; return ~(L(x,1)^b); }          /* new = not( left xor (right and not centre) ) */
static w T(w x){ w y=0; for(int i=0;i<64;i++){ int l=x>>((i+63)%64)&1,c=x>>i&1,r=x>>((i+1)%64)&1; if((45>>(4*l+2*c+r))&1) y|=(w)1<<i; } return y; }
static w s; static w rnd(void){ s^=s<<13;s^=s>>7;s^=s<<17;return s; }
int main(int c,char**v){ (void)c; s=atoll(v[1])*0x9E3779B97F4A7C15ull|1; int n=atoi(v[2]); w lo=atoll(v[3]),hi=atoll(v[4]); int ch=atoi(v[5]);
  for(int i=0;i<100000;i++){ w x=rnd(); if(F(x)!=T(x)) return 1; }
  w x0,p; for(;;){ w h=rnd()>>32; x0=h<<32|h; w t=x0; p=0; w pw=1,l=0; w y=F(x0); t=x0; l=1; while(t!=y&&pw<(1u<<24)){ if(pw==l){t=y;pw*=2;l=0;} y=F(y); l++; } if(t==y&&l>2){p=l;break;} }
  fprintf(stderr,"period %llu\n",(unsigned long long)p);
  printf("s %d %016llx\n",ch,(unsigned long long)x0); w x=x0,st=0,M=0; int mk=n/2;
  for(int i=0;i<n-1;i++){ w d=lo+rnd()%(hi-lo+1); for(w t=0;t<d;t++) x=F(x); st+=d; if(i==mk) M=st; printf("m %d %llu %016llx\n",ch,(unsigned long long)st,(unsigned long long)x); }
  w e=M; while(e<=st+lo) e+=p; for(w t=st;t<e;t++) x=F(x);
  printf("l %d %llu %016llx %d %d\n",ch,(unsigned long long)e,(unsigned long long)x,ch,mk); return 0; }
