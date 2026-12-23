/* rule26.h -- own implementation, written from Section 2 of the paper (global map, codes) and from the
 * definitions in Section 2 of PROOF_26_all.md (gap, source, domain, chi, p).  The rule enters by its number only.
 * Bit i of a word is the cell i.  Rings of 3 <= n <= 63 cells. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
typedef uint64_t u64;
static int n; static u64 MASK;
static void ring(int m){ n=m; MASK=(m==64)?~0ULL:((1ULL<<m)-1); }
/* (sigma^k x)_i = x_(i-k): cell i goes to cell i+k */
static inline u64 rot(u64 x,int k){ k%=n; if(k<0) k+=n; return k? ((x<<k)|(x>>(n-k)))&MASK : x; }
static inline u64 F(u64 x){                       /* (Fx)_i = f(x_(i-1), x_i, x_(i+1)) */
    u64 a=rot(x,1), b=x, c=rot(x,n-1), y=0;
    for(int v=0;v<8;v++) if((26>>v)&1) y|=((v&4)?a:~a)&((v&2)?b:~b)&((v&1)?c:~c);
    return y&MASK;
}
static inline u64 U(u64 x){ return rot(F(x),1); }
static inline int has111(u64 x){ return (x & rot(x,1) & rot(x,2))!=0; }
typedef struct { int c,p; int s[64], d[64]; } Dom;     /* sources in increasing order, lengths, number of short ones */
__attribute__((unused)) static void dom(u64 x,Dom*D){
    int pos[64],k=0; D->c=D->p=0;
    for(int i=0;i<n;i++) if(x>>i&1) pos[k++]=i;
    for(int j=0;j<k;j++){ int g=pos[j]-pos[(j+k-1)%k]; if(g<=0) g+=n; if(g&1) D->s[D->c++]=pos[j]; }
    for(int i=0;i<D->c;i++){ int d=D->s[(i+1)%D->c]-D->s[i]; if(d<=0) d+=n; D->d[i]=d; if(d==1) D->p++; }
}
/* chi and p only, by a scan over the ones; tested against dom() in lemmas26.c */
__attribute__((unused)) static inline void chip(u64 x,int*chi,int*p){
    if(!x){ *chi=*p=0; return; }
    int hi=63-__builtin_clzll(x), prev=hi-n, c=0,q=0, first=1, fg=0, ps=0;
    for(u64 y=x;y;y&=y-1){ int j=__builtin_ctzll(y), g=j-prev, s=g&1; c+=s;
        if(g==1){ if(first) fg=1; else q+=ps; }
        ps=s; prev=j; first=0; }
    if(fg) q+=ps;
    *chi=c; *p=q;
}
__attribute__((unused)) static inline int v2(long x){ int e=0; while(!(x&1)){x>>=1;e++;} return e; }
/* the set W of Theorem 6, by its three clauses */
__attribute__((unused)) static int inW(long m){
    if(m%3==2 && m>=5) return 1;
    for(int b=2;b<30;b++){ long B=(1L<<b)*((1L<<b)+1); if(m>2 && m%B==2) return 1; if(m%B==(1+B/2)%B) return 1; if(B>4*m+8) break; }
    return 0;
}
