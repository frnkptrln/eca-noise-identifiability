#include <cstdio>
typedef unsigned long long U;int n;U m;
U F(U x){U l=(x<<1|x>>(n-1))&m,r=(x>>1|x<<(n-1))&m;return((~l&~x&~r)|(~l&x&r)|(l&x&~r))&m;}
int main(){for(int s=0;s<2;s++){printf(s?"1+e_0:":"e_0:");for(n=3;n<=62;n++){m=(1ull<<n)-1;U a=s?m^1:1,b=F(a);unsigned long long p=1,k=1;bool u=false;
 while(a!=b){if(b==0||b==m){u=true;break;}if(p==k){a=b;p*=2;k=0;}b=F(b);k++;}if(u)printf(" %d",n);fflush(stdout);}puts(" (n<=62)");}}
