/* orbit45v.c -- the orbits of e_0 and 1 + e_0 for rule 45 on n cells (n <= 63): length of the cycle by Brent's method, then the exact time of entry with a second pointer; the states at which the period is halved
 * (counted by the condition of Section 5 of PROOF_45.md and, separately, by the least periods of x and F x); whether the two cycles are the same.   usage: orbit45v n [cap] */
#include "r45.h"
static int halves(u64 x){ /* condition of the text */ if(n&1) return 0; u64 E=0x5555555555555555ULL&MASK,O=E<<1&MASK; if(x==E||x==O) return 1; if((x&E)&&(x&O)) return 0; if(!x) return 0; int p=per(x); if(p&1) return 0; u64 Q=(x&O)?O:E; return ((x^rot(x,p/2))&Q)==Q; }
int main(int argc,char**argv){ ring(atoi(argv[1])); long cap=argc>2?atol(argv[2]):(long)4e10; u64 rep[2]={0,0}; long lam[2]={0,0},mu[2]={0,0}; int hv[2]={0,0},end[2]={0,0};
    for(int s=0;s<2;s++){ u64 x0= s? MASK^1 : 1, t=x0, h=F(x0); long pw=1,l=1,st=1; while(t!=h){ if(pw==l){ t=h; pw*=2; l=0; } h=F(h); l++; if(++st>cap){ printf("n=%d %s: no cycle within %ld steps\n",n,s?"1+e_0":"e_0",cap); return 3; } }
        lam[s]=l; u64 a=x0,b=x0; for(long i=0;i<l;i++) b=F(b);
        long m=0; while(a!=b){ if(((a&0x5555555555555555ULL&MASK)==0||(a&0xAAAAAAAAAAAAAAAAULL&MASK)==0)){ int c=halves(a), d=2*per(F(a))==per(a); if(c!=d) { printf("CONTRADICTION at %llx\n",(unsigned long long)a); return 1; } hv[s]+=c; } a=F(a); b=F(b); m++; }
        mu[s]=m; rep[s]=a; end[s]= a==0||a==MASK;
        /* the least state of the cycle as its name */
        u64 best=a,z=F(a); while(z!=a){ if(z<best) best=z; z=F(z); } rep[s]=best;
        printf("n=%d %s: enters its cycle after %ld steps, length %ld, states on the orbit %ld, period of the cycle states %d, halvings on the way %d%s\n",n,s?"1+e_0":"e_0",m,l,m+l,per(best),hv[s],end[s]?", ends on {0,1}":""); fflush(stdout); }
    int same=rep[0]==rep[1]&&lam[0]==lam[1], rotated=0; if(!same&&lam[0]==lam[1]){ u64 z=rep[1]; for(int j=1;j<n&&!rotated;j++){ /* same up to rotation: compare the least states of the rotated cycles */ u64 y=rot(rep[1],j),b=y,q=F(y); long c=0; while(q!=y&&c<40000000L){ if(q<b) b=q; q=F(q); c++; } if(b==rep[0]) rotated=j; } (void)z; }
    printf("n=%d: the same cycle: %s%s\n",n,same?"yes":"no",rotated?" (but one is a rotation of the other)":""); return 0; }
