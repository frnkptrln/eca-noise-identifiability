// From the definitions of Section 2 (own code): cycles, V, gamma (minimum in-tree, Edmonds), Sel, k_v, k*, G1, closed classes, R(n).
// usage: brute NMAX ; rules 22 and 151
#include <bits/stdc++.h>
using namespace std; typedef vector<int> vi;
// minimum arborescence weight, out-tree rooted at r of the reversed graph; edges (u->v,w)
long edm(int n,int r,vector<array<int,3>> E){long res=0;while(1){vi in(n,INT_MAX),pre(n,-1);for(auto&e:E)if(e[0]!=e[1]&&e[2]<in[e[1]]){in[e[1]]=e[2];pre[e[1]]=e[0];}
  in[r]=0;vi id(n,-1),vis(n,-1);int c=0;for(int i=0;i<n;i++){res+=in[i];int v=i;while(vis[v]!=i&&id[v]<0&&v!=r){vis[v]=i;v=pre[v];}if(v!=r&&id[v]<0){for(int u=pre[v];u!=v;u=pre[u])id[u]=c;id[v]=c++;}}
  if(!c)return res;for(int i=0;i<n;i++)if(id[i]<0)id[i]=c++;for(auto&e:E){int u=e[0],v=e[1];e[0]=id[u];e[1]=id[v];if(e[0]!=e[1])e[2]-=in[v];}n=c;r=id[r];}}
int main(int ac,char**av){int NM=atoi(av[1]);int bad=0;auto need=[&](bool b,const char*s,int n){if(!b){printf("VIOLATION %s n=%d\n",s,n);bad++;}};
 set<int> alone;vi kstar22(NM+1);vector<vi> kv22(NM+1);
 for(int rule:{22,151})for(int n=3;n<=NM;n++){int N=1<<n;vi F(N),cm(N);for(int x=0;x<N;x++){int y=0;for(int i=0;i<n;i++){int v=(x>>((i+n-1)%n)&1)*4+(x>>i&1)*2+(x>>((i+1)%n)&1);cm[x]|=1<<v;y|=(rule>>v&1)<<i;}F[x]=y;}
  vi lab(N,-1),st(N,0);vector<vi> C;for(int x=0;x<N;x++){vi p;int y=x;while(!st[y]){st[y]=1;p.push_back(y);y=F[y];}int l;if(st[y]==1){l=C.size();vi c;int z=y;do{c.push_back(z);z=F[z];}while(z!=y);C.push_back(c);}else l=lab[y];for(int q:p){st[q]=2;lab[q]=l;}}
  int m=C.size();vector<vi> V(m,vi(m,1<<20)),Rv(m,vi(8,1<<20));
  // d[y] = least resistance of a path from C arriving at y ; deque 0-1 over layers (state, "after F, flips running")
  for(int c=0;c<m;c++){vector<int> d(2*N,1<<20);deque<pair<int,int>> q;for(int x:C[c]){d[2*x]=0;q.push_back({0,2*x});}while(q.size()){auto[dd,s]=q.front();q.pop_front();if(d[s]<dd)continue;int x=s>>1;auto rel=[&](int t,int w){if(dd+w<d[t]){d[t]=dd+w;if(w)q.push_back({dd+w,t});else q.push_front({dd,t});}};
     if(!(s&1))rel(2*F[x]+1,0);else{rel(2*x,0);for(int j=0;j<n;j++)rel(2*(x^1<<j)+1,1);}}
    for(int x=0;x<N;x++){for(int v=0;v<8;v++)if(cm[x]>>v&1)Rv[c][v]=min(Rv[c][v],d[2*x]);}for(int b=0;b<m;b++)for(int x:C[b])V[c][b]=min(V[c][b],d[2*x]);}
  vector<long> g(m);for(int r=0;r<m;r++){vector<array<int,3>> E;for(int a=0;a<m;a++)for(int b=0;b<m;b++)if(a!=b&&a!=r)E.push_back({b,a,V[a][b]});g[r]=edm(m,r,E);}
  long gm=*min_element(g.begin(),g.end());vi kv(8,1<<20);for(int v=0;v<8;v++)for(int c=0;c<m;c++)kv[v]=min<long>(kv[v],g[c]+Rv[c][v]-gm);int ks=*max_element(kv.begin(),kv.end());
  int Z=rule==22?0:N-1;need(F[Z]==Z,"fixed",n);int z=lab[Z];
  // G1 from lem:edge, independently of V
  vector<vi> A(m,vi(m));for(int c=0;c<m;c++)for(int x:C[c])for(int j=0;j<n;j++){int t=lab[x^1<<j];if(t!=c)A[c][t]=1;}for(int a=0;a<m;a++)for(int b=0;b<m;b++)if(a!=b)need(A[a][b]==(V[a][b]==1),"lem:edge",n);
  vector<vi> T=A;for(int a=0;a<m;a++)T[a][a]=1;for(int k=0;k<m;k++)for(int a=0;a<m;a++)if(T[a][k])for(int b=0;b<m;b++)T[a][b]|=T[k][b];
  int ncl=0;set<int> K;set<set<int>> cl;for(int a=0;a<m;a++){bool ok=true;for(int b=0;b<m;b++)if(T[a][b]&&!T[b][a])ok=false;if(ok){set<int>s;for(int b=0;b<m;b++)if(T[a][b])s.insert(b);cl.insert(s);}}ncl=cl.size();
  vi ds(m,-1);ds[z]=0;deque<int>q{z};int mx=0;while(q.size()){int a=q.front();q.pop_front();for(int b=0;b<m;b++)if(A[b][z>=0?a:a]&&ds[b]<0){ds[b]=ds[a]+1;mx=max(mx,ds[b]);q.push_back(b);}}bool Rn=count(ds.begin(),ds.end(),-1)==0;
  set<int> Sel;for(int c=0;c<m;c++)if(g[c]==gm)Sel.insert(c);bool ret=lab[Z^1]==z,al=Sel==set<int>{z};int cs=0;for(int x:C[lab[Z^1]])cs|=cm[x];
  bool p2=!(n&(n-1));
  need(cl.count({z})==(size_t)ret,"22.1",n);if(al)need(ret,"22.7a",n);if(n%4==0&&!p2)need(!al&&!ret&&cs==255,"22.6/22.7b",n);if(n%4==0)need(ret==p2,"22.5",n);
  if(al&&n>=7){vi e(8,1);e[rule==22?0:7]=0;need(kv==e&&ks==1,"22.8",n);}
  need(Rn,"R(n)",n);if(Rn){set<int>re;for(int b=0;b<m;b++)if(T[z][b])re.insert(b);need(ncl==1&&*cl.begin()==re&&Sel==re&&gm==m-1&&Sel.count(z),"22.9i",n);need(al==ret,"22.9ii",n);if(n%4==0&&n>=8)need(ks==(p2?1:0),"22.9iii",n);}
  if(rule==22){kv22[n]=kv;kstar22[n]=ks;if(al)alone.insert(n);}else{vi w(8);for(int v=0;v<8;v++)w[7-v]=kv[v];need(w==kv22[n],"rule151 transfer",n);}
  printf("rule %d n=%d m=%d |Sel|=%zu gmin=%ld ret=%d alone=%d closed=%d R(n)=%d maxdist=%d k*=%d kv=",rule,n,m,Sel.size(),gm,ret,al,ncl,Rn,mx,ks);for(int v:kv)printf("%d ",v);puts("");fflush(stdout);}
 printf("alone:");for(int a:alone)printf(" %d",a);printf("\nviolations: %d\n",bad);}
