/* Own recomputation of a random sample of the stretches of chain 1 (1 + e_0, 64 cells, rule 45), four stretches at a time in one 256-bit register.
   The step enters as the truth table of rule number 45 (ternary logic), checked cell by cell on random states.  Input: lines "steps from to" sorted by steps. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <time.h>
#include <immintrin.h>
typedef uint64_t u;
static u cell(u x){u y=0;for(int i=0;i<64;i++){int a=x>>((i+63)&63)&1,b=x>>i&1,c=x>>((i+1)&63)&1; y|=(u)(45>>(4*a+2*b+c)&1)<<i;}return y;}
static inline __m256i G(__m256i x){return _mm256_ternarylogic_epi64(_mm256_rol_epi64(x,1),x,_mm256_ror_epi64(x,1),45);}
int main(void){ srand48(45); for(int i=0;i<20000;i++){u r=(u)mrand48()<<32^(uint32_t)mrand48(),v[4];_mm256_storeu_si256((void*)v,G(_mm256_set1_epi64x(r)));if(v[2]!=cell(r)){puts("rule wrong");return 1;}}
 static u n[4000],a[4000],b[4000]; int m=0; while(scanf("%lu %lx %lx",&n[m],&a[m],&b[m])==3)m++;
 u tot=0;int bad=0;time_t t=time(0);
 for(int i=0;i<m;i+=4){ u x[4]={0};int w=m-i<4?m-i:4; for(int k=0;k<w;k++)x[k]=a[i+k]; __m256i X=_mm256_loadu_si256((void*)x); u s=0;
   for(int k=0;k<w;k++){ for(;s<n[i+k];s++)X=G(X); _mm256_storeu_si256((void*)x,X); if(x[k]!=b[i+k]){bad++;printf("WRONG stretch of %lu steps from %016lx\n",n[i+k],a[i+k]);} tot+=n[i+k]; } }
 printf("%d stretches, %lu steps, %d wrong, %ld s\n",m,tot,bad,(long)(time(0)-t)); return bad!=0;}
