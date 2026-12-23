/* prop12.c -- verifying session.  Own code.  Lemma 11, Proposition 12 and the count of Proposition 4(a)-free part of
 * Section 9 of PROOF_122_even.md on every state without 010, for every n from 3 to 22 (odd n included).
 * For x without 010, not constant: kappa(F x) <= kappa(x) (Lemma 11); the equality holds iff between two consecutive
 * long runs there is at most one run of length 1 (stated in the proof of Proposition 12); and if F x is not constant
 * and kappa(F x) = kappa(x), then F(x^) on n + kappa cells is a rotation of (F x)^ (Proposition 12), where ^ inserts
 * one cell into every run of odd length.
 */
#include <stdio.h>
#include <stdint.h>
typedef uint64_t W;
static W Fn(W x,int N){ W mask=(N==64)?~(W)0:(((W)1<<N)-1); W A=((x<<1)|(x>>(N-1)))&mask, C=((x>>1)|(x<<(N-1)))&mask; return ((~x&(A|C))|(x&(A^C)))&mask; }
static W canon(W x,int N){ W mask=(((W)1<<N)-1), m=x; for(int k=1;k<N;k++){ W y=((x<<k)|(x>>(N-k)))&mask; if(y<m) m=y; } return m; }
/* runs of x (not constant), starting at a wall: val[i], len[i]; returns the number of runs */
static int runs(W x,int N,int *val,int *len){ int s=0; while(((x>>s)&1)==((x>>((s+N-1)%N))&1)) s++; int k=0; val[0]=(int)((x>>s)&1); len[0]=1;
  for(int i=1;i<N;i++){ int b=(int)((x>>((s+i)%N))&1); if(b==val[k]) len[k]++; else { k++; val[k]=b; len[k]=1; } } return k+1; }
static W hat(W x,int N,int *N2){ int val[64],len[64]; int k=runs(x,N,val,len); W y=0; int pos=0; for(int i=0;i<k;i++){ int l=len[i]+(len[i]&1); if(val[i]) y|=((((W)1)<<l)-1)<<pos; pos+=l; } *N2=pos; return y; }
int main(void){
  printf("n states_without_010 Lemma11 equality_criterion Prop12_cases Prop12\n"); int bad=0;
  for(int n=3;n<=22;n++){ W full=(((W)1)<<n)-1; long cnt=0,cases=0; int l11=1,crit=1,p12=1;
    for(W x=1;x<full;x++){ W A=((x<<1)|(x>>(n-1)))&full, C=((x>>1)|(x<<(n-1)))&full; if(x&~A&~C) continue; cnt++;
      W y=Fn(x,n); int val[64],len[64]; int k=runs(x,n,val,len); int kx=0; for(int i=0;i<k;i++) kx+=len[i]&1;
      int ky=0; if(y!=0&&y!=full){ int v2[64],l2[64]; int k2=runs(y,n,v2,l2); for(int i=0;i<k2;i++) ky+=l2[i]&1; }
      if(ky>kx) l11=0;
      /* criterion: every block of short runs between consecutive long runs has at most one run of length 1 */
      int nlong=0; for(int i=0;i<k;i++) if(len[i]>=3) nlong++;
      int okc=1; if(nlong==0) okc=(kx==0); else { int s=0; while(len[s]<3) s++; int ones=0; for(int i=1;i<=k;i++){ int j=(s+i)%k; if(len[j]>=3){ if(ones>1) okc=0; ones=0; } else if(len[j]==1) ones++; } }
      if(y!=0 && y!=full){ if((ky==kx)!=okc) crit=0; }
      if(y==0||y==full||ky!=kx) continue;
      cases++; int N1,N2; W xh=hat(x,n,&N1), yh=hat(y,n,&N2); if(N1!=n+kx||N2!=n+kx){ p12=0; continue; }
      if(canon(Fn(xh,N1),N1)!=canon(yh,N2)) p12=0; }
    printf("%d %ld %d %d %ld %d\n",n,cnt,l11,crit,cases,p12); if(!l11||!crit||!p12) bad++; }
  printf("ring sizes with a failed test: %d\n",bad); return 0; }
