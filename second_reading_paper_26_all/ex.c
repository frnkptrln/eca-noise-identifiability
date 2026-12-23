// exhaustive tests, rule 26, all states of rings n0..n1. Definitions from Section 2 and Definition 5.10 of the paper.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned u;
static int n; static u M;
static inline int b(u x,int i){i%=n;if(i<0)i+=n;return x>>i&1;}
static inline u rl(u x,int k){k=((k%n)+n)%n;return k?((x<<k)|(x>>(n-k)))&M:x;} // sigma^k : cell i -> i+k
static inline u F(u x){u a=rl(x,1),c=rl(x,-1);return (~a&c)|(a&~x&~c&M);} // f=1 on 001,011,100
static inline u U(u x){return rl(F(x),1);}
static inline int has111(u x){return (x&rl(x,1)&rl(x,2))!=0;}
// sources by the definition of gaps
static int src(u x,int*s){int c=0;if(!x)return 0;for(int i=0;i<n;i++)if(b(x,i)){int g=1;while(!b(x,i-g))g++;if(g&1)s[c++]=i;}return c;}
static int len(int*s,int c,int i){if(c==1)return n;int d=s[(i+1)%c]-s[i%c];if(d<=0)d+=n;return d;}
static int chi_p(u x,int*p){int s[32],c=src(x,s);*p=0;for(int i=0;i<c;i++)if(len(s,c,i)==1)(*p)++;return c;}
static int inW(int n){if(n%3==2&&n>=5)return 1;for(int e=2;e<20;e++){long B=(1L<<e)*((1L<<e)+1);if(n>2&&n%B==2%B)return 1;if(n%B==(1+B/2)%B)return 1;}return 0;}
int main(int ac,char**av){int n0=atoi(av[1]),n1=atoi(av[2]);
for(n=n0;n<=n1;n++){M=(n==32)?~0u:((1u<<n)-1);u N=1u<<n;long bad[12]={0};
 // rule table check
 for(int v=0;v<8&&n>=3;v++){u x=(v>>2&1)|((v>>1&1)<<1)|((v&1)<<2);if(((F(x)>>1)&1)!=(26>>v&1)&&n>3)bad[0]++;}
 unsigned char*P=malloc(N),*X=malloc(N);u*nx=malloc(4ul*N);
 for(u x=0;x<N;x++){int p;X[x]=chi_p(x,&p);P[x]=p;nx[x]=F(x);}
 for(u x=0;x<N;x++){u y=nx[x],w=U(x);
  if(x&&((X[x]^n)&1))bad[1]++;
  if(X[y]>X[x]||P[y]>P[x])bad[2]++;
  if(X[x]>=1){int s[32],c=src(x,s),t[32],ct=src(w,t);
   for(int i=0;i<c;i++){int d=len(s,c,i);
    for(int k=1;2*k<d;k++)if(b(w,s[i]+2*k)!=(b(x,s[i]+2*k)^b(x,s[i]+2*k-2)))bad[3]++;
    for(int k=1;k<d;k+=2)if(b(x,s[i]+k)||b(w,s[i]+k))bad[3]++;
    int killed=!b(w,s[i]+d); int cond=(d==1&&b(x,s[i]-1)); if(killed!=cond)bad[4]++; if(killed&&!has111(x))bad[4]++;
    if(ct==c){int cnt=0,first=-1,q=-1;for(int k=0;k<d;k++)if(b(w,s[i]+k)){first=(s[i]+k)%n;break;}
      for(int j=0;j<c;j++){int o=(t[j]-s[i]+n)%n;if(o<d){cnt++;q=t[j];}} if(cnt!=1||q!=first)bad[5]++;
      if(P[w]==P[x]&&d==1&&killed){int e=len(s,c,i+1),z=s[(i+1)%c];if(e<3)bad[6]++;for(int k=0;k<e;k++)if(b(w,z+k)!=(k==e-1))bad[6]++;}}
   }
   if(P[x]==0){if(has111(x))bad[7]++; if(ct!=c||memcmp(s,t,c*sizeof(int)))bad[7]++;}
  }}
 // cycles
 int*cyc=malloc(4ul*N);unsigned char*col=calloc(N,1);u*fin=malloc(4ul*N);memset(cyc,-1,4ul*N);int m=0,m111=0;u*st=malloc(4ul*N);
 int w111[64]={0};char kinds[2048]="";
 for(u x0=0;x0<N;x0++)if(!col[x0]){u x=x0;long sp=0;while(!col[x]){col[x]=1;st[sp++]=x;x=nx[x];}
  int id;if(col[x]==1){id=m++;u z=x;int h=0,ch=X[x],p=P[x];do{cyc[z]=id;if(has111(z))h=1;if(X[z]!=ch||P[z]!=p)bad[8]++;z=nx[z];}while(z!=x);
    if(h!=(p>=1))bad[8]++;
    if(h){m111++;int l=ch-p;if(l<1)bad[9]++;int L=0;z=x;do{int s[32],c=src(z,s);for(int i=0;i<c;i++){int d=len(s,c,i);if(d>1){if(!L)L=d;if(d!=L)bad[9]++;}}z=nx[z];}while(z!=x);
      int r=(L-1)/2,a=0;while((1<<a)<r)a++;if((1<<a)!=r)bad[9]++;if(n!=p+l*L)bad[9]++;
      if(a==0&&p%2)bad[9]++;if(a&&(l%r||((l/r)^p)&1))bad[9]++;
      if(n%2==0&&(p%2||l%(2*r)))bad[9]++;if(n%2&&!((a==0&&p%2==0&&l%2)||(a>=1&&p%2&&(l/r)%2)))bad[9]++;
      z=x;do{u q=z;for(int i=0;i<r+1;i++)q=nx[q];if(q!=rl(z,r))bad[9]++;z=nx[z];}while(z!=x);
      char t[64];sprintf(t,"(a%d,l%d,p%d)",a,l,p);if(!strstr(kinds,t)&&strlen(kinds)<1900)strcat(kinds,t);}
  } else id=fin[x];
  for(long i=0;i<sp;i++){fin[st[i]]=id;col[st[i]]=2;}
 }
 // domain states periodic; flips of states with p=0
 char*c111=calloc(m,1);for(u x=0;x<N;x++)if(cyc[x]>=0&&has111(x))c111[cyc[x]]=1;
 int*pc=malloc(4*m);for(u x=0;x<N;x++)if(cyc[x]>=0)pc[cyc[x]]=P[x];
 int e111=0,e111b=0;long at2=0;
 for(u x=0;x<N;x++){if(X[x]>=1&&P[x]==0&&cyc[x]<0)bad[7]++;
  if(P[x]==0)for(int j=0;j<n;j++){int q=pc[fin[x^(1u<<j)]];if(q>2)bad[10]++;if(q==2)at2++;if(n%2==0&&X[x]==0&&q>1)bad[10]++;if(c111[fin[x^(1u<<j)]]){if(cyc[x]>=0)e111=1;e111b=1;}}}
 if(e111!=inW(n)||e111b!=inW(n))bad[11]++;
 printf("n=%d cycles=%d with111=%d W=%d edge111=%d edge111_all_p0=%d bad=",n,m,m111,inW(n),e111,e111b);for(int i=0;i<12;i++)printf("%ld ",bad[i]);printf("kinds %s\n",kinds);fflush(stdout);
 // carrier words at n=11, for the sentence after Theorem 5.14
 if(n==11){for(int c=0;c<m;c++)if(c111[c]){int car=0;for(u x=0;x<N;x++)if(cyc[x]==c)for(int r=0;r<n;r++){u y=rl(x,r);int i=0,k=0;while(i<n){if(i+5<=n&&((y>>i)&31)==7){i+=5;k++;}else if(i+3<=n&&((y>>i)&7)==1)i+=3;else{i=99;}}if(i==n&&k)car=1;}printf("  n=11 cycle %d with 111, passes through a carrier word: %d\n",c,car);}}
 free(P);free(X);free(nx);free(cyc);free(col);free(fin);free(st);free(c111);free(pc);
}}
