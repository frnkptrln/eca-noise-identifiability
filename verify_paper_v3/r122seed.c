/* Rule 122, odd n: does the orbit of the single one e_0 reach the zero state?
   Written for Section 6.2, class 122 (last sentence).  Own code; f = 0 exactly on 000, 010, 111.
   Usage: ./r122seed NMAX CAP     (odd n <= 127; Brent's algorithm; CAP = largest number of steps followed) */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u;
static int n; static u mask;
static u step(u x){                       /* bit i = cell i; left neighbour a = cell i-1, right neighbour c = cell i+1 */
  u a=((x<<1)|(x>>(n-1)))&mask, c=((x>>1)|(x<<(n-1)))&mask, b=x;
  /* f(a,b,c)=1 on 001,011,100,101,110: a xor c, or a and c and not b */
  return ((a^c)|(a&c&~b))&mask;
}
int main(int argc,char**argv){
  int N=atoi(argv[1]); long long cap=atoll(argv[2]);
  /* check of the step against the rule table on all windows */
  n=5; mask=31; for(unsigned x=0;x<32;x++){u y=step(x);for(int i=0;i<5;i++){int a=x>>((i+4)%5)&1,b=x>>i&1,c=x>>((i+1)%5)&1;
    int f=(122>>(4*a+2*b+c))&1; if(((int)(y>>i)&1)!=f){puts("step wrong");return 1;}}}
  int yes=0,no=0,und=0;
  for(n=3;n<=N;n+=2){ mask=(n==128)?~(u)0:(((u)1<<n)-1);
    u tort=1,hare=step(1); long long pw=1,lam=1,t=1; int z=(hare==0);
    while(!z && tort!=hare && t<cap){ if(pw==lam){tort=hare;pw*=2;lam=0;} hare=step(hare);lam++;t++; if(hare==0)z=1; }
    const char*r; if(z){r="reaches 0";yes++;} else if(tort==hare){r="does not reach 0";no++;} else {r="not followed to the end";und++;}
    printf("n=%d %s%s steps=%lld", n, r, ((n+1)&n)==0?" [n=2^k-1]":"", t); if(!z&&tort==hare)printf(" period=%lld",lam); puts("");
  }
  printf("odd n = 3..%d: reaches 0 at %d, does not at %d, not followed %d\n",N,yes,no,und); return 0;
}
