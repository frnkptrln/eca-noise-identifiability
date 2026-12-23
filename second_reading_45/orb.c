/* own orbits of e_0 and 1+e_0 (rule 45), n = 4,8,16,32: steps before the cycle, cycle length, constant or not; Floyd */
#include <stdio.h>
#include <stdint.h>
typedef uint64_t u; int main(void){ for(int n=4;n<=32;n*=2){ u M=(1ull<<n)-1; 
#define L(x) (((x)<<1|(x)>>(n-1))&M)
#define Rr(x) (((x)>>1|(x)<<(n-1))&M)
#define F(x) ({u _x=(x),_a=L(_x),_c=Rr(_x);((~_a&~_x&~_c)|(~_a&_x&~_c)|(~_a&_x&_c)|(_a&~_x&_c))&M;})
 for(int s=0;s<2;s++){u x0=s?M^1:1,a=F(x0),b=F(a);while(a!=b){a=F(a);b=F(b);b=F(b);} u mu=0,la=1;a=x0;while(a!=b){a=F(a);b=F(b);mu++;} b=F(a);while(a!=b){b=F(b);la++;} printf("n=%d %s: %lu steps, cycle length %lu, %s\n",n,s?"1+e0":"e0",mu,la,(a==0||a==M)?"constant":"not constant");}}}
