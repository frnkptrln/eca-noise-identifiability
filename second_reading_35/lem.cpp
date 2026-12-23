// own check of every lemma of PROOF_35.md, all states, ring n (written without use of the author's code)
#include <bits/stdc++.h>
using namespace std; typedef vector<int> V; typedef unsigned U;
int n; U N;
int b(U x,int i){i=((i%n)+n)%n;return x>>i&1;}
U F(U x){U y=0;for(int i=0;i<n;i++)if((35>>(4*b(x,i-1)+2*b(x,i)+b(x,i+1)))&1)y|=1u<<i;return y;}
U rot(U x,int k){k=((k%n)+n)%n;U y=0;for(int i=0;i<n;i++)if(b(x,i-k))y|=1u<<i;return y;}
struct R{V s,p,q;};
R runs(U x,int first=-1){R r;int a=-1;if(first>=0)a=first;else for(int i=0;i<n;i++)if(b(x,i)&&!b(x,i-1)){a=i;break;}
 if(a<0)return r; int i=a;do{int p=0,q=0;r.s.push_back(i%n);while(b(x,i)){p++;i++;}while(!b(x,i)){q++;i++;}r.p.push_back(p);r.q.push_back(q);}while(i<a+n);return r;}
bool has(U x,int v){for(int i=0;i<n;i++)if(4*b(x,i-1)+2*b(x,i)+b(x,i+1)==v)return 1;return 0;}
map<string,long> cnt,bad; void ck(const char*k,bool ok){cnt[k]++;if(!ok)bad[k]++;}
int main(int c,char**a){int A=atoi(a[1]),B=atoi(a[2]);
for(n=A;n<=B;n++){cnt.clear();bad.clear();N=1u<<n;U one=N-1;vector<U>f(N);vector<int>cyc(N,-1),st(N,0);
 for(U x=0;x<N;x++)f[x]=F(x);
 int m=0;vector<vector<U>>C;
 for(U x=0;x<N;x++){vector<U>p;U y=x;while(!st[y]){st[y]=1;p.push_back(y);y=f[y];}
  if(st[y]==1){vector<U>z;U w=y;do{z.push_back(w);cyc[w]=m;w=f[w];}while(w!=y);C.push_back(z);m++;for(U u:p)if(cyc[u]<0)cyc[u]=-2-cyc[y];}
  else {int e=cyc[y]>=0?cyc[y]:-2-cyc[y];for(U u:p)cyc[u]=-2-e;} for(U u:p)st[u]=2;}
 auto per=[&](U x){return cyc[x]>=0;};auto en=[&](U x){return cyc[x]>=0?cyc[x]:-2-cyc[x];};
 auto kap=[&](U x){return (int)runs(x).s.size();};
 vector<int>k(N),kc(m);vector<char>S(N),W(N);
 for(U x=0;x<N;x++){R r=runs(x);k[x]=r.s.size();bool nc=x&&x!=one;S[x]=nc&&!has(x,5);bool w=1;for(int i=0;i<n;i++){if(b(x,i)&&b(x,i+1))w=0;if(!b(x,i)&&!b(x,i+1)&&!b(x,i+2))w=0;}W[x]=w;
  if(nc){int K=k[x];R g=runs(f[x],(r.s[0]+r.p[0]+(r.q[0]>=2))%n);bool ok=(int)g.s.size()==K;
   for(int i=0;i<K&&ok;i++){int j=(i+1)%K;ok=g.s[i]==(r.s[i]+r.p[i]+(r.q[i]>=2))%n&&g.p[i]==max(r.q[i]-1,1)&&g.q[i]==r.p[j]+(r.q[j]>=2);}ck("L1 run map with positions",ok);
   int cx=0,c11=0,cf=0;bool eq=1;for(int i=0;i<K;i++){cx+=r.q[i]==1;c11+=r.q[i]==1&&r.p[i]==1;if(r.q[i]==1&&r.p[i]!=1)eq=0;}for(int i=0;i<n;i++)cf+=b(f[x],i-1)&&!b(f[x],i)&&b(f[x],i+1);
   ck("L4",cf==c11&&cf<=cx&&(cf==cx)==eq);
   if(W[x])ck("L6b",cx==3*K-n&&2*K<=n&&n<=3*K);}
  if(S[x]){ck("L6a",3*k[x]<=n&&((3*k[x]==n)==(bool)W[x]));}
  if(W[x])ck("L3",f[x]==rot(x,-1));}
 for(U x=0;x<N;x++){if(S[x])ck("L2",f[f[x]]==rot(x,1)&&(bool)S[f[x]]);ck("L5",per(x)==(x==0||x==one||S[x]||W[x]));if(per(x))ck("L6c",has(x,5)==(3*k[x]>n));
  U y=C[en(x)][0];bool ok=k[y]==k[x];if(k[x]==0)ok=ok&&(y==0||y==one);else for(U z:C[en(x)])ok=ok&&(3*k[x]<=n?S[z]:W[z]);ck("L6d",ok);
  for(int j=0;j<n;j++){int l=b(x,j-1),mm=b(x,j),r=b(x,j+1);ck("L7",k[x^(1u<<j)]-k[x]==(l!=r?0:(l==mm?1:-1)));}}
 vector<set<int>>G(m);for(int i=0;i<m;i++){kc[i]=k[C[i][0]];for(U x:C[i])for(int j=0;j<n;j++){int e=en(x^(1u<<j));if(e!=i)G[i].insert(e);}}
 auto reach=[&](int s,int lev){vector<char>v(m,0);V q{s};v[s]=1;while(q.size()){int u=q.back();q.pop_back();for(int w:G[u])if(!v[w]&&(lev<0||kc[w]==lev)){v[w]=1;q.push_back(w);}}return v;};
 int top=(n+2)/3;auto K0=reach(en(0),-1);
 for(int i=0;i<m;i++){auto v=reach(i,-1);bool d=kc[i]==0,u=0;for(int j=0;j<m;j++)if(v[j]&&kc[j]==kc[i]-1)d=1;ck("L8 down",d&&v[en(0)]);
  if(3*kc[i]<n){for(int j:G[i])u|=kc[j]==kc[i]+1;ck("L9 up",u);}
  auto w=reach(i,kc[i]);bool o=1;for(int j=0;j<m;j++)if(kc[j]==kc[i]&&!w[j])o=0;ck("L10/L12 level connected",o);
  ck("Thm3 K=L",(bool)K0[i]==(kc[i]<=top));}
 for(U x=0;x<N;x++){if(S[x]){ // L10: the written path, literally
   R r=runs(x);int s0=r.s[0],K=k[x];U y=x;auto step=[&](int cell){U z=y^(1u<<(cell%n));bool ok=S[z]&&k[z]==K&&per(z)&&(cyc[z]==cyc[y]||(G[cyc[y]].count(cyc[z])&&G[cyc[z]].count(cyc[y])));ck("L10 moves",ok);y=z;};
   for(int i=0;i<K;i++){for(;;){R g=runs(y,s0);if(g.p[i]==1)break;step(g.s[i]+g.p[i]-1);}if(i<K-1)for(;;){R g=runs(y,s0);if(g.q[i]==2)break;step(g.s[i]+g.p[i]+g.q[i]-1);}}
   R g=runs(y,s0);bool ok=1;for(int i=0;i<K;i++)ok=ok&&g.p[i]==1&&g.q[i]==(i<K-1?2:2+n-3*K);ck("L10 normal form at s_1",ok);}
  if(W[x]&&3*k[x]>n){R r=runs(x);int K=k[x];for(int i=0;i<K;i++)if(r.q[i]==2){int t=0;while(r.q[(i+1+t)%K]==2)t++;int j=(i+1+t)%K;U y=x^(1u<<((r.s[(i+1)%K]+n-1)%n));
    for(int h=0;h<2*t+1;h++){ck("L11 not in W before step 2t+1",!W[y]);y=f[y];}
    U z=0;int pos=0;for(int l=0;l<K;l++){z|=1u<<pos;pos+=1+(l==i?1:l==j?2:r.q[l]);}
    bool ok=pos==n&&W[y];bool ro=0;for(int h=0;h<n;h++)ro|=rot(z,h)==y;ck("L11 hop, at time 2t+1",ok&&ro);
   }}}
 int codes=0,out=0;for(int i=0;i<m;i++){if(K0[i])for(U x:C[i])for(int v=0;v<8;v++)if(has(x,v))codes|=1<<v;if(!K0[i])out++;}
 printf("n=%2d m=%d outside K=%d codes on K=%02x",n,m,out,codes);bool all=1;for(auto&p:cnt){if(bad[p.first])all=0;}
 int exp=n==3?(0xff&~(1<<3|1<<5|1<<6)):n%3?0xff:0xff&~(1<<5);printf(" codes %s | %s\n",codes==exp?"as in Thm 4":"DIFFER",all?"no failure":"FAILURE");
 for(auto&p:cnt)printf("    %-34s cases=%ld bad=%ld\n",p.first.c_str(),p.second,bad[p.first]);}
}
