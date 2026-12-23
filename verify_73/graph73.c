/* graph73.c -- the one-flip graph G1 of rule 73 from all 2^n states: strongly connected components (Tarjan, iterative), closed classes, codes on the
 * closed class, tight cycles and T-cycles (PROOF_73.md, Sections 3 and 5), and Lemma 2 and (5) on every cycle.
 * usage: graph73 n     (3 <= n <= 28) */
#include "r73.h"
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
    long bad=0;
    /* kinds of cycles; walls constant on each cycle; on a tight one a window of length 1, 2 reads 0, 00 and one of length 3 changes between 000 and 010 */
    char*kind=calloc(m,1); long ntight=0,nT=0,nowall=0,w4=0,wide=0; long lem2=0,more1=0,more2=0,nstates_i=0,nstates_ii=0;
    for(int c=0;c<m;c++){ u64 z=rep[c],w=walls(z); do{ if(walls(z)!=w&&z&&z!=MASK){ bad++; } z=F(z);}while(z!=rep[c]);
        if(z==0||z==MASK){ kind[c]=1; continue; }
        int L[64],k=windows(z,L,0),mx=0,not1=0; for(int i=0;i<k;i++){ if(L[i]>mx) mx=L[i]; not1+=L[i]!=1; if(L[i]==4) w4++; }
        if(!k) nowall++;
        if(k&&mx<=3){ kind[c]=2; ntight++; { u64 y=rep[c]; int f[64]; do{ u64 y1=F(y); windows(y,L,f); for(int i=0;i<k;i++) for(int j=0;j<L[i];j++){ int q=(f[i]+j)%n, mid= L[i]==3&&j==1; if(mid? (y>>q&1)==(y1>>q&1) : (int)(y>>q&1)) bad++; } y=y1; }while(y!=rep[c]); } if(not1<=1){ kind[c]=3; nT++; } } else wide++;
    }
    /* Lemma 2 with exactly the flips of its proof: in every state of every cycle that is not uniform and not tight, all places with (i) and (ii) */
    for(int c=0;c<m;c++) if(kind[c]==0){ int found=0; u64 w=walls(rep[c]); u64 z=rep[c]; do{ 
            for(int i=0;i<n;i++){ 
                #define B(j) (int)(z>>((((j)%n)+n)%n)&1)
                if(!B(i-1)&&B(i)&&B(i+1)&&B(i+2)){ found=1; nstates_i++; u64 y=z^(1ULL<<((i+2)%n)); int e=id[y]; u64 ww=walls(y); int d=__builtin_popcountll(ww)-__builtin_popcountll(w);
                    if((ww&w)!=w||d<1||!(ww>>i&1)||e==c||(walls(rep[e])&ww)!=ww||__builtin_popcountll(walls(rep[e]))<=__builtin_popcountll(w)) bad++;
                    if(d==1) more1++; else more2++; }
                if(!B(i-1)&&B(i)&&!B(i+1)) for(int s=-1;s<=1;s+=2) if(!B(i+2*s)&&n>=4){ found=1; nstates_ii++; u64 y=z^(1ULL<<(((i+s)%n+n)%n)); int e=id[y]; u64 ww=walls(y); int d=__builtin_popcountll(ww)-__builtin_popcountll(w);
                    if((ww&w)!=w||d<1||e==c||(walls(rep[e])&ww)!=ww||__builtin_popcountll(walls(rep[e]))<=__builtin_popcountll(w)) bad++;
                    if(d==1) more1++; else more2++; }
            } z=F(z); }while(z!=rep[c]);
        if(!found) bad++; else lem2++; }
    int*num=calloc(m,4),*low=malloc(4*(long)m),*comp=malloc(4*(long)m),*st=malloc(4*(long)m),*call=malloc(4*(long)m); It*it=malloc(sizeof(It)*m); memset(comp,255,4*(long)m);
    int sp=0,cp=0,cnt=0,nc=0;
    for(int s=0;s<m;s++) if(!num[s]){ call[cp++]=s; num[s]=low[s]=++cnt; st[sp++]=s; it[s]=(It){rep[s],0,len[s]};
        while(cp){ int c=call[cp-1], q=next(c,&it[c]);
            if(q>=0){ if(!num[q]){ num[q]=low[q]=++cnt; st[sp++]=q; it[q]=(It){rep[q],0,len[q]}; call[cp++]=q; } else if(comp[q]<0&&num[q]<low[c]) low[c]=num[q]; }
            else { cp--; if(cp&&low[c]<low[call[cp-1]]) low[call[cp-1]]=low[c]; if(low[c]==num[c]){ int q; do{ q=st[--sp]; comp[q]=nc; }while(q!=c); nc++; } } } }
    char*open=calloc(nc,1); for(int c=0;c<m;c++){ It t={rep[c],0,len[c]}; int q; while((q=next(c,&t))>=0) if(comp[q]!=comp[c]) open[comp[c]]=1; }
    int closed=0,K=-1; for(int i=0;i<nc;i++) if(!open[i]){ closed++; K=i; }
    long size=0,TK=0,tK=0; int cd=0,cdT=0; for(int c=0;c<m;c++){ if(comp[c]==K&&closed==1){ size++; TK+=kind[c]==3; tK+=kind[c]>=2; if(cd!=255){ u64 z=rep[c]; do{ cd|=codes(z); z=F(z);}while(z!=rep[c]); } }
        if(kind[c]==3){ u64 z=rep[c]; do{ cdT|=codes(z); z=F(z);}while(z!=rep[c]); } }
    /* the uniform cycle: where its two seeds go */
    int u=id[0], a=id[1], b=id[MASK^1], unk= closed==1&&comp[u]==K;
    printf("n=%d: cycles %d, no wall (not uniform) %ld, tight %ld, T-cycles %ld, SCCs %d, closed classes %d; closed class: size %ld, T-cycles in it %ld, tight in it %ld, codes %d of 8, uniform cycle in it %d; e_0 ends on the uniform cycle %d, 1+e_0 %d; "
           "Lemma 2: cycles %ld, flips (i) %ld, (ii) %ld, one more wall %ld, two more %ld; windows of length 4: %ld; contradictions %ld\n",
        n,m,nowall,ntight,nT,nc,closed,closed==1?size:-1,TK,tK,__builtin_popcount(cd),unk,a==u,b==u,lem2,nstates_i,nstates_ii,more1,more2,w4,bad);
    return bad!=0;
}
