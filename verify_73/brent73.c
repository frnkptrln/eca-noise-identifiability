/* brent73.c -- does the orbit of e_0, and that of 1 + e_0, end on the uniform cycle?  Decided for each n by a wall (then never), by reaching 0, or by the cycle (Brent).  usage: brent73 NMIN NMAX (<= 126) CAP */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 W; static int n; static W M;
static inline W r1(W x){ return ((x<<1)|(x>>(n-1)))&M; } static inline W rm(W x){ return ((x>>1)|(x<<(n-1)))&M; }
static inline W F(W x){ W a=r1(x),c=rm(x),y=0; for(int v=0;v<8;v++) if((73>>v)&1) y|=((v&4)?a:~a)&((v&2)?x:~x)&((v&1)?c:~c); return y&M; }
static int wall(W x){ W c=rm(x), a=r1(x), d=rm(c); return (x&c&~a&~d&M)!=0; }
int main(int argc,char**argv){ (void)argc; int lo=atoi(argv[1]),hi=atoi(argv[2]); long cap=atol(argv[3]); int bad=0,und=0; char s1[2000]="",s2[2000]=""; int l1=0,l2=0;
    for(n=lo;n<=hi;n++){ M=(((W)1)<<n)-1; printf("n=%d:",n);
        for(int k=0;k<2;k++){ W x= k? M^1 : 1; long t=0,per=0; int res=0; W tort=x; long pw=1,lam=0; 
            while(t<cap){ if(x==0||x==M){ if(t>0||x==0||x==M){ res=1; break; } } if(wall(x)){ res=2; break; } x=F(x); t++; lam++; if(x==tort){ res=3; per=lam; break; } if(lam==pw){ tort=x; pw*=2; lam=0; } }
            printf("  %s: %s",k?"1+e_0":"e_0",res==1?"UNIFORM":res==2?"wall":res==3?"cycle without wall":"undecided"); if(res==3) printf(" of period %ld (seen after %ld steps)",per,t); else printf(" at the time %ld",t);
            if(!res) und++; if(res==1){ if(k) l2+=sprintf(s2+l2," %d",n); else l1+=sprintf(s1+l1," %d",n); }
            if(res!=1) bad|=0; }
        printf("\n"); fflush(stdout); }
    printf("n = %d..%d: e_0 ends on the uniform cycle for n =%s; 1 + e_0 for n =%s; undecided %d\n",lo,hi,s1,s2,und); return bad; }
