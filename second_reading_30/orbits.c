/* own orbit program: flips of 0, Q-word, w-word; detects return up to rotation (hash-free: Brent against all rotations of a saved state via min-rotation only at saved state) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint64_t u;static int n;static u full;
static inline u rl(u x,int k){return k?((x<<k)|(x>>(n-k)))&full:x;}
static inline u F(u x){u a=rl(x,1),c=rl(x,n-1);return ((~a&~x&c)|(~a&x&~c)|(~a&x&c)|(a&~x&~c))&full;}
static int per(u x){int p=1;while(rl(x,p%n)!=x)p++;return p;}
static int codes(u x){u a=rl(x,1),c=rl(x,n-1);int m=0;for(int v=0;v<8;v++)if((v&4?a:~a)&(v&2?x:~x)&(v&1?c:~c)&full)m|=1<<v;return m;}
static void go(const char*nm,int j,u s){u a=s,b=F(s),L=1,P=1;while(a!=b){if(P==L){a=b;P*=2;L=0;}b=F(b);L++;}
 int m=0;u x=b;for(u i=0;i<L&&m!=255;i++){m|=codes(x);x=F(x);}
 printf("n=%d %s flip %d: start period %d, cycle length %llu, period %d, codes %d\n",n,nm,j,per(s),(unsigned long long)L,per(b),m);fflush(stdout);}
int main(int c,char**v){n=atoi(v[1]);full=(1ull<<n)-1;int only=c>2?atoi(v[2]):-1;go("0",0,1);
 const char*W[2]={"11100","111110000100"};for(int q=0;q<2;q++){int p=strlen(W[q]);if(n%p)continue;u x=0;for(int i=0;i<n;i++)if(W[q][i%p]=='1')x|=1ull<<i;
  for(int j=0;j<p;j++)if(only<0||j==only)go(W[q],j,x^1ull<<j);}}
