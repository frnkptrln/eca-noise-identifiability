/* Lemma 2 for EVERY admissible picture (Section 3), not only for those that occur along orbits; and Lemma 3 for every state that has a picture with N balls, n > 3N.
   The step of a picture is written from the text of the lemma: the table for the Z-intervals, the rule for the balls, the cases (i), (ii), (iii), and the removal of
   the full intervals.  The result is compared with the rule itself.            usage: ./pictures lemma2 NMIN NMAX   |   ./pictures lemma3 NBALLS NMIN NMAX   |   ./pictures minballs NMIN NMAX   |   ./pictures inside NMIN NMAX [NBALLS]   |   ./pictures random COUNT */
#include "rule37.h"
enum {O,E_,B,L,R};                                       /* type of an interval; the Z-types are e, B, L, R */
typedef struct { int N; int P[70]; int ty[70]; } Pic;    /* P[0..N-1], P[k+N]=P[k]+n; ty[k] is the type of the interval between P[k] and P[k+1] */
static inline int pos(const Pic*p,int k){ int q=0; while(k<0){k+=p->N;q-=n;} while(k>=p->N){k-=p->N;q+=n;} return p->P[k]+q; }
static inline int typ(const Pic*p,int k){ k%=p->N; if(k<0)k+=p->N; return p->ty[k]; }
static inline int dis(const Pic*p,int k){ return pos(p,k+1)-pos(p,k); }
static int fail(const char*s,const Pic*p,u64 x){ printf("FAILURE %s: n=%d N=%d x=",s,n,p->N); pr(x); printf(" P,type:"); for(int k=0;k<p->N;k++) printf(" %d%c",p->P[k],"OeBLR"[p->ty[k]]); puts(""); exit(1); }
/* the state of a picture; checks that every cell lies in exactly one interval and that the picture is admissible (distances, types, (2), alternation) */
static u64 state(const Pic*p,int strict){ u64 x=0,seen=0; int cnt=0;
  for(int k=0;k<p->N;k++){ int d=dis(p,k),t=typ(p,k),a=pos(p,k); if((t==O)==(typ(p,k+1)==O)) fail("alternation",p,0);
    if(t==O){ if(d<1) fail("O distance",p,0); for(int i=1;i<d;i++){ int c=((a+i)%n+n)%n; if(seen>>c&1) fail("cell twice",p,0); seen|=1ull<<c; cnt++; x|=1ull<<c; } }
    else { if(d<0||(t==B&&d!=2)||(t==L&&d!=1)||(t==R&&d!=1)) fail("Z distance",p,0); if(t==E_&&d==0&&(strict||dis(p,k-1)==1||dis(p,k+1)==1)) fail("(2) or a type e with distance 0",p,0);
      for(int i=0;i<=d;i++){ int c=((a+i)%n+n)%n; if(seen>>c&1) fail("cell twice",p,0); seen|=1ull<<c; cnt++; int one=(t==B&&i==1)||(t==L&&i==1)||(t==R&&i==0); if(one) x|=1ull<<c; } } }
  if(cnt!=n||seen!=M) fail("cells not covered",p,0); return x; }
static long nfull,nmulti,nempty,nN2,ncase[4],nones;
/* one step as the text of Lemma 2 says; returns 0 if all balls are removed (then F x should be 1) */
static int step(const Pic*p,Pic*q){ u64 x=state(p,0); int N=p->N; int np[70],nt[70],full[70]; u64 y=0,known=0; memset(full,0,sizeof full);
  for(int k=0;k<N;k++) np[k]=0;
  for(int k=0;k<N;k++) if(typ(p,k)!=O){ int t=typ(p,k),d=dis(p,k),l=pos(p,k),r=pos(p,k+1); int a=cel(x,l-1),b=cel(x,r+1),nl,nr;
      if(dis(p,k-1)>1&&a!=1) fail("a",p,x); if(dis(p,k+1)>1&&b!=1) fail("b",p,x);
      if(t==E_&&d==0){ if(a!=1||b!=1) fail("a=b=1",p,x); nl=nr=1; } else if(t==E_){ nl=1-a; nr=1-b; } else if(t==B){ nl=a; nr=b; } else if(t==L){ nl=a; nr=1-b; } else { nl=1-a; nr=b; }
      for(int i=0;i<=d;i++){ int c=((l+i)%n+n)%n; int v= i==0?nl: i==d?nr:1; if(v) y|=1ull<<c; known|=1ull<<c; }        /* the table */
      int Lpush=dis(p,k-1)>1&&nl==1, Rpush=dis(p,k+1)>1&&nr==1;
      if(Lpush!=(dis(p,k-1)>1&&(t==B||t==L||(t==E_&&d==0)))) fail("types that push left",p,x); if(Rpush!=(dis(p,k+1)>1&&(t==B||t==R||(t==E_&&d==0)))) fail("types that push right",p,x);
      if(Lpush) np[k]-=1; if(Rpush) np[(k+1)%N]+=1; }
  /* (3) */
  for(int k=0;k<N;k++){ int mv=np[k],mv1=np[(k+1)%N]; if(mv<-1||mv>1) fail("(3) move",p,x); if(mv==-1&&dis(p,k)>2) fail("(3) left",p,x); if(mv1==1&&dis(p,k)>2) fail("(3) right",p,x); }
  /* O-intervals */
  for(int k=0;k<N;k++) if(typ(p,k)==O){ int d=dis(p,k),l=pos(p,k),r=pos(p,k+1),ml=np[k]==1,mr=np[(k+1)%N]==-1; if(np[k]==-1||np[(k+1)%N]==1) fail("moves of an O-interval",p,x);
      for(int i=1;i<d;i++) known|=1ull<<(((l+i)%n+n)%n);
      if(d>=3){ ncase[1]++; nt[k]=E_; if(d-ml-mr<1) fail("(i) distance",p,x); }
      else if(d==2){ ncase[2]++; int keep=!cel(x,l)&&!cel(x,r); if(keep){ y|=1ull<<(((l+1)%n+n)%n); if(ml&&mr) full[k]=1; else nt[k]= ml?R: mr?L:B; } else { if(ml&&mr) fail("(ii) both moved",p,x); nt[k]=E_; } }
      else { ncase[3]++; nempty++; if(ml||mr) fail("(iii) moved",p,x); int u=(y>>((l%n+n)%n))&1,v=(y>>((r%n+n)%n))&1; if(u&&v) full[k]=1; else nt[k]= u?R: v?L:E_; } }
    else nt[k]=O;
  if(known!=M) fail("cells",p,x); if(y!=F(x)) fail("the symbols of the table and of (i)-(iii) are not F x",p,x);
  int nf=0; for(int k=0;k<N;k++) nf+=full[k]; if(nf){ nfull++; if(nf>1) nmulti++; }
  /* remove the balls k and k+1 of every full interval k */
  char gone[70]={0}; for(int k=0;k<N;k++) if(full[k]){ if(gone[k]||gone[(k+1)%N]) fail("two full intervals share a ball",p,x); gone[k]=gone[(k+1)%N]=1; }
  q->N=0; for(int k=0;k<N;k++) if(!gone[k]){ q->P[q->N]=p->P[k]+np[k]; int kk=k; if(nt[k]==O&&!full[k]){ q->ty[q->N]=O; } else q->ty[q->N]=nt[k]; (void)kk; q->N++; }
  /* the interval that begins at a ball that stays: a Z-interval as it is, or an O-interval, prolonged over the removed full ones */
  if(q->N==0){ if(F(x)!=M) fail("all balls removed but F x is not 1",p,x); nones++; return 0; }
  if(q->N%2) fail("odd number of balls",p,x); if(q->N>N) fail("more balls",p,x);
  if(state(q,1)!=F(x)) fail("the new picture is not a picture of F x",p,x);
  if(q->N==N) for(int k=0;k<N;k++) if((typ(p,k)==O)!=(typ(q,k)!=O)) fail("roles",p,x);
  return 1; }
/* all pictures with P[0]=0; the interval 0 is a Z-interval or an O-interval */
static long npic; static int want3; static int *least;   /* least[x] = least number of balls in a picture of x (mode minballs) */ static long n3,nbad; static int curN;
/* the inside of the proof of Lemma 3: follow the pictures until they repeat with the same numbering, P_k(t+per) = P_k(t) + j n; then
   n > 3N: j = 0, two neighbouring balls that never move at a distance of at least 4, the state quiet;
   any n: if there are two such balls, the state is quiet (step (c), which does not use n > 3N);
   j = 0 at any n: between two balls that never move with h >= 1 moving ones between them: M_i <= M_(i-1) + 3 and the distance is less than 3(h+1) (step (b)) */
static int inside; static long icount[8];
static int samepic(const Pic*a,const Pic*b,int*j){ if(a->N!=b->N) return 0; int d=b->P[0]-a->P[0]; if(d%n) return 0; for(int k=0;k<a->N;k++) if(a->ty[k]!=b->ty[k]||b->P[k]-a->P[k]!=d) return 0; *j=d/n; return 1; }
static void look(const Pic*p0){ Pic a=*p0,b; long pw=1,l=0; Pic ref=a; int j=0; while(1){ if(!step(&a,&b)) { icount[0]++; return; } a=b; l++; if(samepic(&ref,&a,&j)) break; if(l==pw||a.N!=ref.N){ ref=a; if(l==pw) pw*=2; l=0; } if(state(&a,1)==0){ icount[0]++; return; } }
  int N=a.N; long per=l; int mn[70],mx[70]; for(int k=0;k<N;k++) mn[k]=mx[k]=a.P[k]; Pic c=a; for(long t=0;t<per;t++){ step(&c,&b); c=b; for(int k=0;k<N;k++){ if(c.P[k]<mn[k]) mn[k]=c.P[k]; if(c.P[k]>mx[k]) mx[k]=c.P[k]; } }
  int nf=0; for(int k=0;k<N;k++) nf+=(j==0&&mn[k]==mx[k]); u64 x=state(&a,1); int q=cyclequiet(x);
  int ok=0; if(!j) for(int k=0;k<N;k++) if(mn[k]==mx[k]&&mn[(k+1)%N]==mx[(k+1)%N]&&dis(&a,k)>=4) ok=1;
  if(ok&&!q) fail("(c)",&a,x);                                   /* step (c) by itself: it does not use n > 3N */
  if(ok&&n<=3*N) icount[7]++;
  if(n>3*N){ icount[1]++; if(j) fail("s is not 0",&a,x); if(!ok) fail("(b)",&a,x); if(!q) fail("(c)",&a,x); }
  else if(q) icount[2]++; else if(j) icount[3]++; else if(!nf) icount[4]++; else { icount[5]++;
      for(int k=0;k<N;k++) if(mn[k]==mx[k]&&mn[(k+1)%N]!=mx[(k+1)%N]){ int h=0; while(mn[(k+h+1)%N]!=mx[(k+h+1)%N]) h++; int D=pos(&a,k+h+1)-pos(&a,k); if(D>=3*(h+1)) fail("(b), the distance",&a,x);
          for(int i=1;i<=h;i++){ int A=mx[(k+i)%N]+(k+i>=N?n:0),B0=mx[(k+i-1)%N]+(k+i-1>=N?n:0); if(A>B0+3) fail("(b), M_i",&a,x); } icount[6]++; } } }
static void visit(Pic*p){ npic++;
  if(inside){ look(p); return; }
  if(least){ u64 x=state(p,0); for(int i=0;i<n;i++){ if(p->N<least[x]) least[x]=p->N; x=lft(x); } return; }
  if(!want3){ Pic q; if(p->N==2) nN2++; step(p,&q); }
  else { u64 x=state(p,0); u64 z=endstate(x); n3++; if(!cyclequiet(z)){ nbad++; fail("Lemma 3",p,x); } } }
static void rec(Pic*p,int k,int rest,int par){ int N=curN; int isO=(k+par)&1;                /* par=0: interval 0 is Z */
  if(k==N){ if(rest) return; for(int i=0;i<N;i++) if(p->ty[i]==E_&&dis(p,i)==0&&(dis(p,i-1)==1||dis(p,i+1)==1)) return; visit(p); return; }
  for(int d=isO?1:0;d<=rest;d++){ if(k<N-1) p->P[k+1]=p->P[k]+d; else if(d!=rest) continue;
    if(isO){ p->ty[k]=O; rec(p,k+1,rest-d,par); } else { p->ty[k]=E_; rec(p,k+1,rest-d,par); if(d==2){ p->ty[k]=B; rec(p,k+1,0+rest-d,par); } if(d==1){ p->ty[k]=L; rec(p,k+1,rest-d,par); p->ty[k]=R; rec(p,k+1,rest-d,par); } } } }
int main(int ac,char**av){ selftest(); if(!strcmp(av[1],"lemma2")){ for(int k=atoi(av[2]);k<=atoi(av[3]);k++){ setn(k); npic=nfull=nmulti=nempty=nN2=nones=0; memset(ncase,0,sizeof ncase);
      for(curN=2;curN<=2*k;curN+=2) for(int par=0;par<2;par++){ Pic p; p.N=curN; p.P[0]=0; rec(&p,0,n,par); }
      printf("n=%d: %ld pictures (all with a ball at the cell 0), one step of each: 0 failures; O-intervals in case (i) %ld, (ii) %ld, (iii) %ld; a full interval in %ld, several at once in %ld; all balls removed, F x = 1: %ld; pictures with N = 2: %ld\n",k,npic,ncase[1],ncase[2],ncase[3],nfull,nmulti,nones,nN2); fflush(stdout); } }
  else if(!strcmp(av[1],"inside")){ inside=1; for(int k=atoi(av[2]);k<=atoi(av[3]);k++){ setn(k); npic=0; memset(icount,0,sizeof icount); int top=ac>4?atoi(av[4]):2*k; for(curN=2;curN<=top;curN+=2) for(int par=0;par<2;par++){ Pic p; p.N=curN; p.P[0]=0; rec(&p,0,n,par); }
      printf("n=%d, N <= %d: %ld pictures; end in a constant state %ld; at the end n > 3N: %ld (s = 0, two neighbouring fixed balls at a distance >= 4, quiet, in all); n <= 3N: quiet %ld, not quiet with s != 0 %ld, with s = 0 and no fixed ball %ld, with s = 0 and a fixed ball %ld (moving balls between fixed ones: %ld times, the inequalities of (b) hold); two such balls also for n <= 3N in %ld cases, quiet in all\n",k,top,npic,icount[0],icount[1],icount[2],icount[3],icount[4],icount[5],icount[6],icount[7]); fflush(stdout); } }
  else if(!strcmp(av[1],"random")){ /* Lemma 3 on random pictures with many balls and little room: n = 3N+1 .. 3N+6 */ srand48(37); want3=1; long cnt=atol(av[2]);
      for(int N=8;N<=20;N+=2) for(int k=3*N+1;k<=3*N+6&&k<=64;k++){ setn(k); npic=n3=0; while(n3<cnt){ Pic p; p.N=N; p.P[0]=0; int par=lrand48()&1,d[70]; for(int i=0;i<N;i++) d[i]=(i+par)&1; int rest=n; for(int i=0;i<N;i++) rest-=d[i]; int mode=lrand48()%3; while(rest>0){ int i=lrand48()%N; if(mode==1&&d[i]>=3&&lrand48()%8) continue; if(mode==2&&lrand48()%2) i=0; d[i]++; rest--; }
          for(int i=0;i<N;i++){ if(i<N-1) p.P[i+1]=p.P[i]+d[i]; p.ty[i]=((i+par)&1)?O:(d[i]==1&&lrand48()%2)?(lrand48()%2?L:R):(d[i]==2&&lrand48()%2)?B:E_; }
          int ok=1; for(int i=0;i<N;i++) if(p.ty[i]==E_&&dis(&p,i)==0&&(dis(&p,i-1)==1||dis(&p,i+1)==1)) ok=0; if(!ok) continue; visit(&p); }
        printf("N=%d balls, n=%d = 3N+%d: %ld random pictures, the orbit ends on a quiet cycle in all of them\n",N,k,k-3*N,n3); fflush(stdout); } }
  else if(!strcmp(av[1],"minballs")){ for(int k=atoi(av[2]);k<=atoi(av[3]);k++){ setn(k); least=malloc((M+1)*sizeof(int)); for(u64 x=0;x<=M;x++) least[x]=9999;
      for(curN=2;curN<=2*k;curN+=2) for(int par=0;par<2;par++){ Pic p; p.N=curN; p.P[0]=0; rec(&p,0,n,par); } for(u64 x=1;x<M;x++) printf("%d %llu %d\n",k,(unsigned long long)x,least[x]); free(least); } }
  else { want3=1; curN=atoi(av[2]); for(int k=atoi(av[3]);k<=atoi(av[4]);k++){ if(k<=3*curN) continue; setn(k); npic=n3=nbad=0; for(int par=0;par<2;par++){ Pic p; p.N=curN; p.P[0]=0; rec(&p,0,n,par); }
      printf("N=%d balls, n=%d > 3N: %ld pictures (a ball at the cell 0), the orbit of the state ends on a quiet cycle in all of them\n",curN,k,n3); fflush(stdout); } } }
