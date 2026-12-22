/* close30.c -- after how many steps does an orbit of Section 5 of PROOF_30.md close up to rotation, that is, when does a rotation of an earlier state come?  Then every later state is a rotation of a state already seen, so it is decided on what kind of
 * cycle the orbit ends (codes and periods do not change under rotation).  Only the states with a run of at least r zeros are compared (a property that does not change under rotation), by their least rotation; so the number of steps
 * printed is the true one or a little more.   usage: close30 n r            the starts of Section 5
 *                                                 close30 n r SAMPLES    random states of period n: mean number of steps, and how often the least period is smaller than n at the end */
#include "r30.h"
static inline u64 G(u64 x){ u64 l=(x<<1)|(x>>(n-1)), r=(x>>1)|(x<<(n-1)); return (l^(x|r))&MASK; }
#define TB 24
static u64*tab; static long*when; static long used;
static u64 canon(u64 x){ u64 b=x; for(int j=1;j<n;j++){ u64 y=rot(x,j); if(y<b) b=y; } return b; }
static u64 pat(const char*s,int p){ u64 z=0; for(int i=0;i<n;i++) if(s[i%p]=='1') z|=1ULL<<i; return z; }
static inline u64 R(u64 x,int k){ return (x<<k)|(x>>(n-k)); }
static uint32_t*slot; static void clear(void){ for(long i=0;i<used;i++) when[slot[i]]=0; used=0; }
/* x runs until it is constant or a rotation of an earlier state; returns the state; *c = 3: no such state within 1000 * 2^r steps (given up), 2: constant, 1: least period smaller than n, 0: period n; *p = steps since the earlier state */
static u64 close_up(u64 x,int r,long*steps,int*c,long*p){ clear(); long t=0,last=0; for(;;){ x=G(x); t++; if(t-last>(1000L<<r)){ *steps=t; *c=3; return x; } u64 a=~x&MASK; a&=R(a,1)&MASK; a&=R(a,2)&MASK; a&=R(a,4)&MASK; if(!a) continue; a&=R(a,r-8)&MASK; if(!a) continue;
        last=t; if(x==0||x==MASK){ *steps=t; *c=2; return x; }
        u64 k=canon(x), h=(k*0x9E3779B97F4A7C15ULL)>>(64-TB); while(when[h]&&tab[h]!=k) h=(h+1)&((1UL<<TB)-1);
        if(when[h]){ *steps=t; *c=per(x)<n; if(p) *p=t-when[h]; return x; }
        tab[h]=k; when[h]=t; slot[used]=(uint32_t)h; if(++used>(3L<<TB)/4){ printf("table full\n"); exit(4); } } }
int main(int argc,char**argv){ ring(atoi(argv[1])); int r=atoi(argv[2]); if(r<9||r>16||r>=n) return 2; tab=malloc(8UL<<TB); when=calloc(1UL<<TB,8); slot=malloc(4UL<<TB); u64 q=88172645463325252ULL; for(int i=0;i<1000000;i++){ q^=q<<13; q^=q>>7; q^=q<<17; u64 x=(q>>3)&MASK; if(F(x)!=G(x)) return 5; }
    if(argc>3){ int S=atoi(argv[3]),less=0,con=0,off=0; double sum=0; for(int s=0;s<S;s++){ u64 x; do{ q^=q<<13; q^=q>>7; q^=q<<17; x=(q>>3)&MASK; }while(per(x)!=n); long t=0; int c=0; close_up(x,r,&t,&c,0); if(c==3){ off++; continue; } sum+=t; con+=c==2; less+=c==1; }
        printf("n=%d: %d random states of period n: closed up to rotation after %.3e steps in the mean; least period at the end smaller than n: %d, constant: %d, given up: %d\n",n,S,sum/(S-off),less,con,off); return 0; }
    u64 st[20]; char nm[20][24]; int k=0; st[k]=1; strcpy(nm[k++],"e_0"); if(n%5==0) for(int j=0;j<5;j++){ st[k]=pat("11100",5)^(1ULL<<j); sprintf(nm[k++],"Q flip %d",j); } if(n%12==0) for(int j=0;j<12;j++){ st[k]=pat("111110000100",12)^(1ULL<<j); sprintf(nm[k++],"w flip %d",j); }
    long most=0; for(int s=0;s<k;s++){ long t,p; int c; u64 x=close_up(st[s],r,&t,&c,&p); if(t>most) most=t;
        if(c==3) return 7;
        if(c==2){ printf("n=%d %s: constant after %ld steps\n",n,nm[s],t); continue; }
        u64 y=x; for(long i=0;i<p;i++) y=G(y); int j; for(j=0;j<n;j++) if(rot(x,j)==y) break; if(j==n) return 6;
        printf("n=%d %s: a rotation of an earlier state after %ld steps; from there F^%ld is the rotation by %d cells; least period of the states %d (%ld states compared)\n",n,nm[s],t,p,j,per(x),used); fflush(stdout); }
    printf("n=%d: at most %ld steps\n",n,most); return 0; }
