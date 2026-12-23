/* n beyond enumeration: ALL states with exactly p short domains and M long domains of given n (all length patterns, all values of the free
   cells), p short fixed.  Keeps those periodic and checks Theorem 4 on them.  ./low26 n p : every (M, lengths).  Rotation: D_1 short at cell 0.
   Periodicity: iterate U; drop as soon as p falls; otherwise Brent for the cycle; a state counts if it lies on its cycle. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u; static int n,p; static u K; static long tot,kept,per,bad,hist[8]; static int len[64];
static inline u rl(u x,int k){k%=n;return k?((x<<k)|(x>>(n-k)))&K:x;}
static inline u U(u x){u a=rl(x,2),b=rl(x,1);return (x^(a&(~b|x)))&K;}            /* formula (1); compared with rule number 26 in main */
static u Us(u x){u y=0;for(int i=0;i<n;i++){int k=4*(x>>((i+n-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1);if(26>>k&1)y|=1ull<<((i+1)%n);}return y;}
static int doms(u x,int*mn,int*mx){int s[64],c=0,q=-1,first=-1,l=-1;*mn=99;*mx=0;int pr=63-__builtin_clzll(x)-n;for(u y=x;y;y&=y-1){int j=__builtin_ctzll(y);if((j-pr)&1)s[c++]=j;pr=j;}
 int k=0;for(int i=0;i<c;i++){int d=i+1<c?s[i+1]-s[i]:s[0]+n-s[i];if(d==1)k++;else{if(d<*mn)*mn=d;if(d>*mx)*mx=d;}}return k|c<<8;}
static void test(u x){tot++;int a,b;u y=x;int c0=doms(x,&a,&b);for(int i=0;i<3*n;i++){y=U(y);if(!y||doms(y,&a,&b)!=c0)return;}
 kept++;u t=x,h=U(x);long pw=1,lam=1;while(t!=h){if(pw==lam){t=h;pw*=2;lam=0;}h=U(h);lam++;if(lam>1L<<26){bad++;return;}}
 h=x;for(long i=0;i<lam;i++)h=U(h);if(h!=x)return;per++;int k=doms(x,&a,&b)&255,M=(doms(x,&a,&b)>>8)-k,r=(a-1)/2,e=0;while((1<<e)<r)e++;
 int ok=a==b&&(1<<e)==r&&n==k+M*a&&(e?M%r==0&&(M/r-k)%2==0:k%2==0)&&k*r<=M*(r+1);y=x;for(int i=0;i<=r;i++)y=U(y);ok&=y==rl(x,a);
 for(long i=0;i<(lam<4*n?lam:4*n);i++){y=U(y);int g=doms(y,&a,&b);if(g!=c0||a!=b||a!=2*r+1)ok=0;}if(!ok)bad++;hist[e]++;}
static void fill(int m){int f[64],q=0,s=0;u x=0;for(int i=0;i<m;i++){x|=1ull<<s;for(int k=2;k<len[i];k+=2)f[q++]=s+k;s+=len[i];}
 for(u v=0;v<1ull<<q;v++){u y=x;for(int i=0;i<q;i++)if(v>>i&1)y|=1ull<<f[i];test(y);}}
static void rec(int m,int left,int sh){if(!left){if(!sh)fill(m);return;}if(sh&&left>=1){len[m]=1;rec(m+1,left-1,sh-1);}for(int d=3;d<=left-sh;d+=2){len[m]=d;rec(m+1,left-d,sh);}}
int main(int c,char**v){n=atoi(v[1]);p=atoi(v[2]);K=(1ull<<n)-1;srand(1);for(int i=0;i<100000;i++){u x=(((u)rand()<<31)^rand()^((u)rand()<<50))&K;if(U(x)!=Us(x)){puts("rule");return 1;}}
 if(c>3){int a=atoi(v[3]),d=(2<<a)+1,M=(n-p)/d;/* only long domains of length d, all orders */ for(u o=0;o<1ull<<(p+M-1);o++)if(__builtin_popcountll(o)==M){len[0]=1;for(int i=0;i<p+M-1;i++)len[i+1]=o>>i&1?d:1;fill(p+M);}}
 else{len[0]=1;rec(1,n-1,p-1);}
 printf("n=%d p=%d%s: states %ld, still with the same (p,chi) after 3n steps %ld, periodic %ld (a=0: %ld, 1: %ld, 2: %ld, 3: %ld), violations %ld\n",n,p,c>3?" (equal long domains)":"",tot,kept,per,hist[0],hist[1],hist[2],hist[3],bad);}
