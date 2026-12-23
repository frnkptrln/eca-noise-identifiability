// own check: Lemma 8, Prop 9, Claim A, Cor 10, Prop 11, Thm 12, codes, on all states of small rings
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <algorithm>
#include <map>
using namespace std; typedef vector<int> V;
int f(int R,unsigned x,int n){unsigned y=0;for(int i=0;i<n;i++){int a=x>>((i+n-1)%n)&1,b=x>>i&1,c=x>>((i+1)%n)&1;y|=(unsigned)(R>>(4*a+2*b+c)&1)<<i;}return y;}
V gaps(unsigned x,int n,V*pos=0){V p;for(int i=0;i<n;i++)if(x>>i&1)p.push_back(i);V g;for(size_t i=0;i<p.size();i++){int d=i+1<p.size()?p[i+1]-p[i]:p[0]+n-p[i];g.push_back(d-1);}if(pos)*pos=p;return g;}
int kap(const V&g){int k=0;for(int a:g)k+=a%2==0;return k;}
V canon(V g){V b=g;for(size_t i=0;i<g.size();i++){rotate(g.begin(),g.begin()+1,g.end());b=min(b,g);}return b;}
V phi(V g){for(int&a:g)if(a%2==0)a++;return g;}
unsigned st(const V&g){unsigned x=0;int p=0;for(int a:g){x|=1u<<p;p+=a+1;}return x;}
bool has(unsigned x,int n){for(int i=0;i<n;i++)if((x>>i&1)&&(x>>((i+1)%n)&1)&&(x>>((i+2)%n)&1))return 1;return 0;}
int main(int c,char**v){int n0=atoi(v[1]),n1=atoi(v[2]),deep=atoi(v[3]);
for(int n=n0;n<=n1;n++){unsigned S=1u<<n;long l8=0,p9=0,ca=0,bad=0,alt=0;
 // local statements, rule 18
 if(n<=deep)for(unsigned x=1;x<S;x++){V p;V g=gaps(x,n,&p);int k=kap(g);unsigned y=f(18,x,n);V h=gaps(y,n);int kk=kap(h);l8++;
  int r=g.size();bool lng=false;for(int a:g)lng|=a>=2;
  if(!lng){if(y)bad++;}else{ // predicted gap word
   int s=0;while(g[s]<2)s++;V w;int nb=0;bool ok1=true;for(int i=0;i<r;){int q=g[(s+i)%r];w.push_back(q-2);nb+=q%2==0;i++;int a=0,b=0;while(i<r&&g[(s+i)%r]<2){if(g[(s+i)%r])b++;else a++;i++;}w.push_back(1+a+2*b);nb+=a&1;if(a>1)ok1=false;}
   if(canon(w)!=canon(h)||nb!=kk||kk>k||((k-kk)&1)||((kk==k)!=ok1))bad++;}
  if(kk==k){p9++;int N=n+k;unsigned u=st(phi(g));unsigned G=f(90,u,N);V a=canon(gaps(G,N)),b=canon(phi(h));if(a!=b)bad++;}
  if(!has(x,n)){ if(f(146,x,n)!=(int)y)bad++;
   if(k>=1){int N=n+k;V ph=phi(g);unsigned u=st(ph);int pu=0; // one i of u at pu corresponds to p[i]
    for(int j=0;j<N;j+=2){ca++;unsigned ue=u^(1u<<j);V t=canon(gaps(ue,N));
     // construction of the text
     unsigned z;int i=-1,q=0;for(int s2=0,s3=0;s2<r;s2++){if(s3<=j){i=s2;q=s3;}s3+=ph[s2]+1;}
     int o=j-q;if(o==0)z=x^(1u<<p[i]);else{z=x^(1u<<((p[i]+o)%n));if(has(z,n)){alt++;z=x^(1u<<p[(i+1)%r]);if(kap(gaps(z,n))!=k-2)bad++;}}
     V gz=gaps(z,n);int kz=kap(gz);if(has(z,n))bad++;if(!(kz<k||(kz==k&&canon(phi(gz))==t)))bad++;}
   }}
 }
 printf("n=%d lemma8 %ld prop9 %ld claimA(j) %ld swap %ld bad %ld\n",n,l8,p9,ca,alt,bad);
 for(int R:{18,146}){vector<unsigned>F(S);for(unsigned x=0;x<S;x++)F[x]=f(R,x,n);vector<int>cy(S,-1);vector<vector<unsigned>>C;vector<char>per(S,0);
  vector<unsigned>path;for(unsigned x=0;x<S;x++){if(cy[x]!=-1)continue;path.clear();unsigned y=x;while(cy[y]==-1){cy[y]=-2;path.push_back(y);y=F[y];}int id;if(cy[y]==-2){id=C.size();C.push_back({});unsigned w=y;do{C[id].push_back(w);per[w]=1;w=F[w];}while(w!=y);}else id=cy[y];for(unsigned w:path)cy[w]=id;}
  int m=C.size();vector<vector<int>>out(m),in(m);long b2=0;
  for(int i=0;i<m;i++){for(unsigned y:C[i])for(int j=0;j<n;j++)out[i].push_back(cy[y^(1u<<j)]);sort(out[i].begin(),out[i].end());out[i].erase(unique(out[i].begin(),out[i].end()),out[i].end());for(int d:out[i])if(d!=i)in[d].push_back(i);
   // kink constancy and power of two exclusion
   int k0=-1;for(unsigned y:C[i])if(y!=S-1){int k=kap(gaps(y,n));if(k0<0)k0=k;if(k!=k0||has(y,n))b2++;}else if(R==18)b2++;
   if(C[i][0]!=0&&k0>=0&&((n+k0)&(n+k0-1))==0)b2++;}
  auto reach=[&](vector<vector<int>>&E){vector<char>s(m,0);vector<int>q{cy[0]};s[cy[0]]=1;for(size_t h=0;h<q.size();h++)for(int d:E[q[h]])if(!s[d]){s[d]=1;q.push_back(d);}return s;};
  auto to=reach(in),fr=reach(out);int nt=0,nf=0,cod=0,par=0,pin=0;unsigned ev=0;for(int i=0;i<n;i+=2)ev|=1u<<i;
  for(int i=0;i<m;i++){nt+=to[i];nf+=fr[i];bool op=n%2==0&&(!(C[i][0]&ev)||!(C[i][0]&~ev));par+=op;pin+=op&&fr[i];if(fr[i])for(unsigned y:C[i])for(int j=0;j<n;j++)cod|=1<<(4*(y>>((j+n-1)%n)&1)+2*(y>>j&1)+(y>>((j+1)%n)&1));}
  printf("  R%d cycles %d with path to 0: %d, reached from 0: %d (on one parity %d, reached %d) codes ",R,m,nt,nf,par,pin);for(int k=0;k<8;k++)if(cod>>k&1)printf("%d",k);printf(" bad %ld\n",b2);}
 fflush(stdout);}
}
