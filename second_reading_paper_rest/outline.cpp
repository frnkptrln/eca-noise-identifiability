// tests of claims made in the outlines of 6.3
#include <bits/stdc++.h>
using namespace std;typedef uint32_t u;int R,n;u M;
static inline u F(u x){u l=((x<<1)|(x>>(n-1)))&M,r=((x>>1)|(x<<(n-1)))&M,y=0;for(int v=0;v<8;v++)if(R>>v&1){u a=(v&4)?l:~l,b=(v&2)?x:~x,c=(v&1)?r:~r;y|=a&b&c;}return y&M;}
bool has(u x,int v){u l=((x<<1)|(x>>(n-1)))&M,r=((x>>1)|(x<<(n-1)))&M;u a=(v&4)?l:~l,b=(v&2)?x:~x,c=(v&1)?r:~r;return a&b&c&M;}
void runs(u x,vector<int>&o,vector<int>&z){o.clear();z.clear();int s=0;auto b=[&](int i){return x>>(((i%n)+n)%n)&1;};while(b(s)==b(s-1))s++;int L=0;for(int k=0;k<n;k++){L++;if(b(s+k)!=b(s+k+1)){(b(s+k)?o:z).push_back(L);L=0;}}}
bool quiet(u x){if(x==0||x==M)return true;vector<int>o,z;runs(x,o,z);for(int a:o)if(a<2)return false;for(int b:z)if(b<4)return false;return true;}
int main(){vector<int>o,z;
 R=73;for(n=6;n<=22;n+=2){M=(1u<<n)-1;int mx=0;for(u x=1;x<M;x++){runs(x,o,z);bool k=true;for(int a:o)k&=a&1;for(int a:z)k&=a&1;if(!k)continue;u y=x;for(int t=1;t<=60;t++){y=F(y);if(y==0){mx=max(mx,t);break;}if(y==M)break;}}printf("73 n=%d all-odd-run states: latest arrival at 0 within 60 steps: %d\n",n,mx);}
 R=37;for(n=8;n<=22;n++){M=(1u<<n)-1;long bad=0,c=0;for(u x=1;x<M;x++){runs(x,o,z);if(6*(int)o.size()>=n)continue;c++;u y=x;bool q=false;for(int t=0;t<400&&!q;t++){q=quiet(y);y=F(y);}bad+=!q;}printf("37 n=%d states with fewer than n/6 runs of ones: %ld, not ending quiet: %ld\n",n,c,bad);}
 R=122;for(n=3;n<=20;n++){u N=1u<<n;M=N-1;vector<char>d(N,0);int miss=0;vector<u> w;vector<int> st(N,0);int t=0;
  for(u s=0;s<N;s++){if(st[s])continue;t++;u x=s;while(!st[x]){st[x]=t;x=F(x);}if(st[x]==t){u y=x;bool b=false;do{b|=has(y,3)&&has(y,4);y=F(y);}while(y!=x);if(!b){miss++;w.push_back(x);}}}
  printf("122 n=%d cycles without a state that has both 011 and 100: %d\n",n,miss);}
}
