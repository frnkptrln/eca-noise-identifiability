// orb RULE N HEXSTATE CAP : Brent cycle search, prints transient bound, period, whether a constant state is met, and the least rotation-free info
#include <bits/stdc++.h>
using namespace std; typedef unsigned __int128 U; int R,n;U M;
static inline U F(U x){U l=((x<<1)|(x>>(n-1)))&M,r=((x>>1)|(x<<(n-1)))&M,y=0;
 for(int v=0;v<8;v++)if(R>>v&1){U a=(v&4)?l:~l,b=(v&2)?x:~x,c=(v&1)?r:~r;y|=a&b&c;}return y&M;}
int per(U x){for(int p=1;p<=n;p++)if(n%p==0){U y=p==n?x:((x<<p)|(x>>(n-p)))&M;if(y==x)return p;}return n;}
int main(int c,char**a){R=atoi(a[1]);n=atoi(a[2]);M=n==128?~(U)0:(((U)1<<n)-1);U x=0;string w=a[3];
 if(w=="e0")x=1;else if(w=="1e0")x=M^1;else{for(int i=0;i<n;i++)if(w[i%w.size()]=='1')x|=(U)1<<i;if(c>5)x^=(U)1<<atoi(a[5]);}
 double cap=atof(a[4]);U t=x,h=F(x);unsigned long long p=1,l=1,s=1;long long tz=-1;
 if(h==0||h==M)tz=1;
 while(t!=h){if(p==l){t=h;p*=2;l=0;}h=F(h);l++;s++;if(tz<0&&(h==0||h==M))tz=s;if(s>cap){printf("rule %d n %d %s capped at %llu\n",R,n,a[3],s);return 0;}}
 printf("rule %d n %d %s%s period %llu ends_on_constant %d first_constant_at %lld spatial_period %d\n",R,n,a[3],c>5?(string("+e")+a[5]).c_str():"",l,h==0||h==M,tz,per(h));}
