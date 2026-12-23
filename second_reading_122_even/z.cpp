// own backward search of the basin of 0, rule 122, with exact pruning; usage: z n parts part nofilter
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <vector>
#include <array>
typedef unsigned __int128 W; typedef uint64_t u;
int n; W M, C0, C1; u cls=0, hits=0, pt=0, tests=0, d2=0; W states=0; int parts=1, part=0, nof=0; std::vector<int> dv;
static inline W L(W x){return ((x<<1)|(x>>(n-1)))&M;} static inline W R(W x){return ((x>>1)|(x<<(n-1)))&M;}
static inline W rot(W x,int a){return ((x<<a)|(x>>(n-a)))&M;}
static inline W F(W x){W l=L(x),r=R(x); return (~x&(l|r))|(x&(l^r));}  // f(a,0,c)=a|c, f(a,1,c)=a^c
static inline int f(int a,int b,int c){return b? a^c : a|c;}
static bool per(W x){ // Floyd: meeting point then follow cycle looking for x
  W a=F(x),b=F(a); while(a!=b){ if(a==x) return true; a=F(a); b=F(F(b)); }
  W z=a; do{ if(z==x) return true; z=F(z);}while(z!=a); return false; }
static void test(W b,int j){ W x=b^((W)1<<j); tests++; if(x==0||x==C0||x==C1) return; if(!nof && (~L(x)&x&~R(x))) return; pt++;
  if(per(x)){ if(!hits) printf("hit b=%016llx%016llx j=%d\n",(u)(b>>64),(u)b,j); hits++; } }
static void visit(W y,int depth);
struct Fr{ uint8_t ok[128][4]; };
static void gen(W y,int p,const Fr&fr,int s0,W x,int pos,int st,int depth){ // cells 0..pos-1 set, st=(x[pos-2],x[pos-1])
  if(pos==n){ if(x==0) return; if(p<n){ W z=x; for(int a=p;a<n;a+=p){ z=rot(z,p); if(z<x) return; } }
    if(depth==1){ if((int)(d2++%parts)!=part) return; }
    visit(x,depth+1); return; }
  int a=st>>1,b=st&1,t=(int)((y>>(pos-1))&1);
  for(int c=0;c<2;c++) if(f(a,b,c)==t && fr.ok[pos+1][2*b+c]) gen(y,p,fr,s0,x|((W)c<<pos),pos+1,2*b+c,depth);
}
static void visit(W y,int depth){
  int p=n; for(int d:dv) if(rot(y,d)==y){p=d;break;}
  if(!(depth<2 && part!=0)){ cls++; states+=p;
    W iso=~L(y)&y&~R(y)&M;
    if(iso&&!nof){ int i=(u)iso? __builtin_ctzll((u)iso) : 64+__builtin_ctzll((u)(iso>>64)); test(y,i);test(y,(i+1)%n);test(y,(i+n-1)%n);} else for(int j=0;j<n;j++) test(y,j); }
  for(int s=0;s<4;s++){ int x0=s>>1,x1=s&1; if(f(0,0,0)){} Fr fr;
    for(int q=0;q<4;q++){int a=q>>1,b=q&1; fr.ok[n][q]= f(a,b,x0)==(int)((y>>(n-1))&1) && f(b,x0,x1)==(int)(y&1);}
    for(int k=n-1;k>=2;k--) for(int q=0;q<4;q++){int a=q>>1,b=q&1,t=(int)((y>>(k-1))&1); fr.ok[k][q]=0; for(int c=0;c<2;c++) if(f(a,b,c)==t&&fr.ok[k+1][2*b+c]) fr.ok[k][q]=1;}
    if(fr.ok[2][s]) gen(y,p,fr,s,(W)x0|((W)x1<<1),2,s,depth); }
}
int main(int c,char**v){ n=atoi(v[1]); if(c>3){parts=atoi(v[2]);part=atoi(v[3]);} if(c>4) nof=atoi(v[4]); M=(((W)1)<<n)-1; C0=0; for(int i=0;i<n;i+=2)C0|=(W)1<<i; C1=M^C0;
  for(int d=1;d<n;d++) if(n%d==0) dv.push_back(d);
  visit(0,0); printf("n=%d part %d/%d nofilter=%d classes=%llu states=%llu depth2=%llu tests=%llu pertests=%llu hits=%llu\n",n,part,parts,nof,cls,(u)states,d2,tests,pt,hits); }
