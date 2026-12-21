/* r26edges.c -- rule 26, even n: Proposition 6.12(a), (b), (c) on the whole one-flip graph (own code, all 2^n states).
 * gcc -O3 -march=native -o r26edges r26edges.c ; r26edges NMAX */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t u32; static int n; static u32 M;
static u32 L(u32 x){return((x<<1)|(x>>(n-1)))&M;} static u32 Ri(u32 x){return((x>>1)|(x<<(n-1)))&M;}
static u32 F(u32 x){u32 a=L(x),c=Ri(x);return((~a&c)|(a&~x&~c))&M;}
static int chi(u32 x){int f=-1,l=-1,k=0;for(int i=0;i<n;i++)if((x>>i)&1){if(f<0)f=i;else if((i-l)&1)k++;l=i;}if(f>=0&&l!=f&&((n+f-l)&1))k++;return k;}
static int dom(u32 x){ /* consecutive sources at distance >=3, at least two sources */ int p[32],m=0;for(int i=0;i<n;i++)if((x>>i)&1)p[m++]=i;int s[32],t=0;for(int i=0;i<m;i++){int q=p[(i+m-1)%m];if((p[i]-q)&1)s[t++]=p[i];}if(t<2)return 0;for(int i=0;i<t;i++){int d=(s[(i+1)%t]-s[i]+n)%n;if(d<3)return 0;}return 1;}
int main(int c,char**v){int N=atoi(v[1]);for(n=6;n<=N;n+=2){u32 S=1u<<n;M=S-1;u32*lab=malloc(4u*S);memset(lab,255,4u*S);u32*rep=malloc(4u*S);u32 m=0;
 for(u32 x=0;x<S;x++){if(lab[x]!=~0u)continue;u32 y=x;while(lab[y]==~0u){lab[y]=~1u;y=F(y);}u32 id;if(lab[y]==~1u){id=m;rep[m++]=y;u32 z=y;do{lab[z]=id;z=F(z);}while(z!=y);}else id=lab[y];y=x;while(lab[y]==~1u){lab[y]=id;y=F(y);}}
 uint8_t*w=calloc(m,1),*d=calloc(m,1);int mn=99;for(u32 k=0;k<m;k++){u32 z=rep[k];int all=1;do{if(z&L(z)&Ri(z))w[k]=1;if(!dom(z))all=0;z=F(z);}while(z!=rep[k]);d[k]=all;if(w[k]&&chi(rep[k])<mn)mn=chi(rep[k]);}
 long pairs=0,fromdom=0,rise=0,other=0;for(u32 k=0;k<m;k++){int hk=chi(rep[k]);if(!w[k]&&!d[k]&&hk!=0)other++;u32 z=rep[k];do{for(int j=0;j<n;j++){u32 t=lab[z^(1u<<j)];if(t==k)continue;if(chi(rep[t])>hk+2)rise++;if(!w[k]&&w[t]){pairs++;if(d[k])fromdom++;}}z=F(z);}while(z!=rep[k]);}
 long seed=0;u32 x=1;for(int t=0;t<=n/2;t++){for(int j=0;j<n;j++)if(w[lab[x^(1u<<j)]])seed++;x=F(x);}
 printf("n=%d m=%u flips from a cycle without 111 onto a cycle with 111: %ld (from domain cycles: %ld); states F^t(e_0)+e_j ending on 111: %ld; edges with chi rise >2: %ld; min chi with 111: %d, bound 2floor(n/6)+2=%d; cycles without 111 that are neither domain nor chi=0: %ld\n",n,m,pairs,fromdom,seed,rise,mn,2*(n/6)+2,other);fflush(stdout);free(lab);free(rep);free(w);free(d);}}
