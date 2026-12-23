/* own recomputation of the shortest stretches of chain 1: reads "from to startstate endstate" lines on stdin. No code of verify64 or verify64r.
   Rule 45 cell by cell from the number (tab) checks the bit form: new = left ? (right and not centre) : (centre or not right). */
#include <stdio.h>
#include <stdint.h>
#include <inttypes.h>
typedef uint64_t w;
static inline w up(w x){ return (x+x)+(x>>63); }
static inline w dn(w x){ return (x>>1)|((x&1)<<63); }
static inline w step(w x){ w l=up(x),r=dn(x); return (l&r&~x)|(~l&(x|~r)); }
static w tab(w x){ static const int R[8]={1,0,1,1,0,1,0,0}; int c[64]; w y=0; for(int i=0;i<64;i++) c[i]=(x>>i)&1; for(int i=0;i<64;i++) if(R[4*c[(i+63)%64]+2*c[i]+c[(i+1)%64]]) y|=(w)1<<i; return y; }
int main(void){ w z=88172645463325252ull; for(int i=0;i<200000;i++){ z=z*6364136223846793005ull+1442695040888963407ull; w q=z^(z>>29); if(step(q)!=tab(q)){ puts("bit form wrong"); return 1; } }
  uint64_t a,b,s,e,tot=0; long i,n=0,bad=0; while(scanf("%ld %"SCNu64" %"SCNu64" %"SCNx64" %"SCNx64,&i,&a,&b,&s,&e)==5){ w x=s; for(uint64_t t=a;t!=b;t++) x=step(x); n++; tot+=b-a; if(x!=e) bad++; printf("%s %ld %"PRIu64" %"PRIu64" %016"PRIx64"\n",x==e?"same":"DIFFERENT",i,a,b,x); }
  printf("total: %ld stretches, %"PRIu64" steps, %ld different\n",n,tot,bad); return bad!=0; }
