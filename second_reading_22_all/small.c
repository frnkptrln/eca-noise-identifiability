/* own check on all states, n=3..18: cycles, types, Lemma I, G1, closed classes, k_v (when the closed class is unique) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int n; static unsigned full;
static unsigned F(unsigned x){unsigned l=((x<<1)|(x>>(n-1)))&full,r=((x>>1)|(x<<(n-1)))&full;return ((l&~x&~r)|(~l&x&~r)|(~l&~x&r))&full;}
static unsigned codes(unsigned x){unsigned m=0;for(int i=0;i<n;i++){int a=x>>((i+n-1)%n)&1,b=x>>i&1,c=x>>((i+1)%n)&1;m|=1u<<(4*a+2*b+c);}return m;}
static const char*W[]={"01","0011","0001011","0001101","00000011","00001001","00111111","00000101","00011011","0000001001","0000111111","00001001111","00001111001"};
static const int T[]={0,1,2,3,4,4,4,5,5,6,6,7,8};
static const char*TN[]={"U2","U4","U7","U7'","U8a","U8b","U10","U11","U11'"};
static const unsigned LACK[]={0xff&~((1<<2)|(1<<5)),(1<<0)|(1<<2)|(1<<5)|(1<<7),1<<7,1<<7,1<<5,1<<7,1<<5,1<<5,1<<5};
int main(){for(n=3;n<=18;n++){full=(1u<<n)-1;unsigned N=1u<<n;int*id=malloc(4*N);signed char*ty=malloc(N);memset(ty,-1,N);for(unsigned x=0;x<N;x++)id[x]=-1;
 for(int w=0;w<13;w++){int p=strlen(W[w]);if(n%p)continue;for(int s=0;s<p;s++){unsigned x=0;for(int i=0;i<n;i++)if(W[w][(i+s)%p]=='1')x|=1u<<i;ty[x]=T[w];}}
 int m=0,cap=N;unsigned*rep=malloc(4*cap);unsigned*stk=malloc(4*N);
 for(unsigned x=0;x<N;x++){if(id[x]>=0)continue;int k=0;unsigned y=x;while(id[y]==-1){id[y]=-2;stk[k++]=y;y=F(y);}int c;if(id[y]==-2){c=m++;rep[c]=y;}else c=id[y];for(int i=0;i<k;i++)id[stk[i]]=c;}
 int bad=0;int*nx=0;unsigned*lk=calloc(m,4);char*per=calloc(N,1);int cnt[9]={0};
 for(int c=0;c<m;c++){unsigned y=rep[c],a=0;do{a|=codes(y);per[y]=1;y=F(y);}while(y!=rep[c]);lk[c]=0xff&~a;int t=ty[rep[c]];int same=1;do{if(ty[y]!=t)same=0;y=F(y);}while(y!=rep[c]);
   if(rep[c]==0)continue; if(!same)bad++; if(lk[c]){ if(t<0||lk[c]!=LACK[t])bad++; else cnt[t]++;} else if(t>=0)bad++;}
 for(unsigned x=0;x<N;x++)if(ty[x]>=0&&!per[x])bad++;
 int badI=0;for(unsigned x=0;x<N;x++){unsigned y=F(x);if(ty[y]>=0&&ty[y]<=3&&!per[x])badI++;}
 /* G1 */
 /* oc[z] = codes met by the orbit of z */
 unsigned char*oc=calloc(N,1);for(unsigned x=0;x<N;x++){unsigned a=0,y=x;while(!per[y]){a|=codes(y);y=F(y);}oc[x]=a|(0xff&~lk[id[y]]);}
 char*adj=calloc((size_t)m*m,1);unsigned*fl=calloc(m,4);
 for(unsigned x=0;x<N;x++)if(per[x])for(int j=0;j<n;j++){unsigned z=x^(1u<<j);fl[id[x]]|=oc[z];if(id[z]!=id[x])adj[(size_t)id[x]*m+id[z]]=1;}
 /* reach */
 char*R=calloc((size_t)m*m,1);for(int s=0;s<m;s++){int k=0;stk[k++]=s;R[(size_t)s*m+s]=1;while(k){int v=stk[--k];for(int w=0;w<m;w++)if(adj[(size_t)v*m+w]&&!R[(size_t)s*m+w]){R[(size_t)s*m+w]=1;stk[k++]=w;}}}
 int z=id[0],Rn=1,ncl=0;char*closed=calloc(m,1);for(int s=0;s<m;s++){if(!R[(size_t)s*m+z])Rn=0;int cl=1;for(int w=0;w<m;w++)if(R[(size_t)s*m+w]&&!R[(size_t)w*m+s])cl=0;closed[s]=cl;if(cl){int first=1;for(int w=0;w<s;w++)if(R[(size_t)s*m+w])first=0;ncl+=first;}}
 unsigned have=0,hf=0;int sK=0;for(int c=0;c<m;c++)if(closed[c]){sK++;have|=0xff&~lk[c];hf|=fl[c];}
 unsigned y=1;for(unsigned t=0;t<N;t++)y=F(y);
 printf("n=%d cycles=%d R(n)=%d closed_classes=%d |K|=%d k0codes=%02x k<=1codes=%02x kstar=%s seed_returns=%d theorem5_bad=%d lemmaI_bad=%d types:",n,m,Rn,ncl,sK,have,have|hf,have==0xff?"0":(have|hf)==0xff?"1":">=2",y==0,bad,badI);
 for(int t=0;t<9;t++)if(cnt[t])printf(" %s:%d",TN[t],cnt[t]);printf("\n");fflush(stdout);
 free(id);free(oc);free(ty);free(rep);free(stk);free(lk);free(per);free(adj);free(fl);free(R);free(closed);}
}
