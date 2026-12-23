/* thm2.c -- verifying session.  Own code.  Rule 122, even n = 4..124, states as 128-bit words.
 * Tests, for every such n:
 *  T2   Theorem 2 for 0 <= t <= 8n: F^t(T) against the doubled rule-90 state A_t = L^(t+1) e_0 on n+2 cells
 *  C3a  F^(m-1)(D_n) = F^(m-1)(T)
 *  R3   the formula of Lemma R3 (PROOF_154.md) for 0 <= t <= m-1, with R_s computed on Z (no wrap, array)
 *  C3b  the orbit of T meets 0 within 8n steps iff n+2 is a power of two, and then first at t = m
 *  C3c  F^t(T) periodic iff t >= 2^(a-1)-1, for t = threshold-1 and t = threshold, by Brent with a step limit
 *       (value 1 = both as claimed, 0 = contradiction, -1 = step limit reached)
 *  P5   n >= 8, n+2 no power of two, n = 2 (mod 4): the state at t_1 = 2^a-2 is one run of 2^(a+1)-1 ones, the state
 *       at t_2 = 2^(a+1)-3 has 101 at the cell 0; 4 | n: T and F(T) carry the codes as in the proof
 *  SP   the two special cases after Corollary 3 (n = 2^k: F^(m-1)(T) = sigma^m T; n = 2^k+2: F^(m-3)(T) = complement
 *       of sigma^m T and F^(m-2)(T) = sigma^m F(T)); value -1 = n not of that form
 */
#include <stdio.h>
#include <stdint.h>
typedef unsigned __int128 W;
static int n,m; static W mask;
static inline W bit(int i){ return ((W)1)<<i; }
static inline W rl(W x){ return ((x<<1)|(x>>(n-1)))&mask; }
static inline W rr(W x){ return ((x>>1)|(x<<(n-1)))&mask; }
static inline W rotk(W x,int k){ k%=n; return k?(((x<<k)|(x>>(n-k)))&mask):x; }
static W F(W x){ W y=0; for(int i=0;i<n;i++){ int a=(int)((x>>((i+n-1)%n))&1), b=(int)((x>>i)&1), c=(int)((x>>((i+1)%n))&1); if((122>>(4*a+2*b+c))&1) y|=bit(i);} return y; } /* from the rule number */
static inline W Ffast(W x){ W A=rl(x),C=rr(x); return ((~x&(A|C))|(x&(A^C)))&mask; }
static int cell(int j){ return ((j%n)+n)%n; }
static int codes(W x){ int r=0; for(int i=0;i<n;i++){ int a=(int)((x>>((i+n-1)%n))&1), b=(int)((x>>i)&1), c=(int)((x>>((i+1)%n))&1); r|=1<<(4*a+2*b+c);} return r; }
static int periodic(W z,uint64_t cap){ W tort=z,hare=Ffast(z); uint64_t power=1,lam=1,steps=1; if(hare==z) return 1;
  while(tort!=hare){ if(power==lam){ tort=hare; power<<=1; lam=0; } hare=Ffast(hare); lam++; steps++; if(hare==z) return 1; if(steps>cap) return -1; } return 0; }
int main(void){
  printf("n a T2 C3a R3 C3b C3c P5 SP\n"); int bad=0;
  for(n=4;n<=124;n+=2){ m=n/2; mask=(n==128)?~(W)0:(bit(n)-1);
    int n2=n+2; W m2=bit(n2)-1; W T=bit(n-1)|bit(0)|bit(1), codd=0; for(int i=1;i<n;i+=2) codd|=bit(i); W Dn=codd|bit(0);
    int a=0; while(((n2>>a)&1)==0) a++; int pw=((n2&(n2-1))==0);
    /* T2 */
    int t2=1; { W A=bit(0), x=T; for(int t=0;t<=8*n;t++){ A=(((A<<1)|(A>>(n2-1)))^((A>>1)|(A<<(n2-1))))&m2; W pred=0;
        for(int j=-m+1;j<=m;j++){ int aj=j<0?-j:j; int idx=((aj-(t+1))%2==0)?aj:aj+1; if((A>>idx)&1) pred|=bit(cell(j)); }
        if(pred!=x) t2=0; if(Ffast(x)!=F(x)) t2=0; x=F(x); } }
    /* C3a */
    int c3a; { W x=T,y=Dn; for(int t=0;t<m-1;t++){ x=F(x); y=F(y);} c3a=(x==y); }
    /* R3: R_s on Z, s <= m, positions -m-2..m+2 */
    int r3=1; { static int R[2][300]; int off=140; for(int i=0;i<300;i++) R[0][i]=0; R[0][off]=1; int cur=0; W x=Dn;
      for(int t=0;t<=m-1;t++){ int nx=1-cur; for(int i=1;i<299;i++) R[nx][i]=R[cur][i-1]^R[cur][i+1]; R[nx][0]=R[nx][299]=0; cur=nx; /* R[cur] = R_(t+1) */
        for(int j=-m+1;j<=m;j++){ int aj=j<0?-j:j; int v; if((aj-(t+1))%2==0){ if(aj<=t+1) v=R[cur][off+aj]; else v=1; } else v=R[cur][off+aj+1];
          if(v!=(int)((x>>cell(j))&1)) r3=0; }
        x=F(x); } }
    /* C3b */
    int c3b; { W x=T; int first=-1; for(int t=0;t<=8*n && first<0;t++){ if(x==0) first=t; x=Ffast(x);} c3b=pw?(first==m):(first<0); }
    /* C3c */
    int c3c; { int thr=(1<<(a-1))-1; W x=T; for(int t=0;t<thr-1;t++) x=Ffast(x); int p0=1,p1;
      if(thr>=1){ p0=periodic(x,1u<<24); x=Ffast(x); } p1=periodic(x,1u<<24);
      if(thr>=1) c3c=(p0<0||p1<0)?-1:(p0==0&&p1==1); else c3c=(p1<0)?-1:(p1==1); }
    /* P5 */
    int p5=-1; if(n>=8 && !pw){ if(n%4==0){ W FT=Ffast(T); p5=((codes(T)&0xDB)==0xDB) && ((FT>>cell(-1))&1) && !((FT)&1) && ((FT>>1)&1) && FT==(bit(cell(-2))|bit(cell(-1))|bit(1)|bit(2)); }
      else { int t1=(1<<a)-2, t2_=(1<<(a+1))-3; W x=T; for(int t=0;t<t1;t++) x=Ffast(x); W want=0; for(int j=-((1<<a)-1);j<=(1<<a)-1;j++) want|=bit(cell(j));
        p5=(x==want) && ((codes(x)&0xDB)==0xDB); for(int t=t1;t<t2_;t++) x=Ffast(x); p5=p5 && ((x>>cell(-1))&1) && !(x&1) && ((x>>1)&1); } }
    /* SP */
    int sp=-1; if((n&(n-1))==0){ W x=T; for(int t=0;t<m-1;t++) x=Ffast(x); sp=(x==rotk(T,m)); }
    else if(n>=10 && (((n-2)&(n-3))==0)){ W x=T; for(int t=0;t<m-3;t++) x=Ffast(x); int s1=(x==((~rotk(T,m))&mask)); x=Ffast(x); sp=s1 && (x==rotk(Ffast(T),m)); }
    printf("%d %d %d %d %d %d %d %d %d\n",n,a,t2,c3a,r3,c3b,c3c,p5,sp);
    if(!t2||!c3a||!r3||!c3b||c3c==0||p5==0||sp==0) bad++; }
  printf("ring sizes with a failed test: %d\n",bad); return 0; }
