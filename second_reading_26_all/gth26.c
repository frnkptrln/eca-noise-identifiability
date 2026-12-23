/* k_v from the stationary law itself (no potentials, no trees): the noisy chain of Section 2, lumped to rotation classes, is solved by the
   subtraction-free GTH elimination at eps and eps/10; k_v = -slope of log10 nu_v (nu_v ~ a eps^k_v, paper Prop. 2.1).   ./gth26 n */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){int n=atoi(v[1]);unsigned N=1u<<n,K=N-1;int*id=malloc(4*N);unsigned*rep=malloc(4*N);int m=0;
 for(unsigned x=0;x<N;x++){unsigned b=x,y=x;for(int i=1;i<n;i++){y=((y<<1)|(y>>(n-1)))&K;if(y<b)b=y;} if(b==x){id[x]=m;rep[m++]=x;} else id[x]=id[b];}
 double nu[2][8]={{0}};double *P=malloc(sizeof(double)*m*(size_t)m),*pi=malloc(8*m);
 for(int e=0;e<2;e++){double eps=e?1e-6:1e-5,w[40];for(int h=0;h<=n;h++)w[h]=pow(eps,h)*pow(1-eps,n-h);
  for(int a=0;a<m;a++){unsigned x=rep[a],y=0;for(int i=0;i<n;i++){int k=4*(x>>((i+n-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1);y|=(26u>>k&1)<<i;}
   double*r=P+a*(size_t)m;for(int b=0;b<m;b++)r[b]=0;for(unsigned z=0;z<N;z++)r[id[z]]+=w[__builtin_popcount(z^y)];}
  for(int k=m-1;k>0;k--){double*q=P+k*(size_t)m,s=0;for(int j=0;j<k;j++)s+=q[j];for(int i=0;i<k;i++){double*r=P+i*(size_t)m;double f=r[k]/=s;for(int j=0;j<k;j++)r[j]+=f*q[j];}}
  pi[0]=1;double t=1;for(int k=1;k<m;k++){double s=0;for(int i=0;i<k;i++)s+=pi[i]*P[i*(size_t)m+k];pi[k]=s;t+=s;}
  for(int a=0;a<m;a++)for(int i=0;i<n;i++){unsigned x=rep[a];nu[e][4*(x>>((i+n-1)%n)&1)+2*(x>>i&1)+(x>>((i+1)%n)&1)]+=pi[a]/t;}}
 printf("n=%2d classes %5d  slopes 000..111:",n,m);double mx=0;for(int k=0;k<8;k++){double s=log10(nu[0][k]/nu[1][k]);if(s>mx)mx=s;printf(" %.4f",s);}printf("  k* = %.4f\n",mx);}
