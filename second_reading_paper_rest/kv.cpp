// own program: kv RULE N MODE ; MODE def = everything from the definitions (V by 0-1 BFS, gamma by Edmonds), g1 = one-flip graph
#include <bits/stdc++.h>
using namespace std; typedef uint32_t u; int R,n; u M;
static inline u F(u x){u l=((x<<1)|(x>>(n-1)))&M, r=((x>>1)|(x<<(n-1)))&M,y=0;
 for(int v=0;v<8;v++) if(R>>v&1){u a=(v&4)?l:~l,b=(v&2)?x:~x,c=(v&1)?r:~r;y|=a&b&c;} return y&M;}
static int codes(u x){u l=((x<<1)|(x>>(n-1)))&M, r=((x>>1)|(x<<(n-1)))&M;int s=0;
 for(int v=0;v<8;v++){u a=(v&4)?l:~l,b=(v&2)?x:~x,c=(v&1)?r:~r;if(a&b&c&M)s|=1<<v;} return s;}
// weight of min in-tree to root, dense Edmonds; w[i][j] = weight of i->j
long intree(vector<vector<int>> w,int root){ long res=0; int m=w.size();
 while(true){ vector<int> to(m,-1); 
  for(int i=0;i<m;i++) if(i!=root){int b=-1;for(int j=0;j<m;j++) if(j!=i&&(b<0||w[i][j]<w[i][b]))b=j; to[i]=b;res+=w[i][b];}
  vector<int> id(m,-1),vis(m,-1);int c=0;
  for(int i=0;i<m;i++){int v=i;while(v!=root&&vis[v]<0){vis[v]=i;v=to[v];}
   if(v!=root&&vis[v]==i&&id[v]<0){ int s=v; do{id[v]=c;v=to[v];}while(v!=s); c++; } }
  if(!c) return res; for(int i=0;i<m;i++) if(id[i]<0) id[i]=c++;
  vector<vector<int>> q(c,vector<int>(c,1<<20));
  for(int i=0;i<m;i++)for(int j=0;j<m;j++) if(id[i]!=id[j]) q[id[i]][id[j]]=min(q[id[i]][id[j]],w[i][j]-(i==root?0:w[i][to[i]]));
  w=q;root=id[root];m=c; } }
int main(int c_,char**a){R=atoi(a[1]);n=atoi(a[2]);bool def=!strcmp(a[3],"def");u N=1u<<n;M=N-1;
 vector<int> cyc(N,-1);vector<vector<u>> C; vector<u> st;
 for(u s=0;s<N;s++) if(cyc[s]==-1){u x=s;st.clear();while(cyc[x]==-1){cyc[x]=-2;st.push_back(x);x=F(x);}
  int k; if(cyc[x]==-2){k=C.size();C.push_back({});u y=x;do{C[k].push_back(y);y=F(y);}while(y!=x);}else k=cyc[x];
  for(u y:st)cyc[y]=k;}
 int m=C.size(); vector<int> cd(m,0);for(int i=0;i<m;i++)for(u x:C[i])cd[i]|=codes(x);
 vector<vector<int>> G(m); for(int i=0;i<m;i++){for(u x:C[i])for(int j=0;j<n;j++){int d=cyc[x^(1u<<j)];if(d!=i)G[i].push_back(d);}sort(G[i].begin(),G[i].end());G[i].erase(unique(G[i].begin(),G[i].end()),G[i].end());}
 // SCC iterative Tarjan
 vector<int> low(m),num(m,-1),comp(m,-1),S;int t=0,nc=0;
 for(int s=0;s<m;s++)if(num[s]<0){vector<pair<int,int>> q{{s,0}};num[s]=low[s]=t++;S.push_back(s);
  while(!q.empty()){int v=q.back().first;if(q.back().second<(int)G[v].size()){int w=G[v][q.back().second++];if(num[w]<0){num[w]=low[w]=t++;S.push_back(w);q.push_back({w,0});}else if(comp[w]<0)low[v]=min(low[v],num[w]);}
   else{q.pop_back();if(!q.empty())low[q.back().first]=min(low[q.back().first],low[v]);if(low[v]==num[v]){int w;do{w=S.back();S.pop_back();comp[w]=nc;}while(w!=v);nc++;}}}}
 vector<char> cl(nc,1);for(int i=0;i<m;i++)for(int d:G[i])if(comp[d]!=comp[i])cl[comp[i]]=0;
 int ncl=0;for(char c:cl)ncl+=c;
 printf("H rule=%d n=%d m=%d closed=%d",R,n,m,ncl);
 vector<int> sel(m,0);
 if(def){ vector<vector<int>> V(m,vector<int>(m)),D(m,vector<int>(8,1<<20));
  vector<int> mask(N);for(u x=0;x<N;x++)mask[x]=codes(x);
  for(int i=0;i<m;i++){ vector<int> d(2*(size_t)N,1<<20);deque<u> q; for(u x:C[i]){d[2*x]=0;q.push_back(2*x);} // 2x: arrived at x; 2x+1: middle of a step
   while(!q.empty()){u z=q.front();q.pop_front();u x=z>>1;int dz=d[z];
    if(!(z&1)){u y=2*F(x)+1;if(d[y]>dz){d[y]=dz;q.push_front(y);}}
    else{if(d[2*x]>dz){d[2*x]=dz;q.push_front(2*x);}for(int j=0;j<n;j++){u y=2*(x^(1u<<j))+1;if(d[y]>dz+1){d[y]=dz+1;q.push_back(y);}}}}
   for(int j=0;j<m;j++){int b=1<<20;for(u x:C[j])b=min(b,d[2*x]);V[i][j]=b;}
   for(u x=0;x<N;x++)for(int v=0;v<8;v++)if(mask[x]>>v&1)D[i][v]=min(D[i][v],d[2*x]); }
  vector<long> g(m);long gm=1L<<40;for(int i=0;i<m;i++){g[i]=m>1?intree(V,i):0;gm=min(gm,g[i]);}
  int ks=0;printf(" gmin=%ld k=",gm);for(int v=0;v<8;v++){long b=1L<<40;for(int i=0;i<m;i++)b=min(b,g[i]+D[i][v]);printf("%ld%s",b-gm,v<7?"-":"");ks=max(ks,(int)(b-gm));}
  printf(" kstar=%d\n",ks);for(int i=0;i<m;i++)sel[i]=g[i]==gm;
  if(m<=6){for(int i=0;i<m;i++){printf("V");for(int j=0;j<m;j++)printf(" %d",V[i][j]);printf("  gamma=%ld\n",g[i]);}}
 }else puts("");
 for(int i=0;i<m;i++){u r=*min_element(C[i].begin(),C[i].end());printf("C %u %zu %d %d %d %d",r,C[i].size(),cd[i],cl[comp[i]]?comp[i]:-1,sel[i],i);
  if(m<=6){printf(" ->");for(int d:G[i])printf(" %d",d);} puts("");}
}
