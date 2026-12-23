/* own: Brent on a state of n<=320 cells. mode s: seed for a range; mode f: lines "n word j" from stdin: end of one flip, with codes on the final cycle */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u;
static int n,W;static u top;
typedef struct{u w[5];}S;
static inline void F(const S*x,S*y){u hi=x->w[W-1]>>((n-1)&63)&1,lo=x->w[0]&1;for(int k=0;k<W;k++){u c=x->w[k];u l=c<<1|(k?x->w[k-1]>>63:hi);u r=c>>1|(k<W-1?x->w[k+1]<<63:lo<<((n-1)&63));u s=l^c^r,m=(l&c)|(l&r)|(c&r);y->w[k]=s&~m;}y->w[W-1]&=top;}
static inline int eq(const S*a,const S*b){for(int k=0;k<W;k++)if(a->w[k]!=b->w[k])return 0;return 1;}
static int b(const S*x,int i){i=((i%n)+n)%n;return x->w[i>>6]>>(i&63)&1;}
static unsigned codes(const S*x){unsigned m=0;for(int i=0;i<n;i++)m|=1u<<(4*b(x,i-1)+2*b(x,i)+b(x,i+1));return m;}
static int zero(const S*a){for(int k=0;k<W;k++)if(a->w[k])return 0;return 1;}
static void set(int nn){n=nn;W=(n+63)/64;top=(n&63)?((1ull<<(n&63))-1):~0ull;}
/* returns kind: 0 zero,1 rich,2 poor,3 undecided; tz time of first zero */
static int run(S x,u budget,u*steps,unsigned*cd){S t=x,h=x,g;u p=1,l=0,c=0;for(;;){F(&h,&g);h=g;c++;l++;if(zero(&h)){*steps=c;*cd=1;return 0;}if(eq(&t,&h))break;if(l==p){t=h;p*=2;l=0;}if(c>budget){*steps=c;return 3;}}
 *steps=c;unsigned a=0;for(u i=0;i<l&&a!=255;i++){a|=codes(&h);F(&h,&g);h=g;}*cd=a;return a==255?1:2;}
int main(int c,char**v){const char*K[]={"zero","rich","POOR","undecided"};u st;unsigned cd;
 if(v[1][0]=='s'){int a=atoi(v[2]),e=atoi(v[3]);u B=strtoull(v[4],0,10);for(int m=a;m<=e;m++){if(c>5&&m%4!=1)continue;set(m);S x;memset(&x,0,sizeof x);x.w[0]=1;cd=0;int k=run(x,B,&st,&cd);printf("%d %s %llu\n",m,K[k],st);fflush(stdout);}}
 else{int m,j;char wd[32],ty[8];while(scanf("%d %7s %31s %d",&m,ty,wd,&j)==4){set(m);int p=strlen(wd);S x;memset(&x,0,sizeof x);for(int i=0;i<n;i++)if(wd[i%p]=='1')x.w[i>>6]|=1ull<<(i&63);x.w[j>>6]^=1ull<<(j&63);cd=0;int k=run(x,2000000000ull,&st,&cd);printf("%d %s %s %d %s %llu\n",m,ty,wd,j,K[k],st);fflush(stdout);}}
}
