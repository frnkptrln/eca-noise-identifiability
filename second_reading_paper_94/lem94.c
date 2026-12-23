// Own check of every numbered statement on rule 94 (Subsection 3.3, Appendix A). usage: lem94 n
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned u; static int n; static u M;
static inline int B(u x,int i){i%=n;if(i<0)i+=n;return x>>i&1;}
static inline u L(u x){return ((x<<1)|(x>>(n-1)))&M;}   // bit i <- i-1
static inline u R(u x){return ((x>>1)|(x<<(n-1)))&M;}   // bit i <- i+1
static inline u F(u x){u l=L(x),r=R(x);return ((x&~(l&r))|(~x&(l^r)))&M;}
static inline u Occ(u x){return L(x)&R(x)&~x&M;}
static inline u Fz(u x){u o=Occ(x);return o|L(o)|R(o);}
static u bit(int i){i%=n;if(i<0)i+=n;return 1u<<i;}
static long bad=0; static void FAIL(const char*s,u x,int k){ if(bad++<20)printf("FAIL %s x=%u k=%d\n",s,x,k);}
static int blockword(u x){ // zeros isolated, runs of ones 1..2, some zero
  if(x==M)return 0; for(int i=0;i<n;i++){ if(!B(x,i)&&!B(x,i+1))return 0; if(B(x,i)&&B(x,i+1)&&B(x,i+2))return 0;} return 1;}
static u phi(u w,int l){u r=0;for(int i=0;i<l;i++){int a=i?w>>(i-1)&1:1,b=w>>i&1,c=i<l-1?w>>(i+1)&1:1; int v=(94>>(4*a+2*b+c))&1; r|=(u)v<<i;}return r;}
static u wd(const char*p,int off,int l){u r=0;for(int i=1;i<=l;i++)if(p[(i+off)%6]=='1')r|=1u<<(i-1);return r;}
static u get(u x,int s,int l){u r=0;for(int i=0;i<l;i++)r|=(u)B(x,s+i)<<i;return r;}
static u put(u x,int s,int l,u w){for(int i=0;i<l;i++){x&=~bit(s+i);if(w>>i&1)x|=bit(s+i);}return x;}
static u str(const char*s){u r=0;for(int i=0;s[i];i++)if(s[i]=='1')r|=1u<<i;return r;}
static int *cyc,*plen; static u*rep; static int m;
static int *hd,*to,ne; 
static int *num,*low,*st,*comp,*it,sp,cnt,nc,*cs;
static int cont(int l,u w){ if(l%3==2&&(w==wd("111100",0,l)||w==wd("100111",0,l)))return 1; return l==4&&(w==0||w==9||w==15);}
int main(int c,char**v){ n=atoi(v[1]); M=(1u<<n)-1; u N=1u<<n; int full=c>2?atoi(v[2]):1;
 cyc=malloc(4L*N);memset(cyc,-1,4L*N);plen=calloc(1000000,4);rep=calloc(1000000,4);char*per=calloc(N,1);
 {u*path=malloc(4L*N);for(u s=0;s<N;s++)if(cyc[s]==-1){int k=0;u x=s;while(cyc[x]==-1){cyc[x]=-2;path[k++]=x;x=F(x);}
   int id;if(cyc[x]==-2){id=m;rep[m]=x;u y=x;int q=0;do{per[y]=1;y=F(y);q++;}while(y!=x);plen[m++]=q;}else id=cyc[x];
   for(int i=0;i<k;i++)cyc[path[i]]=id;}free(path);}
 // F against the rule table
 for(u x=0;x<N;x+=(N>4096?N/4096+1:1)){u y=0;for(int i=0;i<n;i++)if(94>>(4*B(x,i-1)+2*B(x,i)+B(x,i+1))&1)y|=bit(i);if(y!=F(x))FAIL("rule",x,0);}
 long nwin=0,nper=0,nblock=0,emptyper=0,nref=0,ncut=0,nswap=0,nmerge=0,nsplit=0;
 for(u x=0;x<N;x++){ u o=Occ(x),z=Fz(x),y=F(x);
  if(o&~Occ(y))FAIL("3.29 occ",x,0); if((x^y)&z)FAIL("3.29 agree",x,0);
  int bw=blockword(x); if(bw!=(z==M))FAIL("block iff",x,0); if(bw&&y!=x)FAIL("block fixed",x,0); nblock+=bw;
  // growth, with the cell j that the proof names, for every unfrozen cell i
  if(n>=5&&z!=M){ if(x==0){for(int j=0;j<n;j++){if(!(Occ(F(F(bit(j))))&bit(j)))FAIL("growth0",x,j);}}
   else for(int i=0;i<n;i++)if(!(z&bit(i))){int a=B(x,i-1),b=B(x,i),d=B(x,i+1),j;
     if(b){ if(a&&d)j=i; else if(!a)j=i-2; else j=i+2;}
     else { if(!a&&d)j=i-1; else if(a&&!d)j=i+1; else if(!a&&!d){int k=1;while(!B(x,i+k))k++;j=i+k-2;} else {FAIL("cases",x,i);continue;}}
     j=((j%n)+n)%n; u w=x^bit(j); if(z&bit(j))FAIL("growth j frozen",x,i); if(o&~Occ(w))FAIL("O2",x,i); if(!(Fz(w)&bit(j))||(z&~Fz(w)))FAIL("growth new",x,i);
     u f2=Fz(F(F(w))); if((z&~f2)||f2==z)FAIL("growth t2",x,i);} }
  if(z&&z!=M){ int allper=1,L0=1; for(int s=0;s<n;s++)if((z&bit(s))&&!(z&bit(s+1))){int l=0;while(!(z&bit(s+1+l)))l++; nwin++;
      if(!B(x,s)||!B(x,s+l+1)||l>n-3)FAIL("window nbr",x,s);
      u w=get(x,s+1,l); if(get(y,s+1,l)!=phi(w,l))FAIL("window map",x,s);
      u q=w;int T=0;do{q=phi(q,l);T++;}while(q!=w&&T<200); if(q!=w)allper=0; else {int a=L0,b=T;while(b){int t=a%b;a=b;b=t;}L0=L0/a*T;}
      if(per[x]&&!cont(l,w))FAIL("live content",x,s);
      if(per[x]){ // refreeze with the flip of the proof
        int j=-1; if(l%3==2&&w==wd("111100",0,l))j=2; else if(l%3==2&&w==wd("100111",0,l))j=1; else if(l==4&&w==15)j=1; else if(l==4&&w==0)j=2;
        if(j>0){u t=x^bit(s+j); nref++; u g=Fz(t); if(!per[t]||(z&~g)||g==z||cyc[t]==cyc[x])FAIL("refreeze",x,s); int k=__builtin_popcount(g&~z); if(k!=2&&k!=3)FAIL("refreeze cells",x,k);} }
     }
     if(allper!=per[x])FAIL("windows iff",x,allper); if(per[x]&&L0!=plen[cyc[x]])FAIL("lcm",x,L0); if(per[x]&&6%plen[cyc[x]])FAIL("period|6",x,0);
     int ok=1;for(int s=0;s<n;s++)if((z&bit(s))&&!(z&bit(s+1))){int l=0;while(!(z&bit(s+1+l)))l++; if(!cont(l,get(x,s+1,l)))ok=0;} if(ok!=per[x])FAIL("prop periodic",x,ok);
  }
  if(per[x])nper++; if(per[x]&&!z)emptyper++;
 }
 // empty frozen set: exactly zero and doubled words with v periodic under 1+tau
 {long cntd=0; if(n%2==0){int h=n/2;u H=(1u<<h)-1;char*pv=calloc(H+1,1);
   for(u w=0;w<=H;w++){u q=w;for(int i=0;i<2*(int)h+4;i++)q=q^(((q>>1)|(q<<(h-1)))&H); u a=q;do{pv[a]=1;a=a^(((a>>1)|(a<<(h-1)))&H);}while(a!=q);}
   long np=0;for(u w=0;w<=H;w++)np+=pv[w]; int e=0;while(((n>>(e+1))&1)==0)e++; if(np!=1L<<(h-(1<<e)))FAIL("|P_h|",0,(int)np);
   char*mk=calloc(N,1);for(u w=1;w<=H;w++)for(int p=0;p<2;p++){u x=0;for(int k=0;k<h;k++)if(w>>k&1)x|=bit(2*k+p)|bit(2*k+p+1); if(pv[w]){ if(!per[x]||Fz(x))FAIL("doubled",x,p);if(mk[x])FAIL("doubled twice",x,p);mk[x]=1;cntd++;} else if(per[x])FAIL("doubled nonP periodic",x,p);} free(mk);free(pv);}
  if(emptyper!=cntd+1)FAIL("empty count",0,(int)emptyper);
  printf("n=%d m=%d periodic=%ld blockwords=%ld emptyFz periodic=%ld windows=%ld refreeze flips=%ld\n",n,m,nper,nblock,emptyper,nwin,nref);}
 // crystal
 if(n%3==0&&n>=6)for(int r=0;r<3;r++){u x=0;for(int i=0;i<n;i++)if((i-r+3)%3)x|=bit(i); if(F(x)!=x)FAIL("crystal fixed",x,0);
   for(int j=0;j<n;j++){u q=x^bit(j); if(F(F(F(q)))!=x)FAIL("crystal",x,j);}
   for(int p=r;p<n;p+=3){u q=x^bit(p+1);const char*s[3]={"100","111","000"};for(int t=0;t<3;t++){if(q!=put(x,p-1,3,str(s[t])))FAIL("crystal states",x,t);q=F(q);}}}
 // graph
 {long cap=0;ne=0;hd=malloc(4L*(m+2));to=0;for(int C=0;C<m;C++){hd[C]=ne;int s0=ne;u x=rep[C];do{for(int j=0;j<n;j++){int d=cyc[x^bit(j)];if(d==C)continue;int dup=0;for(int e=s0;e<ne;e++)if(to[e]==d){dup=1;break;}if(dup)continue;if(ne>=cap){cap=cap?2*cap:4096;to=realloc(to,4*cap);}to[ne++]=d;}x=F(x);}while(x!=rep[C]);}hd[m]=ne;
 num=calloc(m,4);low=calloc(m,4);st=malloc(4L*m);comp=malloc(4L*m);memset(comp,-1,4L*m);it=malloc(4L*m);cs=malloc(4L*m);
 for(int r=0;r<m;r++)if(!num[r]){int cp=0;cs[cp++]=r;num[r]=low[r]=++cnt;st[sp++]=r;it[r]=hd[r];while(cp){int a=cs[cp-1];if(it[a]<hd[a+1]){int b=to[it[a]++];if(!num[b]){num[b]=low[b]=++cnt;st[sp++]=b;it[b]=hd[b];cs[cp++]=b;}else if(comp[b]<0&&num[b]<low[a])low[a]=num[b];}else{cp--;if(cp&&low[a]<low[cs[cp-1]])low[cs[cp-1]]=low[a];if(low[a]==num[a]){int b;do{b=st[--sp];comp[b]=nc;}while(b!=a);nc++;}}}}
 char*open=calloc(nc,1);for(int C=0;C<m;C++)for(int e=hd[C];e<hd[C+1];e++)if(comp[to[e]]!=comp[C])open[comp[C]]=1;
 int ncl=0;for(int k=0;k<nc;k++)ncl+=!open[k]; printf("  closed classes=%d:",ncl);
 for(int k=0;k<nc;k++)if(!open[k]){int sz=0;long ss=0;int codes=0,z0=0,ec=0;for(int C=0;C<m;C++)if(comp[C]==k){sz++;ss+=plen[C];u x=rep[C];if(!x)z0=1;if(!Fz(x))ec++;do{for(int i=0;i<n;i++)codes|=1<<(4*B(x,i-1)+2*B(x,i)+B(x,i+1));x=F(x);}while(x!=rep[C]);}
   printf(" [cycles %d states %ld codes %02x zero %d emptyFz-cycles %d]",sz,ss,codes,z0,ec);
   if(n>=5&&n%3&&(codes!=255||ncl!=1))FAIL("thm ii",0,codes); if(n>=6&&n%3==0&&(ncl!=3||sz!=1||!(plen[0]>=1)))FAIL("thm i",0,sz);
   if(n>=6&&n%3==0){for(int C=0;C<m;C++)if(comp[C]==k){u x=rep[C];if(!blockword(x)||L(L(L(x)))!=x)FAIL("thm i crystal",x,0);} }
   if(n>=5&&n%3)for(int C=0;C<m;C++)if(Fz(rep[C])&&comp[C]!=k)FAIL("thm ii Fz",rep[C],0);} puts("");
 }
 // block word lemmas
 for(u x=0;x<N;x++)if(blockword(x)){
   for(int p=0;p<n&&n>=5;p++)if(!B(x,p)){
    if(get(x,p,5)==str("01011")&&!B(x,p+5)){nswap++;u a=x^bit(p+2),b=x^bit(p+3),q=a^bit(p+3); if(F(a)!=b||F(b)!=a||a==b||!blockword(q)||get(q,p,5)!=str("01101"))FAIL("swap",x,p);}
    if(n>=6&&get(x,p,6)==str("010101")&&!B(x,p+6)){nmerge++;u q=put(x,p,6,str("011011"));if(!blockword(q)||F(x^bit(p+3))!=q)FAIL("merge",x,p);}
    if(n>=8&&get(x,p,8)==str("01011011")&&!B(x,p+8)){nsplit++;u q=put(x,p,8,str("01010101")),y=x^bit(p+2);if(!blockword(q)||F(y)==y||F(F(y))!=y)FAIL("split D",x,p);u w=F(y)^bit(p+6);for(int t=0;t<5;t++)w=F(w);if(w!=q)FAIL("split",x,p);}
    // sorting from block start p
    {u w=0;int a=0,b=0,s=p;do{if(B(x,s+2)){b++;s+=3;}else{a++;s+=2;}}while(s<p+n); if(s!=p+n)FAIL("parse",x,p);int q=p;for(int i=0;i<b;i++){w|=bit(q+1)|bit(q+2);q+=3;}for(int i=0;i<a;i++){w|=bit(q+1);q+=2;} if(comp[cyc[w]]!=comp[cyc[x]])FAIL("swap b",x,p); if(n%3&&!(a>=1))FAIL("a>=1",x,p);}
   }
   if(full)for(int p=0;p<n;p++)for(int l=1;l<=n-3;l++)if(!B(x,p-1)&&B(x,p)&&B(x,p+l+1)&&!B(x,p+l+2)){u out=M;for(int i=1;i<=l;i++)out&=~bit(p+i);
     for(u w=0;w<(1u<<l);w++){u y=put(x,p+1,l,w);ncut++;if(out&~Fz(y))FAIL("cut",x,p);u g=F(y);if(((g^y)&out)||get(g,p+1,l)!=phi(w,l))FAIL("cut map",x,p);}}
 }
 int cb=-1;if(n>=5&&n%3)for(u x=0;x<N;x++)if(blockword(x)){if(cb<0)cb=comp[cyc[x]];else if(cb!=comp[cyc[x]])FAIL("component",x,0);}
 printf("  swap=%ld merge=%ld split=%ld cut=%ld FAILURES=%ld\n",nswap,nmerge,nsplit,ncut,bad);return bad!=0;}
