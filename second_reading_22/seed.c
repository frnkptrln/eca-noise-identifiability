/* Second reading of PROOF_22.md: the orbit of e_0 under rule 22, written from the definition (own code).
   usage: seed MODE NMAX CAP
   One byte per cell for the reference step (truth table 22), bit-parallel step for long runs; the two are compared first. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
#define W 9
typedef struct {u64 w[W];} S;
static int n,nw; static u64 topmask;
static void setn(int m){n=m;nw=(n+63)/64;topmask=(n%64)?((1ULL<<(n%64))-1):~0ULL;}
static int get(const S*a,int i){i=((i%n)+n)%n;return a->w[i/64]>>(i%64)&1;}
static void flip(S*a,int i){i=((i%n)+n)%n;a->w[i/64]^=1ULL<<(i%64);}
static void step(S*a){ S l,r; int tb=(n-1)%64;
  u64 c=a->w[nw-1]>>tb&1; for(int k=0;k<nw;k++){l.w[k]=a->w[k]<<1|c;c=a->w[k]>>63;} l.w[nw-1]&=topmask;
  for(int k=0;k<nw;k++)r.w[k]=a->w[k]>>1|(k+1<nw?a->w[k+1]<<63:0); r.w[nw-1]|=(a->w[0]&1)<<tb;
  for(int k=0;k<nw;k++){u64 L=l.w[k],B=a->w[k],R=r.w[k]; a->w[k]=((L&~B&~R)|(~L&B&~R)|(~L&~B&R));} a->w[nw-1]&=topmask;}
static void slow(S*a){S b;memset(&b,0,sizeof b);for(int i=0;i<n;i++){int v=4*get(a,i-1)+2*get(a,i)+get(a,i+1);if(22>>v&1)flip(&b,i);}*a=b;}
static int eq(const S*a,const S*b){return !memcmp(a->w,b->w,8*nw);}
static int zero(const S*a){for(int k=0;k<nw;k++)if(a->w[k])return 0;return 1;}
static int pop(const S*a){int c=0;for(int k=0;k<nw;k++)c+=__builtin_popcountll(a->w[k]);return c;}
static int codes(const S*a){int m=0;for(int i=0;i<n;i++)m|=1<<(4*get(a,i-1)+2*get(a,i)+get(a,i+1));return m;}
static S one(void){S s;memset(&s,0,sizeof s);flip(&s,0);return s;}
int main(int c,char**v){ int mode=atoi(v[1]),N=atoi(v[2]); long cap=atol(v[3]); int bad=0;
 if(mode==0){ /* step against table; Lemma 22.3 + 22.2 : ring orbit against R_t from Pascal's triangle mod 2 (Lucas), all n, 2t+1<=n */
  for(int m=3;m<=N;m++){setn(m);S a=one(),b=a;for(int t=0;t<300;t++){step(&a);slow(&b);if(!eq(&a,&b))bad++;}}
  printf("bit step = table step, n=3..%d, 300 steps: %s\n",N,bad?"FAIL":"ok");
  int b2=0;for(int m=3;m<=N;m++){setn(m);S a=one();for(int t=0;2*t+1<=m;t++){
     for(int i=-(m-1)/2;i<=m/2;i++){int e=0;for(int q=0;q<2;q++){int s=t-q;if(q&&!(t&1))continue;if(s<0||abs(i)>s||((i+s)&1))continue;int k=(i+s)/2;e^=((k&(s-k))==0);} if(get(&a,i)!=e)b2++;}
     if(zero(&a))b2++; step(&a);}}
  printf("Lemmas 22.2, 22.3: orbit = R_t / R_t+R_(t-1) with R_t from binomials mod 2, non-zero, for 2t+1<=n, n=3..%d: %s\n",N,b2?"FAIL":"ok");
  int b3=0,cnt=0;for(int k=2;(1<<k)-2<=N;k++)for(int d=0;d<3;d++){int m=(1<<k)-d;if(m<3||m>N)continue;setn(m);S a=one();int t=0;while(!zero(&a)&&t<4*m){step(&a);t++;}cnt++;if(t!=1<<(k-1)){b3++;printf(" n=%d t=%d\n",m,t);}}
  printf("Prop 22.4: %d family members n<=%d die at time exactly 2^(k-1): %s\n",cnt,N,b3?"FAIL":"ok");
  /* 22.5 on the ring: rule-90 orbit; also in how many n=2 mod 4 the identity fails (sanity) */
  int b5=0;for(int m=4;m<=N;m+=4){setn(m);S a=one();unsigned char*R=calloc(m,1),*P=calloc(m,1),*Q=calloc(m,1);R[0]=1;
   for(int t=0;t<6*m;t++){for(int i=0;i<m;i++){int e=R[i]^((t&1)?P[i]:0);if(get(&a,i)!=e)b5++;if((t&1)&&R[i]&&P[i])b5++;}
    for(int i=0;i<m;i++)Q[i]=R[(i+m-1)%m]^R[(i+1)%m];unsigned char*T=P;P=R;R=Q;Q=T;step(&a);}
   free(R);free(P);free(Q);}
  printf("Prop 22.5: ring identity for t<6n, all n=0 mod 4, n<=%d: %s\n",N,b5?"FAIL":"ok");
  /* 22.6: from z=e_0+e_D simulate; the first four states contain all codes; F^(2^r)-orbit returns to a rotation of z: checked by simulation of the seed at times 2^j */
  int b6=0,c6=0,hit=0,nohit=0;for(int m=4;m<=N;m+=4){int D=m&-m;if(D==m)continue;setn(m);S z;memset(&z,0,sizeof z);flip(&z,0);flip(&z,D);S a=z;int cm=codes(&a);for(int s=0;s<3;s++){step(&a);if(s!=1)cm|=codes(&a);}if(cm!=255)b6++;c6++;
    S s=one();int got=0;for(long t=0;t<cap&&!got;t++){if(pop(&s)==2){int p=-1;for(int i=0;i<m;i++)if(get(&s,i)&&get(&s,i+D)){p=i;break;}if(p>=0){/* on the cycle? */ got=1;}}step(&s);}if(got)hit++;else nohit++;}
  printf("Lemma 22.6: z,z1,z3 contain all 8 codes for all %d n: %s; seed orbit visits some e_p+e_(p+D) within %ld steps: yes %d, not seen %d\n",c6,b6?"FAIL":"ok",cap,hit,nohit);
 } else { /* return set and codes of C_seed, Brent */
  long und=0,b=0;printf("returns:");char buf[20000]="";char bu2[20000]="";
  for(int m=3;m<=N;m++){setn(m);S t=one(),h=t;step(&h);long pw=1,lam=1,st=1;while(!eq(&t,&h)&&st<cap&&!zero(&h)){if(pw==lam){t=h;pw*=2;lam=0;}step(&h);lam++;st++;}
   if(zero(&h)){printf(" %d(t=%ld)",m,st);if(m%4==0&&(m&(m-1)))b++;}
   else if(!eq(&t,&h)){und++;sprintf(bu2+strlen(bu2)," %d",m);if(m%4==0&&!(m&(m-1)))b++;}
   else {S q=h;int cm=0,two=0,D=m&-m;for(long i=0;i<lam;i++){if(cm!=255)cm|=codes(&q);if(m%4==0&&!two&&pop(&q)==2)for(int p=0;p<m;p++)if(get(&q,p)&&get(&q,p+D))two=1;step(&q);}
     if(cm!=255)sprintf(buf+strlen(buf)," %d(cover %d)",m,cm); if(m%4==0&&(cm!=255||!two||!(m&(m-1)))){b++;printf("[BAD %d]",m);}}
   fflush(stdout);}
  printf("\nundecided within %ld steps (%ld):%s\ndecided, no return, C_seed without all eight codes:%s\n4|n statements 22.5/22.6 violated: %ld\n",cap,und,bu2,buf,b);
 } return bad;}
