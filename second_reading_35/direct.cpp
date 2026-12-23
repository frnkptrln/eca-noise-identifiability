// gamma, Sel, k_v from eq:kv, no Theorem A, no G1. usage: direct RULE n
#include <bits/stdc++.h>
using namespace std; const int INF=1e9;
struct E{int u,v,w;};
long arb(int n,int r,vector<E>e){long res=0;for(;;){vector<int>in(n,INF),pre(n,-1);for(auto&x:e)if(x.u!=x.v&&x.w<in[x.v]){in[x.v]=x.w;pre[x.v]=x.u;}in[r]=0;
 int c=0;vector<int>id(n,-1),vis(n,-1);for(int i=0;i<n;i++){res+=in[i];int v=i;while(vis[v]!=i&&id[v]<0&&v!=r){vis[v]=i;v=pre[v];}if(v!=r&&id[v]<0){for(int u=pre[v];u!=v;u=pre[u])id[u]=c;id[v]=c++;}}
 if(!c)return res;for(int i=0;i<n;i++)if(id[i]<0)id[i]=c++;for(auto&x:e){int v=x.v;x.u=id[x.u];x.v=id[x.v];if(x.u!=x.v)x.w-=in[v];}n=c;r=id[r];}}
int main(int c,char**a){int R=atoi(a[1]),n=atoi(a[2]),N=1<<n;vector<int>f(N);auto b=[&](int x,int i){return x>>((i+n)%n)&1;};
 for(int x=0;x<N;x++)for(int i=0;i<n;i++)if(R>>(4*b(x,i-1)+2*b(x,i)+b(x,i+1))&1)f[x]|=1<<i;
 vector<int>cy(N,-1);vector<vector<int>>C;for(int x=0;x<N;x++){int y=x;for(int t=0;t<N;t++)y=f[y];if(cy[y]<0){vector<int>z;int w=y;do{cy[w]=C.size();z.push_back(w);w=f[w];}while(w!=y);C.push_back(z);}}
 int m=C.size();vector<vector<int>>V(m,vector<int>(m,INF)),D(m,vector<int>(8,INF));
 for(int i=0;i<m;i++){vector<int>d(N,INF);vector<char>done(N,0);for(int x:C[i])d[x]=0;for(;;){int u=-1;for(int x=0;x<N;x++)if(!done[x]&&(u<0||d[x]<d[u]))u=x;if(u<0)break;done[u]=1;for(int y=0;y<N;y++)d[y]=min(d[y],d[u]+__builtin_popcount(f[u]^y));}
  for(int x=0;x<N;x++){if(cy[x]>=0)V[i][cy[x]]=min(V[i][cy[x]],d[x]);for(int j=0;j<n;j++){int v=4*b(x,j-1)+2*b(x,j)+b(x,j+1);D[i][v]=min(D[i][v],d[x]);}}}
 vector<E>e;for(int i=0;i<m;i++)for(int j=0;j<m;j++)if(i!=j)e.push_back({j,i,V[i][j]});
 vector<long>g(m);long mn=INF;for(int i=0;i<m;i++){g[i]=arb(m,i,e);mn=min(mn,g[i]);}
 int sel=0,top=(n+2)/3;bool ok=1;for(int i=0;i<m;i++){int x=C[i][0],k=0;for(int j=0;j<n;j++)k+=b(x,j)&&!b(x,j-1);bool s=g[i]==mn;sel+=s;if(R==35)ok=ok&&s==(k<=top);}
 printf("rule %d n=%d m=%d gmin=%ld Sel=%d%s k_v(000..111)=",R,n,m,mn,sel,R==35?(ok?" Sel={kappa<=top}":" SEL DIFFERS"):"");long ks=0;for(int v=0;v<8;v++){long k=INF;for(int i=0;i<m;i++)k=min(k,g[i]+D[i][v]-mn);ks=max(ks,k);printf("%ld",k);}
 printf(" k*=%ld %s\n",ks,ks==(n%3==0)&&mn==m-1?"as claimed":"DIFFERS");}
