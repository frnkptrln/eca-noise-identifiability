// Own check of (1)-(4), Lemma 2, (5), Lemma 4 and Theorem 1 of PROOF_73 on all states. Usage: graph nmin nmax
#include <cstdio>
#include <vector>
#include <set>
#include <algorithm>
#include <cstdlib>
using namespace std; typedef unsigned U; int n; U mask;
int b(U x,int i){return x>>(((i%n)+n)%n)&1;}
U F(U x){U y=0;for(int i=0;i<n;i++){int c=4*b(x,i-1)+2*b(x,i)+b(x,i+1);if(73>>c&1)y|=1u<<i;}return y;}
U W(U x){U w=0; if(x==0||x==mask)return 0; for(int i=0;i<n;i++)if(!b(x,i-1)&&b(x,i)&&b(x,i+1)&&!b(x,i+2))w|=1u<<i;return w;} // first cells
void bad(const char*s,U x){printf("FAIL %s n=%d x=%u\n",s,n,x);exit(1);}
int main(int c,char**v){for(n=atoi(v[1]);n<=atoi(v[2]);n++){mask=(1u<<n)-1;U S=1u<<n;vector<U>f(S);for(U x=0;x<S;x++)f[x]=F(x);
 // runs
 for(U x=1;x<mask;x++){ if((W(x)&~W(f[x])))bad("wall",x); if(f[x]==mask)bad("one",x);
  for(int i=0;i<n;i++)if(b(x,i-1)!=b(x,i)){int L=1;while(b(x,i+L)==b(x,i))L++;int s=b(x,i);
   for(int j=0;j<L;j++){int e=(j==0||j==L-1);int want= s==0?(e?0:1):(L==1?0:(e?1:0)); if(b(f[x],i+j)!=want)bad("run",x);}}}
 vector<int>id(S,-1);vector<vector<U>>cy;vector<int>st(S,0);
 for(U x=0;x<S;x++)if(id[x]<0){vector<U>p;U y=x;while(id[y]<0&&!st[y]){st[y]=1;p.push_back(y);y=f[y];}int k;if(id[y]>=0)k=id[y];else{k=cy.size();cy.push_back({});U z=y;do{cy[k].push_back(z);z=f[z];}while(z!=y);}for(U z:p)id[z]=k;}
 int m=cy.size();vector<set<int>>g(m);for(int k=0;k<m;k++)for(U x:cy[k])for(int j=0;j<n;j++){int t=id[x^(1u<<j)];if(t!=k)g[k].insert(t);}
 int tight=0,T=0;vector<char>isT(m,0);int nt=0;
 for(int k=0;k<m;k++){U w=W(cy[k][0]);for(U x:cy[k])if(W(x)!=w)bad("const walls",x); if(k==id[0])continue;
  vector<int>L;for(int i=0;i<n;i++)if(w>>i&1){int d=1;while(!(w>>((i+d)%n)&1))d++;L.push_back(d-2);}
  int mx=0,non1=0;for(int l:L){mx=max(mx,l);non1+=l!=1;}
  if(w&&mx<=3){tight++;if(non1<=1){isT[k]=1;T++;}} else {nt++;bool found=0;
   for(U x:cy[k]){ // the two flips of the proof
     for(int i=0;i<n;i++){ if(!b(x,i-1)&&b(x,i)&&b(x,i+1)&&b(x,i+2)){U y=x^(1u<<((i+2)%n));U a=W(y);if((w&~a)||a==w)bad("L2 i",x);found=1;}
      if(!b(x,i-1)&&b(x,i)&&!b(x,i+1)){ if(!b(x,i+2)){U a=W(x^(1u<<((i+1)%n)));if((w&~a)||a==w)bad("L2 ii",x);found=1;} if(!b(x,i-2)){U a=W(x^(1u<<((i-1+n)%n)));if((w&~a)||a==w)bad("L2 ii'",x);found=1;}}}}
   if(!found)bad("L2 none",cy[k][0]);}}
 // reach
 auto reach=[&](int s,vector<vector<int>>&G){vector<char>r(m,0);vector<int>q{s};r[s]=1;while(q.size()){int k=q.back();q.pop_back();for(int t:G[k])if(!r[t]){r[t]=1;q.push_back(t);}}return r;};
 vector<vector<int>>A(m),B(m);for(int k=0;k<m;k++)for(int t:g[k]){A[k].push_back(t);B[t].push_back(k);}
 // closed classes via repeated: find by reach sets
 vector<int>comp(m,-1);int closed=0;int codes=0,Ks=0,uni=0;bool Tin=true;vector<char>dead(m,0);
 for(int k=0;k<m;k++)if(!dead[k]){auto r=reach(k,A);auto h=reach(k,B);bool cl=true;for(int t=0;t<m;t++)if(r[t]&&!h[t])cl=false; 
   if(cl){closed++;codes=0;Ks=0;uni=r[id[0]];Tin=true;for(int t=0;t<m;t++){if(r[t]){Ks++;for(U x:cy[t])for(int i=0;i<n;i++)codes|=1<<(4*b(x,i-1)+2*b(x,i)+b(x,i+1));} if(isT[t]&&!r[t])Tin=false;} for(int t=0;t<m;t++)if(h[t])dead[t]=1;} else dead[k]=1;}
 printf("n=%d cycles=%d nontight=%d tight=%d T=%d closed=%d |K|=%d codes=%d T_in_K=%d uniform_in_K=%d uniform_outdeg=%d\n",n,m,nt,tight,T,closed,Ks,codes,Tin,uni,(int)g[id[0]].size());fflush(stdout);}}
