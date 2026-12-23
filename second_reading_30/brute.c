/* own check, rule 30 by its number, all 2^n states: Lemma 2, Lemma 3, single flips, (8),(9),(10), closed classes of G1.
   usage: brute n0 n1 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t u;
static int n; static u N,full;
static u rot(u x,int k){k%=n;return k?((x<<k)|(x>>(n-k)))&full:x;}           /* cell i -> i+k */
static u F(u x){u y=0;for(int i=0;i<n;i++){int a=x>>((i+n-1)%n)&1,b=x>>i&1,c=x>>((i+1)%n)&1;y|=(u)(30>>(4*a+2*b+c)&1)<<i;}return y;}
static int codes(u x){int m=0;for(int i=0;i<n;i++){int a=x>>((i+n-1)%n)&1,b=x>>i&1,c=x>>((i+1)%n)&1;m|=1<<(4*a+2*b+c);}return m;}
static int per(u x){for(int p=1;p<=n;p++)if(rot(x,p)==x)return p;return n;}  /* no use of p|n */
static u wd(const char*s){u x=0;int p=strlen(s);for(int i=0;i<n;i++)if(s[i%p]=='1')x|=1u<<i;return x;}
static int isrot(u x,u y){for(int k=0;k<n;k++)if(rot(y,k)==x)return 1;return 0;}
static int pow2(int a){return a>0&&!(a&(a-1));}
#define DIE(...) {printf("FAIL n=%d ",n);printf(__VA_ARGS__);puts("");exit(1);}
int main(int c,char**v){for(n=atoi(v[1]);n<=atoi(v[2]);n++){N=1u<<n;full=N-1;
 u*f=malloc(4*N);int*w=malloc(4*N);unsigned char*p=malloc(N),*pre=calloc(N,1);
 for(u x=0;x<N;x++){f[x]=F(x);p[x]=per(x);} for(u x=0;x<N;x++)pre[f[x]]++;
 /* Lemma 3 */
 for(u x=0;x<N;x++){u z=f[x];if(z==0){if(x&&x!=full)DIE("3a0")}else if(z==full){if(n%3||!isrot(x,wd("001")))DIE("3a1")}
   else if(p[z]!=p[x]&&2*p[z]!=p[x])DIE("3a")}
 if(n%2==0){u a=wd("01"),b=wd("10");if(f[a]!=a||f[b]!=b||pre[a]!=1||pre[b]!=1)DIE("3b")}
 /* single flips */
 long small=0;if(n>=3)for(u x=0;x<N;x++)if(p[x]<n){small++;for(int j=0;j<n;j++)if(p[x^(1u<<j)]!=n)DIE("flip %u %d",x,j)}
 if(n==12){u x=wd("111110000100");for(int j=0;j<n;j++)if(p[x^(1u<<j)]!=n)DIE("flip w")}
 /* cycles */
 memset(w,255,4*(size_t)N);int m=0,cap=1024;u*rep=malloc(4*cap);
 for(u s=0;s<N;s++){u x=s;while(w[x]==-1){w[x]=-2;x=f[x];}int id;if(w[x]==-2){id=m;if(m==cap)rep=realloc(rep,4*(cap*=2));rep[m++]=x;}else id=w[x];
   x=s;while(w[x]==-2){w[x]=id;x=f[x];}}
 int*cd=calloc(m,4),*cp=calloc(m,4);int lack=0,exp=1+(n%2==0?2:0)+(n%5==0)+(n%12==0?4:0);
 for(int i=0;i<m;i++){u x=rep[i];int L=0;cp[i]=p[x];do{cd[i]|=codes(x);if(p[x]!=cp[i])DIE("period not constant on cycle");x=f[x];L++;}while(x!=rep[i]);
   if(cd[i]!=255){lack++;if(!(x==0||(n%2==0&&(x==wd("01")||x==wd("10")))||(n%5==0&&isrot(x,wd("11100"))&&L==5)||(n%12==0&&isrot(x,wd("111110000100"))&&L==3)))DIE("Lemma2 %u",x)}}
 if(lack!=exp)DIE("Lemma2 count %d %d",lack,exp)
 /* (8),(9),(10) for ALL y with p(y)=n */
 long full_per=0,to0=0;
 if(n>=4)for(u y=0;y<N;y++)if(p[y]==n){full_per++;int k=w[y];u r=rep[k];if(n%2==0&&(r==wd("01")||r==wd("10")))DIE("(8)")
   if(r==0){to0++;if(n%3||!pow2(n/3))DIE("(9) %u",y)}else if(n%cp[k]||!pow2(n/cp[k]))DIE("(10)")}
 /* G1: closed classes by reachability */
 char*A=calloc((size_t)m*m,1);for(int i=0;i<m;i++){u x=rep[i];do{for(int j=0;j<n;j++)A[(size_t)i*m+w[x^(1u<<j)]]=1;x=f[x];}while(x!=rep[i]);A[(size_t)i*m+i]=1;}
 for(int k=0;k<m;k++)for(int i=0;i<m;i++)if(A[(size_t)i*m+k])for(int j=0;j<m;j++)A[(size_t)i*m+j]|=A[(size_t)k*m+j];
 int nc=0;char buf[400]="";for(int i=0;i<m;i++){int closed=1,first=1,sz=0,any=0,un=0;for(int j=0;j<m;j++)if(A[(size_t)i*m+j]){if(!A[(size_t)j*m+i])closed=0;else{if(j<i)first=0;sz++;any|=cd[j]==255;un|=cd[j];}}
   if(closed&&first){nc++;sprintf(buf+strlen(buf)," [size %d, a cycle with all codes: %s, union of codes %d]",sz,any?"yes":"no",un);
     int q=n;while(q%2==0)q/=2;if(n>=4&&q!=3&&q!=5&&!any)DIE("Theorem 1(a)")}}
 long c0=0,c1=0,c2=0,c3=0;for(u x=0;x<N;x++){if(pre[x]==0)c0++;else if(pre[x]==1)c1++;else if(pre[x]==2)c2++;else c3++;}
 printf("n=%d ok: cycles %d, lacking %d; full-period states %ld, of them to zero %ld; preimages 0/1/2/3+: %ld/%ld/%ld/%ld; closed classes %d%s\n",n,m,lack,full_per,to0,c0,c1,c2,c3,nc,buf);fflush(stdout);
 free(f);free(w);free(p);free(pre);free(A);free(rep);free(cd);free(cp);}return 0;}
