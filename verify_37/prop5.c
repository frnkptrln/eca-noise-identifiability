/* Proposition 5 on every quiet state with m = floor(n/6) runs of ones (up to rotation: a run of zeros begins at the cell 0) and every cell j, n up to 127 (128-bit words).
   For r = n mod 6 in 1..4: the first time at which F^t(x+e_j) is constant or has at most m runs of ones, and (n <= NCYC) that the orbit ends on a quiet cycle.
   For r = 0, 5: does some flip end on a cycle that is not quiet.      usage: ./prop5 NMIN NMAX NCYC */
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 w; static int n; static w M;
static inline w lft(w x){ return ((x<<1)|(x>>(n-1)))&M; } static inline w rgt(w x){ return ((x>>1)|(x<<(n-1)))&M; }
static inline w F(w x){ w a=lft(x),c=rgt(x); return ((~a&~x&~c)|(~a&x&~c)|(a&~x&c))&M; }                 /* 000, 010, 101 = the bits 0, 2, 5 of 37 */
static inline int pc(w x){ return __builtin_popcountll((unsigned long long)x)+__builtin_popcountll((unsigned long long)(x>>64)); }
static inline int runs1(w x){ return pc(x&~lft(x)); }
static int cel(w x,int i){ return (int)((x>>(((i%n)+n)%n))&1); }
static int quiet(w x){ if(x==0||x==M) return 1; w a=rgt(x),b=rgt(a),d=rgt(b),e=rgt(d); /* 010, 101, 1001, 10001 do not occur */ return !((~x&a&~b)|(x&~a&b)|(x&~a&~b&d)|(x&~a&~b&~d&e)); }
static w endstate(w x){ unsigned long p=1,l=1; w t=x,h=F(x); while(t!=h){ if(p==l){ t=h; p*=2; l=0; } h=F(h); l++; } return h; }
static int m,r,ncyc; static long states,flips,notq,maxt; static w cur;
static void test(w x){ states++; for(int j=0;j<n;j++){ w y=x^((w)1<<j); flips++;
    if(r>=1&&r<=4){ long t=0; w z=y; while(!(z==0||z==M||runs1(z)<=m)){ z=F(z); if(++t>40L*n){ printf("FAILURE: no state with at most m runs, n=%d j=%d\n",n,j); exit(1); } } if(t>maxt) maxt=t; if(n>ncyc) continue; }
    w e=endstate(y),z=e; int q=1; do{ q&=quiet(z); z=F(z); }while(z!=e); if(!q){ notq++; if(r>=1&&r<=4){ printf("FAILURE: ends on a cycle that is not quiet, n=%d j=%d\n",n,j); exit(1); } } } }
static void rec(int k,int left,int posn,w x){ if(k==2*m){ if(left==0) test(x); return; } for(int e=(k==2*m-1?left:0);e<=left;e++){ int l=(k%2?2:4)+e; w y=x; if(k%2) for(int i=0;i<l;i++) y|=(w)1<<(posn+i); rec(k+1,left-e,posn+l,y); } }
static void selftest(void){ for(n=3;n<=12;n++){ M=((w)1<<n)-1; for(w x=0;x<=M;x++){ w y=0; for(int i=0;i<n;i++) if((37>>(4*cel(x,i-1)+2*cel(x,i)+cel(x,i+1)))&1) y|=(w)1<<i; if(y!=F(x)){ puts("F is not rule 37"); exit(1); } } } }
int main(int ac,char**av){ selftest(); ncyc=atoi(av[3]); for(n=atoi(av[1]);n<=atoi(av[2]);n++){ M=(((w)1<<(n-1))-1)*2+1; m=n/6; r=n%6; if(m<1) continue; states=flips=notq=maxt=0; rec(0,r,0,0);
    if(r>=1&&r<=4) printf("n=%d = 6*%d+%d: %ld states, %ld flips: at most m runs of ones after at most %ld steps (3m+3 = %d)%s\n",n,m,r,states,flips,maxt,3*m+3,n<=ncyc?", and every orbit ends on a quiet cycle":"");
    else printf("n=%d = 6*%d+%d: %ld states, %ld flips: %ld end on a cycle that is not quiet\n",n,m,r,states,flips,notq); fflush(stdout); } }
