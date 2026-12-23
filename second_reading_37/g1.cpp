// Own one-flip graph of rule 37, all states: closed classes, codes, which quiet cycles lie in the closed class.
#include <bits/stdc++.h>
using namespace std; typedef unsigned u;int n;u M;
u rl(u x){return ((x<<1)|(x>>(n-1)))&M;}u rr(u x){return (x>>1)|((x&1)<<(n-1));}
u F(u x){u a=rl(x),c=rr(x);return ((~a&~c)|(a&~x&c))&M;}
int runs(u x){return __builtin_popcount(x&~rl(x));}
bool quiet(u x){if(x==0||x==M)return true;if(x&~rl(x)&~rr(x))return false;u z=~x&M;u s=z&~rl(z);for(int i=0;i<4;i++){if(s&~z)return false;s=rl(s);}return true;}
int main(int c,char**v){for(n=atoi(v[1]);n<=atoi(v[2]);n++){M=(1u<<n)-1;vector<int>e(1u<<n,-1);vector<u>rep;
 for(u x=0;x<=M;x++)if(e[x]<0){vector<u>p;u y=x;while(e[y]==-1){e[y]=-2;p.push_back(y);y=F(y);}int id;if(e[y]==-2){id=rep.size();rep.push_back(y);}else id=e[y];for(u z:p)e[z]=id;}
 int m=rep.size();vector<vector<int>>g(m),h(m);vector<char>q(m);long badP5=0,fix=0,fixbad=0;
 for(int C=0;C<m;C++){q[C]=quiet(rep[C]);if(F(rep[C])==rep[C]){fix++;}u z=rep[C];do{for(int j=0;j<n;j++){int D=e[z^(1u<<j)];if(D!=C)g[C].push_back(D);}z=F(z);}while(z!=rep[C]);
  sort(g[C].begin(),g[C].end());g[C].erase(unique(g[C].begin(),g[C].end()),g[C].end());for(int D:g[C])h[D].push_back(C);}
 for(int C=0;C<m;C++)if(q[C])for(int D:g[C])if(!q[D])badP5++;
 auto reach=[&](vector<int>s,vector<vector<int>>&G){vector<char>r(m,0);for(int a:s)r[a]=1;while(s.size()){int a=s.back();s.pop_back();for(int b:G[a])if(!r[b])r[b]=1,s.push_back(b);}return r;};
 vector<int>Q;for(int C=0;C<m;C++)if(q[C])Q.push_back(C);auto r4=reach(Q,h);long no4=count(r4.begin(),r4.end(),0);
 // closed classes: walk to a sink by repeated forward sets
 vector<char>done(m,0);int classes=0;vector<char>K;for(int C=0;C<m;C++)if(!done[C]){int a=C;for(;;){auto f=reach({a},g);auto b=reach({a},h);int o=-1;for(int i=0;i<m;i++)if(f[i]&&!b[i]){o=i;break;}if(o<0){bool nw=!done[a];if(nw){classes++;K=f;auto bb=reach({a},h);for(int i=0;i<m;i++)if(bb[i])done[i]=1;}break;}
   if(done[o]){auto bb=reach({C},h);for(int i=0;i<m;i++)if(bb[i])done[i]=1;done[C]=1;break;}a=o;}}
 int codes=0,flip=0;bool allq=true;map<int,pair<int,int>>cnt;long size=0;
 for(int C=0;C<m;C++){if(q[C]){int k=min(runs(rep[C]),99);cnt[k].second++;if(K[C])cnt[k].first++;}if(K[C]){size++;if(!q[C])allq=false;u z=rep[C];do{for(int j=-1;j<n;j++){u y=j<0?z:z^(1u<<j);int cc=0;for(int i=0;i<n;i++)cc|=1<<(4*(y>>((i+1)%n)&1)+2*(y>>i&1)+(y>>((i+n-1)%n)&1));(j<0?codes:flip)|=cc;}z=F(z);}while(z!=rep[C]);}}
 printf("n=%d n%%6=%d cycles=%d fixed=%ld closed=%d |K|=%ld codes0=",n,n%6,m,fix,classes,size);for(int v=0;v<8;v++)if(!(codes>>v&1))printf("%d%d%d,",v>>2,v>>1&1,v&1);
 printf(" allcodes_after_flip=%d K_quiet=%d edges quiet->nonquiet=%ld cycles without path to quiet=%ld; quiet in K by runs:",(flip|codes)==255,allq,badP5,no4);for(auto&a:cnt)printf(" %d:%d/%d",a.first,a.second.first,a.second.second);puts("");fflush(stdout);}}
