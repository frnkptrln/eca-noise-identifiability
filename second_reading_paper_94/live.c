// all words u of length l (1..22): live orbits of the window map, against Lemma 3.35
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(){for(int l=1;l<=22;l++){unsigned N=1u<<l,M=N-1;unsigned char*s=calloc(N,1);unsigned*p=malloc(4L*N);long live=0;char buf[400]="";
#define E(u) ((((unsigned long)(u))<<1)|1|(1ul<<(l+1)))
 for(unsigned a=0;a<N;a++)if(!s[a]){long k=0;unsigned x=a;while(!s[x]){s[x]=1;p[k++]=x;unsigned long c=E(x);unsigned L=c&M,C=(c>>1)&M,R=(c>>2)&M;x=((C&~(L&R))|(~C&(L^R)))&M;}
  if(s[x]==1){int ok=1,len=0;unsigned y=x;do{unsigned long c=E(y);if((c&(c>>2)&~(c>>1))&M)ok=0;len++;c=E(y);unsigned L=c&M,C=(c>>1)&M,R=(c>>2)&M;y=((C&~(L&R))|(~C&(L^R)))&M;}while(y!=x);
   if(ok){live++;int o=strlen(buf);sprintf(buf+o," {len %d:",len);y=x;for(int t=0;t<len&&t<4;t++){o=strlen(buf);buf[o++]=' ';for(int i=0;i<l;i++)buf[o++]='0'+(y>>i&1);buf[o]=0;unsigned long c=E(y);unsigned L=c&M,C=(c>>1)&M,R=(c>>2)&M;y=((C&~(L&R))|(~C&(L^R)))&M;}strcat(buf,"}");}}
  for(long i=0;i<k;i++)s[p[i]]=2;}
 printf("l=%d live orbits=%ld%s\n",l,live,buf);free(s);free(p);}}
