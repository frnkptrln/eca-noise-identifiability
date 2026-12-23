// Independent test of Subsection 5.1 + Appendix B part 1 (rule 26, even n). usage: t n
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t u; int n; u N,MASK;
#define B(x,i) (((x)>>(((i)%n+n)%n))&1u)
static inline u L1(u x){return ((x<<1)|(x>>(n-1)))&MASK;} // sigma: (sx)_i=x_{i-1}
static inline u R1(u x){return ((x>>1)|(x<<(n-1)))&MASK;}
static inline u F(u x){u a=L1(x),b=x,c=R1(x);return ((~a&~b&c)|(~a&b&c)|(a&~b&~c)|(a&b&c))&MASK;}
static inline u has(u x,int v){u a=L1(x),c=R1(x);u r=MASK;r&=(v&4)?a:~a;r&=(v&2)?x:~x;r&=(v&1)?c:~c;return r&MASK;}
static int codes(u x){int s=0;for(int v=0;v<8;v++)if(has(x,v))s|=1<<v;return s;}
int ones(u x,int*p){int k=0;for(int i=0;i<n;i++)if(x>>i&1)p[k++]=i;return k;}
int chi(u x){int p[32],k=ones(x,p),c=0;if(k<2)return 0;for(int i=0;i<k;i++)c+=(p[i]^p[(i+1)%k])&1;return c;}
// sources (first one of each group) ; returns count
int src(u x,int*s){int p[32],k=ones(x,p),c=0;if(k<2)return 0;for(int i=0;i<k;i++)if((p[i]^p[(i+k-1)%k])&1)s[c++]=p[i];return c;}
int dom(u x){int s[32],c=src(x,s);if(!c)return 0;for(int i=0;i<c;i++){int d=((s[(i+1)%c]-s[i])%n+n)%n;if(d<3)return 0;}return 1;}
int singleton(u x){int p[32],k=ones(x,p);if(k<2)return -1;for(int i=0;i<k;i++)if(((p[i]^p[(i+k-1)%k])&1)&&((p[i]^p[(i+1)%k])&1))return p[i];return -1;}
long bad[40];const char*nm[40];
#define CK(i,name,c) do{nm[i]=name;if(!(c)){if(!bad[i])printf("  FAIL %s state %x\n",name,x);bad[i]++;}}while(0)
u*fin;uint8_t*per; int*cyc; // cyc: cycle index of end cycle
int m; u*rep; int*ccode,*cchi; uint8_t*ctype;
typedef struct{int a,b;}E; E*e;size_t ne,ce;
int cmp(const void*x,const void*y){const E*a=x,*b=y;if(a->a!=b->a)return a->a<b->a?-1:1;return a->b<b->b?-1:a->b>b->b;}
void add(int a,int b){if(a==b)return;if(ne==ce){qsort(e,ne,sizeof(E),cmp);size_t k=0;for(size_t i=0;i<ne;i++)if(!k||cmp(&e[i],&e[k-1]))e[k++]=e[i];ne=k;if(ne>ce/2){ce*=2;e=realloc(e,ce*sizeof(E));}}e[ne].a=a;e[ne++].b=b;}
int main(int ac,char**av){n=atoi(av[1]);N=1u<<n;MASK=N-1;int pow2=!(n&(n-1));u EV=0x55555555u&MASK,OD=0xAAAAAAAAu&MASK;
 cyc=malloc(4ul*N);per=calloc(N,1);memset(cyc,255,4ul*N);
 u*st=malloc(4ul*N);m=0;rep=malloc(4ul*N);
 for(u x=0;x<N;x++)if(cyc[x]==-1){size_t k=0;u y=x;while(cyc[y]==-1){cyc[y]=-2;st[k++]=y;y=F(y);}int c;if(cyc[y]==-2){c=m;rep[m++]=y;u z=y;do{per[z]=1;z=F(z);}while(z!=y);}else c=cyc[y];while(k)cyc[st[--k]]=c;}
 free(st);
 ccode=calloc(m,4);cchi=malloc(4*m);ctype=calloc(m,1);
 // lemma tests on all states
 for(u x=0;x<N;x++){u Ux=L1(F(x));int c=chi(x);
  for(int j=0;j<n;j++){u v=B(x,j)^(B(x,j-2)&(1^(B(x,j-1)&(1^B(x,j)))));CK(0,"frame formula",B(Ux,j)==v);}
  CK(1,"chi(Fx)<=chi(x)",chi(F(x))<=c);CK(2,"chi even; 0 iff E|O",!(c&1)&&((c==0)==(!(x&EV)||!(x&OD))));
  for(int j=0;j<n;j++){int d=chi(x^(1u<<j))-c;CK(3,"flip chi",d==0||d==2||d==-2);if(x>>j&1)CK(4,"delete chi",d<=0);}
  int isM=(x&EV)&&(x&OD),D=dom(x);
  if(isM){int bp=0;for(int j=0;j<n;j++)if(B(x,j)&&B(x,j+1)){int r=1;while(!B(x,j-r))r++;if(r&1)bp=1;}CK(5,"domain (a)",D==!bp);
   if(!D){int s=singleton(x);CK(6,"singleton (a)",s>=0);u y=x;int ok=0;for(int t=0;t<=n/2-1;t++){if(has(y,7)){ok=1;break;}y=F(y);}CK(7,"ancestors last sentence",ok);}
   int s=singleton(x);if(s>=0)CK(8,"singleton (b)",chi(x^(1u<<s))==c-2);}
  // ancestors, exact first sentence
  for(int j=0;j<n;j++)if(B(x,j)&&B(x,j+1)){int r=1;while(!B(x,j-r))r++;if(r&1){u y=x;for(int t=0;t<(r-1)/2;t++)y=L1(F(y));CK(9,"ancestors first sentence",B(y,j-1)&&B(y,j)&&B(y,j+1));}}
  if(D){int s[32],t[32],a=src(x,s),b=src(Ux,t);CK(10,"domain (b) sources",dom(Ux)&&a==b&&!memcmp(s,t,4*a));
   u ex=0;for(int i=0;i<a;i++){int d=((s[(i+1)%a]-s[i])%n+n)%n;ex|=1u<<s[i];for(int k=1;k<=(d-1)/2;k++){if(B(x,s[i]+2*k)^B(x,s[i]+2*k-2))ex|=1u<<((s[i]+2*k)%n);
      u y=x^(1u<<((s[i]+2*k)%n));int w[32];CK(11,"domain (c) free flip",dom(y)&&src(y,w)==a&&!memcmp(s,w,4*a));}}
   CK(12,"domain (b) values",ex==Ux);CK(13,"domain (c) periodic, no 111",per[x]&&!has(x,7)&&dom(F(x)));}
  if(!isM){CK(14,"parity: rule 90",F(x)==(L1(x)^R1(x)));CK(15,"parity: classes",(x&OD)?!(F(x)&OD):!(F(x)&EV));if(pow2){u y=x;for(int t=0;t<n/2;t++)y=F(y);CK(16,"parity: nilpotent",y==0);}}
  if(per[x]){int c1=cyc[x];ccode[c1]|=codes(x);cchi[c1]=c;ctype[c1]|=D?2:(c==0?1:4);}
 }
 long cnt[8]={0},w7=0;
 {u x=0;for(int c=0;c<m;c++){x=rep[c];int t=ctype[c];CK(17,"kinds trichotomy",(t==1&&!(ccode[c]>>7))||(t==2&&!(ccode[c]>>7))||((t&4)&&(ccode[c]>>7)));
   CK(17,"kinds trichotomy",t==1||t==2||t==4);cnt[t]++;w7+=ccode[c]>>7;
   if(t==2)CK(18,"codes of domain cycles",ccode[c]==0x7e||ccode[c]==0x7f);
   if(pow2&&x)CK(19,"011,110 on each nonzero cycle, n=2^k",(ccode[c]&0x48)==0x48);}}
 // carrier words
 {long cw=0;for(u x=0;x<N;x++){int o=-1;for(int s=0;s<n&&o<0;s++)if(B(x,s)&&!B(x,s-1))o=s;if(o<0)continue;int i=0,ok=1;while(i<n){
   if(i+5<=n&&B(x,o+i)&&B(x,o+i+1)&&B(x,o+i+2)&&!B(x,o+i+3)&&!B(x,o+i+4))i+=5;else if(i+3<=n&&B(x,o+i)&&!B(x,o+i+1)&&!B(x,o+i+2))i+=3;else{ok=0;break;}}
   if(ok){cw++;CK(20,"carrier F^2=sigma",F(F(x))==L1(x)&&per[x]);}}printf("n=%d block words %ld\n",n,cw);}
 // one-flip graph
 ce=1<<22;e=malloc(ce*sizeof(E));for(u x=0;x<N;x++)if(per[x])for(int j=0;j<n;j++)add(cyc[x],cyc[x^(1u<<j)]);
 qsort(e,ne,sizeof(E),cmp);{size_t k=0;for(size_t i=0;i<ne;i++)if(!k||cmp(&e[i],&e[k-1]))e[k++]=e[i];ne=k;}
 // set reachable from {0} and set that reaches {0}
 int z=cyc[0];uint8_t*f=calloc(m,1),*g=calloc(m,1);f[z]=g[z]=1;int ch=1;while(ch){ch=0;for(size_t i=0;i<ne;i++){if(f[e[i].a]&&!f[e[i].b])f[e[i].b]=1,ch=1;if(g[e[i].b]&&!g[e[i].a])g[e[i].a]=1,ch=1;}}
 long nf=0,ng=0,f7=0;int un=0,tm=0;for(int c=0;c<m;c++){nf+=f[c];ng+=g[c];if(f[c]){un|=ccode[c];f7+=ccode[c]>>7;}else tm|=ctype[c];}
 // all reach {0} => unique closed class = set reachable from {0}
 printf("m=%d (E|O %ld, domain %ld, with111 %ld=%ld) edges=%zu reach0=%ld fromzero=%ld with111 in it=%ld codes=%02x types outside=%d\n",m,cnt[1],cnt[2],cnt[4],w7,ne,ng,nf,f7,un,tm);
 int inR=1;for(int c=0;c<m;c++)if((ctype[c]&3)&&!f[c])inR=0;printf("every cycle reaches {0}: %d; K contains all cycles without 111: %d; kstar(non-pow2)=%s\n",ng==m,inR,pow2?"-":(un==255?"0":"1 or more"));
 if(pow2){ // V({0},C)=2: resistance-2 paths : 0->..e_j evolution, one more flip, or both at once
  uint8_t*h=calloc(m,1);for(int i=0;i<n;i++){u y=1u<<i;for(int t=0;t<=n;t++){for(int j=0;j<n;j++)h[cyc[y^(1u<<j)]]=1;y=F(y);}}
  h[z]=0;long n1=0,n17=0;for(int c=0;c<m;c++){n1+=h[c];n17+=h[c]&&(ccode[c]>>7);}ch=1;while(ch){ch=0;for(size_t i=0;i<ne;i++)if(h[e[i].a]&&!h[e[i].b])h[e[i].b]=1,ch=1;}
  long r=0,r7=0,dn=0;for(int c=0;c<m;c++){r+=h[c];r7+=h[c]&&(ccode[c]>>7);dn+=(ctype[c]==2)&&!h[c];}
  printf("n=2^k: V=2 cycles %ld (with 111: %ld); gamma=m: %ld, with 111: %ld of %ld; domain cycles not gamma=m: %ld; k111=%d\n",n1,n17,r,r7,w7,dn,r7?1:2);}
 long tot=0;for(int i=0;i<21;i++){tot+=bad[i];}printf("n=%d lemma tests failed: %ld\n",n,tot);}
