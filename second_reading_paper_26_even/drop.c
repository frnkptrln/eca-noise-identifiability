#include <stdio.h>
#include <stdlib.h>
typedef unsigned u;int n;u M;
u F(u x){u a=((x<<1)|(x>>(n-1)))&M,c=((x>>1)|(x<<(n-1)))&M;return((~a&~x&c)|(~a&x&c)|(a&~x&~c))&M;}
int chi(u x){int p[32],k=0,c=0;for(int i=0;i<n;i++)if(x>>i&1)p[k++]=i;for(int i=0;i<k;i++)c+=(p[i]^p[(i+1)%k])&1;return c;}
int main(int a,char**v){for(n=6;n<=18;n+=2){M=(1u<<n)-1;long h[20]={0};u ex=0,ej=0;for(u x=1;x<=M;x++){u y=x;int per=0;for(int t=0;t<200000;t++){y=F(y);if(y==x){per=1;break;}if(y<x&&0)break;if(t>n&&y==F(y))break;
 }
 if(!per)continue;int c=chi(x);if(!c)continue;for(int j=0;j<n;j++)if(x>>j&1&&chi(x^(1u<<j))==c-2){u z=x^(1u<<j);for(int t=0;t<20000;t++)z=F(z);int d=c-chi(z);h[d]++;if(d>2&&!ex)ex=x,ej=j;}}
 printf("n=%d: end-chi drop 2: %ld, 4: %ld, 6: %ld  example x=%x j=%u\n",n,h[2],h[4],h[6],ex,ej);fflush(stdout);}}
