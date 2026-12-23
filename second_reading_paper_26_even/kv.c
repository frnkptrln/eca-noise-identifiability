// k_v, k*, gamma from the definitions of Section 2 (resistances by 0-1 BFS, potentials by Chu-Liu/Edmonds). usage: kv n
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t u;int n;u N,M;
static u F(u x){u a=((x<<1)|(x>>(n-1)))&M,c=((x>>1)|(x<<(n-1)))&M;return((~a&~x&c)|(~a&x&c)|(a&~x&~c))&M;}
static int codes(u x){int s=0;for(int i=0;i<n;i++)s|=1<<(4*(x>>((i+n-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1));return s;}
int msa(int k,int root,const int*W){ // min in-tree to root; W[a*k+b] weight a->b
 int*w=malloc(4ul*k*k);memcpy(w,W,4ul*k*k);int*to=malloc(4*k),*id=malloc(4*k),*vis=malloc(4*k);int res=0;
 while(1){for(int a=0;a<k;a++)if(a!=root){int b0=-1;for(int b=0;b<k;b++)if(b!=a&&(b0<0||w[a*k+b]<w[a*k+b0]))b0=b;to[a]=b0;res+=w[a*k+b0];}
  int c=0;for(int a=0;a<k;a++)id[a]=vis[a]=-1;
  for(int a=0;a<k;a++){int v=a;while(v!=root&&vis[v]!=a&&id[v]<0){vis[v]=a;v=to[v];}
   if(v!=root&&id[v]<0){for(int q=to[v];q!=v;q=to[q])id[q]=c;id[v]=c++;}}
  if(!c)break;for(int a=0;a<k;a++)if(id[a]<0)id[a]=c++;
  int*w2=malloc(4ul*c*c);for(long i=0;i<(long)c*c;i++)w2[i]=1<<28;
  for(int a=0;a<k;a++){int sub=a==root?0:w[a*k+to[a]];for(int b=0;b<k;b++)if(id[a]!=id[b]){int v=w[a*k+b]-sub;if(a==root)continue;if(v<w2[id[a]*c+id[b]])w2[id[a]*c+id[b]]=v;}}
  free(w);w=w2;root=id[root];k=c;}
 free(w);free(to);free(id);free(vis);return res;}
int main(int ac,char**av){n=atoi(av[1]);N=1u<<n;M=N-1;int*cy=malloc(4*N);memset(cy,255,4*N);u*rep=malloc(4*N);int m=0;
 for(u x=0;x<N;x++){u y=x;for(u t=0;t<4*N&&0;t++);} 
 // periodic states: iterate F on the full image until stable
 uint8_t*P=malloc(N),*Q=malloc(N);memset(P,1,N);while(1){memset(Q,0,N);long a=0,b=0;for(u x=0;x<N;x++)if(P[x]){a++;Q[F(x)]=1;}for(u x=0;x<N;x++)b+=Q[x];uint8_t*t=P;P=Q;Q=t;if(a==b)break;}
 for(u x=0;x<N;x++)if(P[x]&&cy[x]<0){u y=x;do{cy[y]=m;y=F(y);}while(y!=x);rep[m++]=x;}
 int*V=malloc(4ul*m*m),(*RD)[8]=malloc(32ul*m);uint8_t*d=malloc(2*N);u*cur=malloc(8ul*N+64),*nx=malloc(8ul*N*2+64);int*co=malloc(4*N);for(u x=0;x<N;x++)co[x]=codes(x);
 u*Fx=malloc(4*N);for(u x=0;x<N;x++)Fx[x]=F(x);
 for(int c=0;c<m;c++){int*v=V+(long)c*m;for(int i=0;i<m;i++)v[i]=99;for(int i=0;i<8;i++)RD[c][i]=99;
  uint8_t*A=calloc(N,1),*Bd=malloc(N);memset(Bd,255,N);u*lev=malloc(4ul*N),*st=malloc(4ul*N);size_t ln=0,sn=0;int dist=0;
  st[sn++]=rep[c];A[rep[c]]=1; // A visited; closure under F at cost 0
  size_t bn=0;u*bl=malloc(4ul*N);
  while(1){ // process stack st of A states at distance dist
   while(sn){u x=st[--sn];if(P[x]&&dist<v[cy[x]])v[cy[x]]=dist;for(int i=0;i<8;i++)if((co[x]>>i&1)&&dist<RD[c][i])RD[c][i]=dist;
    u y=Fx[x];if(Bd[y]==255){Bd[y]=dist;bl[bn++]=y;if(!A[y]){A[y]=1;st[sn++]=y;}}}
   if(bn==N||ln==bn)break;dist++;size_t e=bn;for(size_t i=ln;i<e;i++)for(int j=0;j<n;j++){u y=bl[i]^(1u<<j);if(Bd[y]==255){Bd[y]=dist;bl[bn++]=y;if(!A[y]){A[y]=1;st[sn++]=y;}}}ln=e;}
  free(A);free(Bd);free(lev);free(st);free(bl);}
 int*g=malloc(4*m),gm=1<<28;for(int c=0;c<m;c++){g[c]=msa(m,c,V);if(g[c]<gm)gm=g[c];}
 int ks=0;printf("n=%d m=%d gmin=%d k_v=",n,m,gm);for(int v=0;v<8;v++){int k=1<<28;for(int c=0;c<m;c++)if(g[c]+RD[c][v]<k)k=g[c]+RD[c][v];k-=gm;printf("%d ",k);if(k>ks)ks=k;}
 int sel=0,gM=0,g7=0,s7=0;for(int c=0;c<m;c++){int cc=0;u y=rep[c];do{cc|=co[y];y=Fx[y];}while(y!=rep[c]);sel+=g[c]==gm;s7+=g[c]==gm&&(cc>>7);gM+=g[c]==m;g7+=g[c]==m&&(cc>>7);}
 int out2=0;for(int c=1;c<m;c++)out2+=V[c]>=2;printf(" k*=%d selected=%d (with 111: %d) gamma=m: %d (with 111: %d) zero selected=%d; V(0,C)>=2 for %d of %d; gamma(0)=%d max gamma=%d\n",ks,sel,s7,gM,g7,g[0]==gm,out2,m-1,g[0],({int z=0;for(int c=0;c<m;c++)if(g[c]>z)z=g[c];z;}));}
