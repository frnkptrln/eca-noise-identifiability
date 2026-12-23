/* graph26.c -- the one-flip graph G1 of rule 26 from all 2^n states: strongly connected components (Tarjan, iterative), closed classes,
 * and what Lemma 9, Proposition 5.9 of the paper and the proof of Theorem 6 say about them.
 * usage: graph26 n     (3 <= n <= 28) */
#include "rule26.h"
typedef struct { u64 z; int j; long left; } It;
static int *id,m; static u64 *rep; static long *len;
static int next(int c,It*it){            /* next out-neighbour of c, or -1 */
    while(it->left>0){ if(it->j==n){ it->j=0; it->z=F(it->z); it->left--; continue; } int q=id[it->z^(1ULL<<it->j)]; it->j++; if(q!=c) return q; }
    return -1;
}
int main(int argc,char**argv){
    (void)argc; ring(atoi(argv[1])); long N=MASK+1; id=malloc(4*N); memset(id,255,4*N); long cap=1<<20; rep=malloc(8*cap); len=malloc(8*cap);
    for(long x=0;x<N;x++) if(id[x]==-1){ u64 y=x; while(id[y]==-1){ id[y]=-2; y=F(y); } int c=id[y];
        if(c==-2){ c=m; if(m==cap){ cap*=2; rep=realloc(rep,8*cap); len=realloc(len,8*cap); } rep[m]=y; u64 z=y; long L=0; do{ id[z]=c; L++; z=F(z);}while(z!=y); len[m++]=L; }
        for(y=x;id[y]==-2;y=F(y)) id[y]=c; }
    char*h=calloc(m,1); int n111=0; for(int c=0;c<m;c++){ u64 z=rep[c]; do{ h[c]|=has111(z); z=F(z);}while(z!=rep[c]); n111+=h[c]; }
    int*num=calloc(m,4),*low=malloc(4*(long)m),*comp=malloc(4*(long)m),*st=malloc(4*(long)m),*call=malloc(4*(long)m); It*it=malloc(sizeof(It)*m); memset(comp,255,4*(long)m);
    int sp=0,cp=0,cnt=0,nc=0;
    for(int s=0;s<m;s++) if(!num[s]){ call[cp++]=s; num[s]=low[s]=++cnt; st[sp++]=s; it[s]=(It){rep[s],0,len[s]};
        while(cp){ int c=call[cp-1], q=next(c,&it[c]);
            if(q>=0){ if(!num[q]){ num[q]=low[q]=++cnt; st[sp++]=q; it[q]=(It){rep[q],0,len[q]}; call[cp++]=q; } else if(comp[q]<0&&num[q]<low[c]) low[c]=num[q]; }
            else { cp--; if(cp&&low[c]<low[call[cp-1]]) low[call[cp-1]]=low[c]; if(low[c]==num[c]){ int q; do{ q=st[--sp]; comp[q]=nc; }while(q!=c); nc++; } } } }
    char*open=calloc(nc,1); long e01=0,edges=0; for(int c=0;c<m;c++){ It t={rep[c],0,len[c]}; int q; while((q=next(c,&t))>=0){ edges++; if(comp[q]!=comp[c]) open[comp[c]]=1; if(!h[c]&&h[q]) e01++; } }
    int closed=0,K=-1; for(int i=0;i<nc;i++) if(!open[i]){ closed++; K=i; }
    int z0=comp[id[0]]==K, in111=0,size=0,out_no111=0; for(int c=0;c<m;c++) if(comp[c]==K){ size++; in111+=h[c]; } else out_no111+=!h[c];
    int codes=0; for(int c=0;c<m;c++) if(comp[c]==K){ u64 z=rep[c]; do{ for(int i=0;i<n;i++) codes|=1<<(4*(z>>((i+n-1)%n)&1)+2*(z>>i&1)+(z>>((i+1)%n)&1)); z=F(z);}while(z!=rep[c]&&codes!=255); }
    int pow2=!(n&(n-1)); 
    printf("n=%d: cycles %d (with 111: %d), SCCs %d, closed classes %d; the closed class: size %d, {0} in it %d, cycles with 111 in it %d, codes on it %s; cycles without 111 outside it %d; flips from a cycle without 111 to one with 111: %ld; n in W: %d",
        n,m,n111,nc,closed,size,z0,in111,codes==255?"all":codes==127?"all but 111":codes==1?"000 only":"other",out_no111,e01,inW(n));
    int ok= closed==1&&z0&&((e01>0)==inW(n));
    if(!pow2) ok=ok&&out_no111==0&&((in111>0)==inW(n))&&(codes&127)==127; else ok=ok&&size==1;
    if(pow2&&n>=4){  /* gamma = m iff reachable from a C_1 with V({0},C_1) = 2; k_111 = 1 iff such a cycle contains 111 */
        char*r=calloc(m,1); int*qu=malloc(4*(long)m),a=0,b=0,c1=0,c1h=0; u64 w=1; for(int t=0;t<=n;t++){ for(int j=0;j<n;j++){ int q=id[w^(1ULL<<j)]; if(q!=id[0]&&!r[q]){ r[q]=1; qu[b++]=q; c1++; c1h+=h[q]; } } w=F(w); }
        /* rotations of these are the other C_1; reachability of 111 does not depend on the rotation */
        int f=0; while(a<b){ int c=qu[a++]; f|=h[c]; It t={rep[c],0,len[c]}; int q; while((q=next(c,&t))>=0) if(!r[q]){ r[q]=1; qu[b++]=q; } }
        int k=__builtin_ctz(n); printf("; C_1 (up to rotation) %d, with 111 %d; a cycle with 111 reachable from a C_1: %d, so k_111 = %d",c1,c1h,f,f?1:2); if(n>=8) ok=ok&&(f==(k&1))&&c1h==0; }
    printf("  %s\n",ok?"ok":"CONTRADICTION"); return !ok;
}
