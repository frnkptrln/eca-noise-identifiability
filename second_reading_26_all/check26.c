/* Independent checks of PROOF_26_all.md on ALL 2^n states of a ring (own code, no code of the author used).
   States are byte arrays; the rule enters through its number 26.  ./check26 n
   L1  Lemma 1 cell by cell; L1c corollary (domain states: same sources, no 111; bijectivity by counting images)
   L2  chi,p monotone, parity (3), equality case, (4)
   L3  every flip of every p=0 state: p(Uy)<=2; chi(x)=0 (n even): p(y)<=1; p(y)<=3 in all cases
   T4  every periodic state with p>=1 : 111 on cycle iff p>=1; (a),(b),(c), parity consequences, bound p*2^a <= M(2^a+1)
   ST  proof steps on these cycles, by following labelled short domains: jump interval exactly r+1; the gaps between
       consecutive jumps over one long domain have 2-part exactly r; lap identity (6)
   L8  every flip of p=0 state followed to its cycle: p there in {0,1,2}; reached iff n in W
   L9  (odd n) the chi-lowering flip of the proof */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
typedef uint32_t u;
static int n; static u MASK;
static u step(u x){ u y=0; for(int i=0;i<n;i++){ int c=((x>>((i+n-1)%n))&1)*4+((x>>i)&1)*2+((x>>((i+1)%n))&1); if((26>>c)&1) y|=1u<<((i+1)%n);} return y; } /* U = sigma F */
static u *T;
typedef struct{int c,p,s[32],d[32];}D;
static void dom(u x,D*o){ o->c=o->p=0; for(int j=0;j<n;j++) if(x>>j&1){ int g=1; while(!(x>>((j-g+2*n)%n)&1)) g++; if(g&1) o->s[o->c++]=j; }
  for(int i=0;i<o->c;i++){ int e=o->s[(i+1)%o->c]-o->s[i]; if(e<=0)e+=n; o->d[i]=e; if(e==1)o->p++; } }
static int B(u x,int j){return x>>(((j%n)+n)%n)&1;}
static int h111(u x){for(int i=0;i<n;i++) if(B(x,i)&&B(x,i+1)&&B(x,i+2)) return 1; return 0;}
static u rot(u x,int k){k%=n; return k?((x<<k)|(x>>(n-k)))&MASK:x;}
static int inW(int m){ if(m>=5&&m%3==2)return 1; for(int b=2;b<10;b++){long Bb=(1L<<b)*((1L<<b)+1); if(m%Bb==2&&m>2)return 1; if(m%Bb==1+Bb/2)return 1;} return 0;}
static long e[20]; static long cnt[20];
static void steps(u x0,int per,int a){ /* follow labelled shorts over several laps */
  int r=1<<a; D d; dom(x0,&d); int p=d.p,M=d.c-p; int pos[32],q=0; for(int i=0;i<d.c;i++) if(d.d[i]==1) pos[q++]=d.s[i];
  /* label long domains in cyclic order by index; keep sequence of labels: shorts 0..p-1, longs 100.. */
  int seq[32],len[32],c=d.c,ns=0,nl=0; for(int i=0;i<c;i++){len[i]=d.d[i]; seq[i]=len[i]==1?ns++:100+nl++;}
  int last[32]; long lastX[32]; int lastXby[32]; for(int i=0;i<32;i++){last[i]=-1;lastX[i]=-1;lastXby[i]=-1;}
  long first=-1,lap=-1; int X0=-1; long sumL=0; int S0=-1;
  int start=d.s[0]; u x=x0; long H=4L*(M+2)*(r+1)+4*r*n;
  for(long t=1;t<=H;t++){ u y=T[x]; int killed[32]; int s=start; int st[32]; for(int i=0;i<c;i++){st[i]=s%n; s+=len[i];}
    for(int i=0;i<c;i++) killed[i]=!(y>>st[i]&1);
    for(int i=0;i<c;i++){ int k=(i+1)%c; if(!killed[k]) continue; if(len[i]!=1||len[k]==1){e[5]++;return;}
      int S=seq[i],X=seq[k]-100;
      if(last[S]>=0&&t-last[S]!=r+1) e[5]++; last[S]=t; cnt[5]++;
      if(lastX[X]>=0){ long L=t-lastX[X]; if((L&-L)!=r) e[5]++; if(lastXby[X]!=(S+1)%p) e[5]++; }
      if(X0<0){X0=X;S0=S;first=t;} else if(X==X0&&lap<0){ sumL+=t-lastX[X]; if(S==S0){lap=t-first; if(lap!=(long)M*(r+1)||sumL!=lap) e[5]++; cnt[6]++;} }
      lastX[X]=t; lastXby[X]=S;
      int A=seq[i],b=len[i]; seq[i]=seq[k];len[i]=len[k];seq[k]=A;len[k]=b; if(k==0){ /* pair wraps: long i=c-1 now covers st[c-1].. ; first domain (short) begins at last old cell */ start=(st[0]+len[i]-1)%n; } }
    x=y; D z; dom(x,&z); if(z.c!=c){e[5]++;return;} s=start; for(int i=0;i<c;i++){int f=0; for(int j=0;j<c;j++) if(z.s[j]==s%n&&z.d[j]==len[i]) f=1; if(!f){e[5]++;return;} s+=len[i];} }
  if(lap<0) e[5]++; }
int main(int ac,char**av){ n=atoi(av[1]); MASK=n==32?~0u:(1u<<n)-1; u N=1u<<n; T=malloc(4ul*N); for(u x=0;x<N;x++)T[x]=step(x);
  uint8_t *img=calloc(N,1),*per=calloc(N,1); uint8_t *P=malloc(N);
  for(u x=0;x<N;x++){ D d,f; dom(x,&d); u y=T[x]; dom(y,&f); P[x]=d.p;
    if(x&&((d.c-n)&1)) e[2]++; if(f.c>d.c||f.p>d.p) e[2]++;
    if(d.c){ int kill[32]; int cov=0;
      for(int i=0;i<d.c;i++){ int nx=(i+1)%d.c; cov+=d.d[i]; for(int o=1;o<d.d[i];o++){ if(o&1){ if(B(x,d.s[i]+o)||B(y,d.s[i]+o)) e[1]++; } else if(B(y,d.s[i]+o)!=(B(x,d.s[i]+o)^B(x,d.s[i]+o-2))) e[1]++; }
        kill[nx]=(d.d[i]==1&&B(x,d.s[i]-1)); if(B(y,d.s[nx])!=!kill[nx]) e[1]++; if(kill[nx]&&!h111(x)) e[1]++; }
      if(cov!=n) e[1]++;
      if(!d.p){ if(h111(x)) e[7]++; if(f.p||f.c!=d.c||memcmp(f.s,d.s,sizeof(int)*d.c)) e[7]++; if(img[y]) e[7]++; img[y]=1; cnt[7]++; }
      if(f.c==d.c){ cnt[2]++; for(int i=0;i<d.c;i++){ int k=0,fo=-1; for(int o=0;o<d.d[i];o++){int z=(d.s[i]+o)%n; if(fo<0&&B(y,z))fo=z; for(int j=0;j<f.c;j++) if(f.s[j]==z){k++; if(z!=fo)e[2]++;}} if(k!=1)e[2]++; } }
      if(f.p==d.p) for(int i=0;i<d.c;i++){ int nx=(i+1)%d.c; if(d.d[i]==1&&kill[nx]){ cnt[3]++; if(d.d[nx]<3) e[2]++; for(int o=0;o<d.d[nx];o++) if(B(y,d.s[nx]+o)!=(o==d.d[nx]-1)) e[2]++; } }
    } }
  /* flips */
  long hit=0; 
  for(u x=0;x<N;x++) if(!P[x]){ D d; dom(x,&d); for(int j=0;j<n;j++){ u y=x^(1u<<j); cnt[4]++; if(P[y]>3||P[T[y]]>2) e[4]++; if(!d.c&&P[y]>1) e[4]++; if(P[y]==3)cnt[8]++; } }
  /* periodic states */
  uint8_t *st=calloc(N,1); for(u x0=0;x0<N;x0++) if(!st[x0]){ u x=x0; while(!st[x]){st[x]=1;x=T[x];} if(st[x]==1){u y=x; do{per[y]=1;y=T[y];}while(y!=x);} x=x0; while(st[x]==1){st[x]=2;x=T[x];} }
  memset(st,0,N); long cyc111=0;
  for(u x0=0;x0<N;x0++) if(per[x0]&&!st[x0]){ int w=0,pp=P[x0]; long L=0; D d; dom(x0,&d); int c0=d.c; int big=-1; u x=x0; do{st[x]=1; w|=h111(x); dom(x,&d); if(d.p!=pp||d.c!=c0) e[6]++; for(int i=0;i<d.c;i++) if(pp&&d.d[i]>1){ if(big<0) big=d.d[i]; if(big!=d.d[i]) e[6]++; } L++; x=T[x];}while(x!=x0);
     if(w!=(pp>0)) e[6]++; if(!pp) continue; cyc111++; int M=c0-pp,r=(big-1)/2,a=0; if(big<3||(r&(r-1))||M<1){e[6]++;continue;} while((1<<a)<r)a++;
     int ok=n==pp+M*big && (a?(M%r==0&&(M/r-pp)%2==0):pp%2==0) && pp*r<=M*(r+1); if(n%2==0) ok&=pp%2==0&&M%(2*r)==0; else ok&= a?(pp%2&&(M/r)%2):(M%2==1); 
     u z=x0; for(int i=0;i<=r;i++) z=T[z]; ok&= z==rot(x0,2*r+1); if(!ok) e[6]++; steps(x0,L,a); }
  /* Lemma 8, whole orbits: label p of the final cycle */
  uint8_t *fin=malloc(N); memset(fin,255,N); u *stk=malloc(4ul*(N>1<<20?1<<24:N+1)); for(u x0=0;x0<N;x0++) if(fin[x0]==255){ long k=0; u x=x0; while(fin[x]==255&&!per[x]){stk[k++]=x;x=T[x];} int v=per[x]?P[x]:fin[x]; while(k) fin[stk[--k]]=v; if(per[x0]) fin[x0]=v; }
  for(u x=0;x<N;x++) if(per[x]&&!P[x]) for(int j=0;j<n;j++){ int v=fin[x^(1u<<j)]; if(v){hit++; if(v>2)e[8]++;} }
  if((hit>0)!=inW(n)) e[8]++;
  if(n&1) for(u x=0;x<N;x++) if(P[x]){ D d,f; dom(x,&d); for(int i=0;i<d.c;i++) if(d.d[i]==1){ dom(x^(1u<<d.s[i]),&f); if(f.c!=d.c-2) e[9]++; cnt[9]++; } }
  printf("n=%2d violations L1 %ld cor %ld L2 %ld L3 %ld T4 %ld steps %ld L8 %ld L9 %ld | cycles with 111: %ld, equality cases %ld, (4) cases %ld, flips %ld (p(y)=3: %ld), jumps followed %ld, laps %ld, flips p=0 -> 111: %ld, W: %d\n",n,e[1],e[7],e[2],e[4],e[6],e[5],e[8],e[9],cyc111,cnt[2],cnt[3],cnt[4],cnt[8],cnt[5],cnt[6],hit,inW(n)); }
