// k_v from the definitions: V by 0-1 BFS, gamma by minimum in-arborescence (Chu-Liu/Edmonds), all roots
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <deque>
#include <algorithm>
using namespace std;
int f(int R,int x,int n){int y=0;for(int i=0;i<n;i++){int a=x>>((i+n-1)%n)&1,b=x>>i&1,c=x>>((i+1)%n)&1;y|=(R>>(4*a+2*b+c)&1)<<i;}return y;}
struct E{int u,v,w;};
long arb(int n,int r,vector<E> e){long res=0;while(1){vector<int>in(n,1e9),pre(n,-1);for(auto&x:e)if(x.u!=x.v&&x.w<in[x.v]){in[x.v]=x.w;pre[x.v]=x.u;}in[r]=0;for(int i=0;i<n;i++)res+=in[i];vector<int>id(n,-1),vis(n,-1);int c=0;for(int i=0;i<n;i++){int v=i;while(vis[v]!=i&&id[v]==-1&&v!=r){vis[v]=i;v=pre[v];}if(v!=r&&id[v]==-1){for(int u=pre[v];u!=v;u=pre[u])id[u]=c;id[v]=c++;}}if(!c)return res;for(int i=0;i<n;i++)if(id[i]==-1)id[i]=c++;for(auto&x:e){int v=x.v;x.u=id[x.u];x.v=id[x.v];if(x.u!=x.v)x.w-=in[v];}n=c;r=id[r];}}
int main(int ac,char**av){for(int n=atoi(av[1]);n<=atoi(av[2]);n++)for(int R:{18,146,183,182}){int S=1<<n;vector<int>F(S),cy(S,-1);for(int x=0;x<S;x++)F[x]=f(R,x,n);vector<vector<int>>C;for(int x=0;x<S;x++){if(cy[x]!=-1)continue;vector<int>p;int y=x;while(cy[y]==-1){cy[y]=-2;p.push_back(y);y=F[y];}int id;if(cy[y]==-2){id=C.size();C.push_back({});int w=y;do{C[id].push_back(w);w=F[w];}while(w!=y);}else id=cy[y];for(int w:p)cy[w]=id;}
 int m=C.size();vector<vector<int>>Rv(m,vector<int>(8,1e9));vector<E>e;vector<int>code(S,0);for(int x=0;x<S;x++)for(int j=0;j<n;j++)code[x]|=1<<(4*(x>>((j+n-1)%n)&1)+2*(x>>j&1)+(x>>((j+1)%n)&1));
 for(int i=0;i<m;i++){vector<int>d(2*S,1e9);deque<int>q;for(int x:C[i]){d[x]=0;q.push_back(x);} // node x: state; S+y: image before noise
  while(!q.empty()){int a=q.front();q.pop_front();int D=d[a];if(a<S){int b=S+F[a];if(D<d[b]){d[b]=D;q.push_front(b);}}else{int y=a-S;if(D<d[y]){d[y]=D;q.push_front(y);}for(int j=0;j<n;j++){int b=S+(y^(1<<j));if(D+1<d[b]){d[b]=D+1;q.push_back(b);}}}}
  for(int k=0;k<m;k++)if(k!=i){int b=1e9;for(int x:C[k])b=min(b,d[x]);e.push_back({k,i,b});} // reversed
  for(int x=0;x<S;x++)for(int v=0;v<8;v++)if(code[x]>>v&1)Rv[i][v]=min(Rv[i][v],d[x]);}
 vector<long>g(m);for(int i=0;i<m;i++)g[i]=arb(m,i,e);long gm=*min_element(g.begin(),g.end());int sel=0;for(long a:g)sel+=a==gm;
 printf("n=%d R%d m=%d gmin=%ld selected=%d g0-gmin=%ld g1-gmin=%ld k=",n,R,m,gm,sel,g[cy[0]]-gm,g[cy[S-1]]-gm);int ks=0;for(int v=0;v<8;v++){long k=1e9;for(int i=0;i<m;i++)k=min(k,g[i]+Rv[i][v]);printf("%ld%s",k-gm,v<7?"-":"");ks=max<int>(ks,k-gm);}printf(" k*=%d\n",ks);fflush(stdout);}}
