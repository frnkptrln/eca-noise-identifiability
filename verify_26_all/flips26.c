/* flips26.c -- Lemma 8 beyond the enumeration of all states: every single flip of every state with p = 0, one state for every class
 * under rotation, for 5 <= n <= 60.  Domain states are built from odd lengths >= 3 (first source at the cell 0) and all values of the
 * free cells; a class is kept if x is the least of its rotations that have a source at the cell 0.  For even n also all states with
 * all ones on even cells.  Every flipped state is followed under U until p = 0 (then it stays 0: Corollary) or until it comes back.
 * The flips that end on a cycle with p >= 1 are also counted over all rotations of x with a one at the cell 0; that is the count in the
 * author's out/edges.txt.
 * usage: flips26 n [part parts] */
#include "rule26.h"
static long ones0=0,nstates=0,nflip=0,npos=0,hit=0,steps=0,maxst=0,part=0,parts=1,cnt=0; static int maxp=0; static long byp[8];
static void orbit(u64 x,int j){
    u64 y=x^(1ULL<<j); int c,p; nflip++; chip(y,&c,&p); if(!p) return; npos++;
    u64 slow=y; long pw=1,lam=0,t=0;
    for(;;){ y=U(y); t++; chip(y,&c,&p); if(t==1&&p>maxp) maxp=p; if(!p) break; lam++; if(y==slow){ hit++; byp[p&7]++; int k=1; while(rot(x,k)!=x) k++; ones0+=(long)__builtin_popcountll(x)*k/n;
            if(hit==1){ printf("   first witness: "); for(int i=0;i<n;i++) putchar('0'+(int)(x>>i&1)); printf(", flip of cell %d, chi %d, p %d on the cycle\n",j,c,p); }
            break; }
        if(lam==pw){ slow=y; pw*=2; lam=0; } }
    steps+=t; if(t>maxst) maxst=t;
}
static void state(u64 x){
    Dom D; dom(x,&D); for(int i=1;i<D.c;i++) if(rot(x,n-D.s[i])<x) return;
    if((cnt++)%parts!=part) return;
    if(D.p||D.c<1){ puts("FAIL enumeration"); exit(1); }
    nstates++; for(int j=0;j<n;j++) orbit(x,j);
}
static void rec(int pos,u64 x){
    if(pos==n){ state(x); return; }
    for(int d=3;pos+d<=n;d+=2){ if(n-pos-d==1||n-pos-d==2) continue; int r=(d-1)/2;
        for(u64 z=0;z<(1ULL<<r);z++){ u64 y=x|1ULL<<pos; for(int k=1;k<=r;k++) if(z>>(k-1)&1) y|=1ULL<<(pos+2*k); rec(pos+d,y); } }
}
int main(int argc,char**argv){
    ring(atoi(argv[1])); if(argc>3){ part=atol(argv[2]); parts=atol(argv[3]); }
    rec(0,0); long dstates=nstates;
    long e=0; if(!(n&1)&&part==0) for(u64 z=0;z<(1ULL<<(n/2));z++){ u64 x=0; for(int i=0;i<n/2;i++) if(z>>i&1) x|=1ULL<<(2*i); int least=1; for(int k=2;k<n&&least;k+=2) if(rot(x,k)<x) least=0; if(!least) continue; e++; for(int j=0;j<n;j++) orbit(x,j); }
    printf("n=%d part %ld/%ld: classes of domain states %ld, of states on one parity %ld, flips %ld, with p>=1 directly after %ld; end on a cycle with p>=1: %ld (p=1: %ld, p=2: %ld, other: %ld), counted over all rotations with a one at the cell 0: %ld; max p one step after %d; longest orbit followed %ld; n in W: %d %s\n",
        n,part,parts,dstates,e,nflip,npos,hit,byp[1],byp[2],hit-byp[1]-byp[2],ones0,maxp,maxst,inW(n),(hit>0)==inW(n)?"ok":(parts>1&&inW(n))?"(this part only)":"CONTRADICTION");
    return 0;
}
