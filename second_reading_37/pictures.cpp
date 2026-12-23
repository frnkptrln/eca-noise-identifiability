// Own check of Lemmas 2,3,4 of PROOF_37.md on ALL admissible pictures (not only those reached from plain ones), P_0 = 0.
#include <bits/stdc++.h>
using namespace std; typedef unsigned u;
int n; u M; 
inline int bit(u x,int i){i%=n;if(i<0)i+=n;return x>>i&1;}
u F(u x){u y=0;for(int i=0;i<n;i++){int c=4*bit(x,i-1)+2*bit(x,i)+bit(x,i+1);if(37>>c&1)y|=1u<<i;}return y;}
bool quiet(u x){if(x==0||x==M)return true;int s=0;while(bit(x,s)==bit(x,s-1))s++;for(int i=0;i<n;){int j=i;while(j<n&&bit(x,s+j)==bit(x,s+i))j++;if(j-i<(bit(x,s+i)?2:4))return false;i=j;}return true;}
// interval: role O => t='O'; Z types e,B,L,R
struct Pic{vector<int>P;vector<char>t;}; // P_0..P_{N-1}; P_N=P_0+n
bool state(const Pic&p,u&x){int N=p.P.size();vector<int>c(n,-1);for(int k=0;k<N;k++){int a=p.P[k],b=k+1<N?p.P[k+1]:p.P[0]+n;char t=p.t[k];
 auto put=[&](int i,int v){i=((i%n)+n)%n;if(c[i]!=-1)return false;c[i]=v;return true;};
 if(t=='O'){for(int i=a+1;i<b;i++)if(!put(i,1))return false;}
 else for(int i=a;i<=b;i++){int v=0;if(t=='B')v=(i==a+1);if(t=='L')v=(i==b);if(t=='R')v=(i==a);if(!put(i,v))return false;}}
 x=0;for(int i=0;i<n;i++){if(c[i]<0)return false;x|=(u)c[i]<<i;}return true;}
long bad=0,cnt=0,l3=0,l4=0;
vector<u>nx;vector<int>endc;vector<char>qc;vector<int>NC;vector<int>curMin;
void fail(const char*s,const Pic&p){if(bad++<20){printf("FAIL %s n=%d:",s,n);for(size_t k=0;k<p.P.size();k++)printf(" %d%c",p.P[k],p.t[k]);puts("");}}
// one step by the text; returns removed count, new pic
bool step(const Pic&p,u x,Pic&q,int&removed){int N=p.P.size();u y=nx[x];auto d=[&](int k){k=(k%N+N)%N;return (k+1<N?p.P[k+1]:p.P[0]+n)-p.P[k];};
 vector<int>mv(N,0);for(int k=0;k<N;k++)if(p.t[k]!='O'){char t=p.t[k];int dk=d(k);bool L=d(k-1)>1,R=d(k+1)>1;
  if(L&&(t=='B'||t=='L'||(t=='e'&&dk==0)))mv[k]--;if(R&&(t=='B'||t=='R'||(t=='e'&&dk==0)))mv[(k+1)%N]++;}
 for(int k=0;k<N;k++){if(abs(mv[k])>1)return false;if(mv[k]==-1&&d(k)>2)return false;if(mv[(k+1)%N]==1&&d(k)>2)return false;}
 vector<int>Q(N);for(int k=0;k<N;k++)Q[k]=p.P[k]+mv[k];auto Qn=[&](int k){return k<N?Q[k]:Q[k-N]+n;};
 vector<char>t(N);vector<char>rem(N,0);removed=0;
 for(int k=0;k<N;k++){int a=Q[k],b=Qn(k+1);if(b<a)return false;if(p.t[k]!='O'){t[k]='O';if(b-a<1)return false;for(int i=a+1;i<b;i++)if(!bit(y,i))return false;}
  else{string s;for(int i=a;i<=b;i++)s+=char('0'+bit(y,i));if(s.find('0')==string::npos){if(s.size()>2)return false;rem[k]=rem[(k+1)%N]=1;removed+=2;}
   else if(s.find('1')==string::npos){t[k]='e';if(b==a)return false;}else if(s=="010")t[k]='B';else if(s=="01")t[k]='L';else if(s=="10")t[k]='R';else return false;}}
 q.P.clear();q.t.clear();
 for(int k=0;k<N;k++)if(!rem[k]){q.P.push_back(Q[k]);q.t.push_back(t[k]);} // interval right of kept ball k: if followed by removed pair it is O and merged
 // a kept ball followed by removed ones must begin an O-interval
 for(int k=0;k<N;k++)if(!rem[k]&&rem[(k+1)%N]&&t[k]!='O')return false;
 return true;}
void visit(Pic&p){int N=p.P.size();auto d=[&](int k){k=(k%N+N)%N;return (k+1<N?p.P[k+1]:p.P[0]+n)-p.P[k];};
 for(int k=0;k<N;k++)if(p.t[k]=='e'&&d(k)==0&&(d(k-1)==1||d(k+1)==1))return;
 u x;cnt++;if(!state(p,x)){fail("cells",p);return;}
 for(int r=0;r<n;r++){int c=endc[((x<<r)|(r?x>>(n-r):0))&M];if(N<NC[c])NC[c]=N;}
 Pic q;int rem;if(!step(p,x,q,rem)){fail("step",p);return;}
 if(q.P.empty()){if(nx[x]!=M)fail("empty",p);}else{u y;if(!state(q,y)||y!=nx[x])fail("image",p);if((int)q.P.size()!=N-rem)fail("num",p);}
 if(n>3*N){l3++;if(!qc[endc[x]])fail("lemma3",p);}}
void rec(Pic&p,int pos,int role,int first){ // last interval ends at n; N even
 for(int d=(role?0:1);pos+d<=n;d++){p.P.push_back(pos);const char*ty=role?(d==2?"eB":d==1?"eLR":"e"):"O";
  for(const char*c=ty;*c;c++){p.t.push_back(*c);if(pos+d==n&&p.P.size()%2==0)visit(p);
   if(pos+d<=n&&(int)p.P.size()<n+2)rec(p,pos+d,!role,first);p.t.pop_back();}p.P.pop_back();}}
int main(int c,char**v){for(n=3;n<=atoi(v[1]);n++){M=(1u<<n)-1;cnt=l3=0;nx.resize(1u<<n);for(u x=0;x<=M;x++)nx[x]=F(x);
 endc.assign(1u<<n,-1);qc.clear();vector<u>rep;vector<int>&e=endc;
 for(u x=0;x<=M;x++)if(e[x]<0){vector<u>path;u y=x;while(e[y]==-1){e[y]=-2;path.push_back(y);y=nx[y];}int id;if(e[y]==-2){id=qc.size();bool q=true;u z=y;do{q&=quiet(z);z=nx[z];}while(z!=y);bool qq=quiet(y);if(q!=qq)puts("quiet not invariant"),bad++;qc.push_back(q);rep.push_back(y);}else id=e[y];for(u z:path)e[z]=id;}
 NC.assign(qc.size(),1<<20);NC[e[0]]=0;
 Pic p;rec(p,0,0,0);rec(p,0,1,1);
 long nq=0;NC[e[0]]=0;for(size_t C=0;C<qc.size();C++)if(!qc[C]){nq++;bool ok=false;u z=rep[C];do{for(int j=0;j<n&&!ok;j++)ok=NC[e[z^(1u<<j)]]<=NC[C]-2;z=nx[z];}while(z!=rep[C]&&!ok);if(!ok){printf("FAIL lemma4 n=%d\n",n);bad++;}}
 printf("n=%d pictures=%ld with n>3N=%ld cycles=%zu not quiet=%ld fails=%ld\n",n,cnt,l3,qc.size(),nq,bad);fflush(stdout);}}
