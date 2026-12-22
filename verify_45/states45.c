/* states45.c -- what PROOF_45.md says about every state of a ring of n cells.  usage: states45 n   (n <= 26)
 * (1); (2) block by block and the images of the blocks; codes against blocks; (4); Lemma 3(a); Section 5: p(F x) = p(x)/2 iff the condition of the text; two states with the same image: the condition of Lemma 3.6 of the
 * paper in the form of the text, both directions; Lemma 3(b): the preimages of the states of A and B, and that no orbit enters them from outside; p(x + e_0) = n for the states with period 1 or 3. */
#include "r45.h"
static long bad=0;
#define FAIL(w,x) do{ if(bad<20) printf("FAIL %s n=%d x=%llx\n",w,n,(unsigned long long)(x)); bad++; }while(0)
#define B(x,i) (int)((x)>>((((i)%n)+n)%n)&1)
int main(int argc,char**argv){ (void)argc; ring(atoi(argv[1])); long N=MASK+1; uint32_t*pre=malloc(4*N); uint8_t*cnt=calloc(N,1); memset(pre,255,4*N);
    if(F(0)!=MASK||F(MASK)!=0) FAIL("constant",0);
    long half=0,coll=0,nb=0,maxpre=0; u64 E=0x5555555555555555ULL&MASK,O=E<<1&MASK; int ev=!(n&1);
    for(u64 x=0;x<=MASK;x++){ u64 y=F(x);
        for(int i=0;i<n;i++) if(B(y,i)!=((B(x,i-1)+(B(x,i)||!B(x,i+1)))&1)) { FAIL("(1)",x); break; }
        int px=per(x),py=per(y); if(py!=px&&2*py!=px) FAIL("Lemma 3(a)",x);
        int cond=0; if(ev&&(x==E||x==O)) cond=1; if(ev&&px%2==0&&((x&E)==0||(x&O)==0)){ u64 Q=(x&O)==0?E:O; int c=1; for(int i=0;i<n;i++) if(Q>>i&1&&B(x,i+px/2)==B(x,i)) c=0; if(c) cond=1; }
        if((2*py==px)!=cond) FAIL("Section 5, half",x); half+=2*py==px;
        /* preimages: collisions of x with the earlier states with the same image */
        if(cnt[y]<255) cnt[y]++; if(cnt[y]>maxpre) maxpre=cnt[y];
        if(x&&x!=MASK){ int s=0; while(!(B(x,s)&&!B(x,s-1))) s++; int c=0; for(int i=s;i<s+n;){ int a=0,b=0; while(B(x,i+a)) a++; while(b<n&&!B(x,i+a+b)) b++; nb++;
                for(int j=0;j<a+b;j++){ int w= j<a? j==0 : (b==1? 1 : (j>a&&j<a+b-1)); if(B(y,i+j)!=w) FAIL("(2)",x); }
                if(b>=2) c|=1<<1|1<<4;
                if(a>=2) c|=1<<3|1<<6;
                if(a==1) c|=1<<2;
                if(b==1) c|=1<<5;
                if(b>=3) c|=1;
                if(a>=3) c|=1<<7;
                i+=a+b; }
            if(c!=codes(x)) FAIL("codes and blocks",x); }
        else if(codes(x)!=(x?128:1)) FAIL("codes of a constant state",x);
        if(px==1||px==3){ if(n>=4&&per(x^1)!=n) FAIL("p(x+e_0)",x); } }
    /* all pairs with the same image: chain through the last state with this image */
    { uint32_t*next=malloc(4*N); for(u64 x=0;x<=MASK;x++){ u64 y=F(x); next[x]=pre[y]; pre[y]=x; } long pairs=0;
      for(u64 y=0;y<=MASK;y++) for(uint32_t a=pre[y];a!=0xffffffffu;a=next[a]) for(uint32_t b=next[a];b!=0xffffffffu;b=next[b]){ pairs++; u64 d=(u64)a^b; int ok= ev&&(((a&O)==0&&(b&O)==0&&d==E)||((a&E)==0&&(b&E)==0&&d==O)||(d==MASK&&(a==E||a==O))); if(!ok) FAIL("collision of another kind",a); }
      long want=0; if(ev){ for(u64 x=0;x<=MASK;x++) if((x&O)==0){ if(F(x)!=F(x^E)) FAIL("these collide",x); if(x<(x^E)) want++; } for(u64 x=0;x<=MASK;x++) if((x&E)==0){ if(F(x)!=F(x^O)) FAIL("these collide",x); if(x<(x^O)) want++; } if(F(E)!=F(O)) FAIL("alternating",E); want++; }
      if(pairs!=want) FAIL("number of colliding pairs",pairs); coll=pairs; free(next); }
    int nAB=0; if(n%3==0) for(int k=0;k<6;k++){ u64 z=0; for(int i=0;i<n;i++) if(k<3? (i+k)%3==2 : (i+k)%3!=0) z|=1ULL<<i; nAB++; if(per(z)!=3||cnt[z]!=1) FAIL("Lemma 3(b): one preimage",z); if(k<3){ if(F(z)!=z) FAIL("A fixed",z); } else if(F(z)==z||F(F(F(z)))!=z||per(F(z))!=3||codes(F(z))!=codes(z)) FAIL("B",z); }
    printf("n=%d: states %ld, blocks %ld, period halved %ld, colliding pairs %ld, largest number of preimages %ld, states of A and B %d, failures %ld\n",n,N,nb,half,coll,maxpre,nAB,bad); return bad!=0; }
