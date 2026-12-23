// k_v and k* from definition (1) of Section 2, for rule 26: V by 0-1 search, gamma by Edmonds for each root, no theorem used.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned u;static int n;static u M,N;
static inline u rl(u x,int k){k=((k%n)+n)%n;return k?((x<<k)|(x>>(n-k)))&M:x;}
static inline u F(u x){u a=rl(x,1),c=rl(x,-1);return (~a&c)|(a&~x&~c&M);}
// min in-tree weight rooted at r = min arborescence of reversed graph; w[i][j]=cost of edge i->j
static long mst(int m,const int*V,int root){int*w=malloc(4ul*m*m);for(int i=0;i<m;i++)for(int j=0;j<m;j++)w[j*m+i]=V[i*m+j]; // w[parent*m+child]
 int k=m,r=root;long res=0;int*in=malloc(4*m),*pre=malloc(4*m),*vis=malloc(4*m),*id=malloc(4*m);
 for(;;){for(int j=0;j<k;j++){in[j]=1<<29;for(int i=0;i<k;i++)if(i!=j&&w[i*m+j]<in[j]){in[j]=w[i*m+j];pre[j]=i;}}
  in[r]=0;int c=0;for(int i=0;i<k;i++)vis[i]=id[i]=-1;
  for(int i=0;i<k;i++){res+=in[i];int v=i;while(vis[v]!=i&&id[v]<0&&v!=r){vis[v]=i;v=pre[v];}
   if(v!=r&&id[v]<0){for(int z=pre[v];z!=v;z=pre[z])id[z]=c;id[v]=c++;}}
  if(!c)break;for(int i=0;i<k;i++)if(id[i]<0)id[i]=c++;
  int*q=malloc(4ul*m*m);for(int i=0;i<m*m;i++)q[i]=1<<29;
  for(int i=0;i<k;i++)for(int j=0;j<k;j++)if(id[i]!=id[j]&&i!=j){int z=w[i*m+j]-in[j];int*t=&q[id[i]*m+id[j]];if(z<*t)*t=z;}
  free(w);w=q;r=id[r];k=c;}
 free(w);free(in);free(pre);free(vis);free(id);return res;}
int main(int ac,char**av){for(n=atoi(av[1]);n<=atoi(av[2]);n++){N=1u<<n;M=N-1;int*cy=malloc(4ul*N);memset(cy,-1,4ul*N);int m=0;u*rep=malloc(4ul*N);unsigned char*col=calloc(N,1);u*st=malloc(4ul*N);
 for(u s=0;s<N;s++)if(!col[s]){u x=s;long p=0;while(!col[x]){col[x]=1;st[p++]=x;x=F(x);}if(col[x]==1){rep[m]=x;u z=x;do{cy[z]=m;z=F(z);}while(z!=x);m++;}while(p)col[st[--p]]=2;}
 int*V=malloc(4ul*m*m),*D=malloc(32ul*m);unsigned char*d=malloc(2ul*N);u*qa=malloc(8ul*N*2),*qb=malloc(8ul*N*2);
 for(int c=0;c<m;c++){memset(d,255,2ul*N);for(int j=0;j<m;j++)V[c*m+j]=1<<20;for(int v=0;v<8;v++)D[c*8+v]=1<<20;
  // node 2x: state x; node 2x+1: x inside a step (after F, flips pending)
  long a=0,bn=0;qa[a++]=2*rep[c];int lev=0;d[2*rep[c]]=0;
  while(a){bn=0;while(a){u q=qa[--a];if(d[q]!=lev)continue;u x=q>>1;
    if(!(q&1)){if(cy[x]>=0&&V[c*m+cy[x]]>lev)V[c*m+cy[x]]=lev;for(int i=0;i<n;i++){int v=((x>>((i+n-1)%n))&1)*4+((x>>i)&1)*2+((x>>((i+1)%n))&1);if(D[c*8+v]>lev)D[c*8+v]=lev;}
      u t=2*F(x)+1;if(d[t]>lev){d[t]=lev;qa[a++]=t;}}
    else{if(d[2*x]>lev){d[2*x]=lev;qa[a++]=2*x;}for(int j=0;j<n;j++){u t=2*(x^(1u<<j))+1;if(d[t]>lev+1){d[t]=lev+1;qb[bn++]=t;}}}}
   u*z=qa;qa=qb;qb=z;a=bn;lev++;}}
 long*g=malloc(8*m),gm=1L<<40;for(int c=0;c<m;c++){g[c]=mst(m,V,c);if(g[c]<gm)gm=g[c];}
 int sel=0,z=0;for(int c=0;c<m;c++)if(g[c]==gm){sel++;if(rep[c]==0)z=1;}
 printf("n=%d cycles=%d gamma_min=%ld selected=%d zero_selected=%d k=",n,m,gm,sel,z);int ks=0;for(int v=0;v<8;v++){long k=1L<<40;for(int c=0;c<m;c++)if(g[c]-gm+D[c*8+v]<k)k=g[c]-gm+D[c*8+v];printf("%ld%s",k,v<7?"-":"");if(k>ks)ks=k;}printf(" kstar=%d\n",ks);fflush(stdout);
 free(cy);free(rep);free(col);free(st);free(V);free(D);free(d);free(qa);free(qb);free(g);}}
