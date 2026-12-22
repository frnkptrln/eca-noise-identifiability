/* states30.c -- what PROOF_30.md says about every state of a ring of n cells.  usage: states30 n   (n <= 26)
 * (1); (2) block by block; codes against blocks; Lemma 3(a) with its two special cases; Lemma 3(b); p(x + e_j) = n for 0, the alternating states, the states of Q (n >= 10) and the rotations of w, every cell j;
 * the fixed points; the images of Q and w as Section 2 states them. */
#include "r30.h"
static long bad=0;
#define FAIL(w,x) do{ if(bad<20) printf("FAIL %s n=%d x=%llx\n",w,n,(unsigned long long)(x)); bad++; }while(0)
#define B(x,i) (int)((x)>>((((i)%n)+n)%n)&1)
static u64 rep(const char*w){ int k=strlen(w); u64 x=0; for(int i=0;i<n;i++) if(w[i%k]=='1') x|=1ULL<<i; return x; }
int main(int argc,char**argv){ (void)argc; ring(atoi(argv[1])); long N=MASK+1; uint8_t*cnt=calloc(N,1); if(F(0)!=0||F(MASK)!=0) FAIL("constant",0);
    long half=0,nb=0,ones=0,maxpre=0,fixed=0; u64 E=rep("10"),O=rep("01"); int ev=!(n&1);
    for(u64 x=0;x<=MASK;x++){ u64 y=F(x); fixed+=y==x; if(cnt[y]<255) cnt[y]++; if(cnt[y]>maxpre) maxpre=cnt[y];
        for(int i=0;i<n;i++) if(B(y,i)!=((B(x,i-1)+(B(x,i)||B(x,i+1)))&1)) { FAIL("(1)",x); break; }
        int px=per(x);
        if(y==0){ if(x&&x!=MASK) FAIL("F x = 0",x); }
        else if(y==MASK){ ones++; int o=0; for(int i=0;i<3;i++) o+=B(x,i); if(n%3||px!=3||o!=1) FAIL("F x = 1",x); }
        else { int py=per(y); if(py!=px&&2*py!=px) FAIL("Lemma 3(a)",x); half+=2*py==px; }
        if(ev&&(y==E||y==O)&&x!=y) FAIL("Lemma 3(b)",x);
        if(x&&x!=MASK){ int s=0; while(!(B(x,s)&&!B(x,s-1))) s++; int c=0; for(int i=s;i<s+n;){ int a=0,b=0; while(B(x,i+a)) a++; while(b<n&&!B(x,i+a+b)) b++; nb++;
                for(int j=0;j<a+b;j++){ int w= j<a? j==0 : (b==1? 0 : (j==a||j==a+b-1)); if(B(y,i+j)!=w) FAIL("(2)",x); }
                if(b>=2) c|=1<<1|1<<4;
                if(a>=2) c|=1<<3|1<<6;
                if(a==1) c|=1<<2;
                if(b==1) c|=1<<5;
                if(b>=3) c|=1;
                if(a>=3) c|=1<<7;
                i+=a+b; }
            if(c!=codes(x)) FAIL("codes and blocks",x); } }
    if(n%3==0&&ones!=3) FAIL("three states with F x = 1",ones);
    if(n%3&&ones) FAIL("F x = 1 only if 3 | n",ones);
    long want=1+(ev?2:0); if(fixed!=want) FAIL("fixed points",fixed);
    long fl=0; for(int j=0;j<n&&n>=4;j++){ if(per(1ULL<<j)!=n) FAIL("flip of 0",j); fl++; if(ev){ if(per(E^1ULL<<j)!=n||per(O^1ULL<<j)!=n) FAIL("flip, alternating",j); fl+=2; } }
    if(ev&&(F(E)!=E||F(O)!=O)) FAIL("alternating",E);
    if(n%5==0){ u64 q=rep("11100"); if(F(q)!=rot(q,3)||per(q)!=5) FAIL("Q",q); for(int t=0;t<5;t++) for(int j=0;j<n&&n>=10;j++){ fl++; if(per(rot(q,t)^1ULL<<j)!=n) FAIL("flip, Q",j); } }
    if(n%12==0){ u64 w=rep("111110000100"); if(F(w)!=rot(w,8)||per(w)!=12||F(F(F(w)))!=w) FAIL("w",w); int d[13]={0}; for(int t=0;t<12;t++){ d[__builtin_popcountll((w^rot(w,t))&0xFFF)]++; for(int j=0;j<n;j++){ fl++; if(per(rot(w,t)^1ULL<<j)!=n) FAIL("flip, w",j); } } printf("   w and its rotations differ in"); for(int i=1;i<13;i++) if(d[i]) printf(" %d",i); printf(" of 12 cells\n"); }
    printf("n=%d: states %ld, blocks %ld, period halved %ld, F x = 1 for %ld states, fixed points %ld, largest number of preimages %ld, flips of the special states %ld, failures %ld\n",n,N,nb,half,ones,fixed,maxpre,fl,bad); return bad!=0; }
