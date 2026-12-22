/* graph30.c -- all cycles of rule 30 on a ring of n cells from all 2^n states; the cycles that lack a code (Lemma 2); the one-flip graph G1, its closed classes and the codes on their cycles (Theorem 1).
 * usage: graph30 n         full G1: all flips of all states of all cycles
 *        graph30 n rot     G1 modulo rotation: only the flips of cell 0.  Every other flip is a rotation of one of these, so the closed classes of this quotient are the orbits, under rotation, of the closed classes of G1.
 * memory 4 * 2^n bytes and m^2/8 for m cycles */
#include "r30.h"
static int32_t*id; static int m,cap; static u64*rep; static long*len; static uint8_t*cd;
static u64*adj; static long W; static int nn; static int*cls;
#define SET(a,b) (adj[(long)(a)*W+((b)>>6)]|=1ULL<<((b)&63))
int main(int argc,char**argv){ ring(atoi(argv[1])); int quo=argc>2&&!strcmp(argv[2],"rot"); long N=MASK+1; id=malloc(4*N); if(!id){ printf("n=%d: no memory\n",n); return 2; } memset(id,255,4*N); cap=4096; rep=malloc(8*cap); len=malloc(8*cap);
    for(long s=0;s<N;s++) if(id[s]==-1){ u64 y=s; while(id[y]==-1){ id[y]=-2; y=F(y); } int c=id[y];
        if(c==-2){ c=m; if(m==cap){ cap*=2; rep=realloc(rep,8L*cap); len=realloc(len,8L*cap); } rep[m]=y; u64 z=y; long L=0; do{ id[z]=c; L++; z=F(z); }while(z!=y); len[m++]=L; }
        for(y=s;id[y]==-2;y=F(y)) id[y]=c; }
    cd=calloc(m,1); cls=malloc(4L*m); for(int c=0;c<m;c++) cls[c]=c; nn=m;
    if(quo){ int k=0; memset(cls,255,4L*m); for(int c=0;c<m;c++) if(cls[c]<0){ u64 z=rep[c]; for(int j=0;j<n;j++) cls[id[rot(z,j)]]=k; k++; } nn=k; }
    W=(nn+63)>>6; adj=calloc(W*nn,8); long pstates=0,maxlen=0; int lack=0,badlack=0,unl=0,nA=0,nB=0,nQ=0;
    for(int c=0;c<m;c++){ u64 z=rep[c]; int k=0; do{ k|=codes(z); for(int j=0;j<(quo?1:n);j++){ int q=id[z^(1ULL<<j)]; if(q!=c) SET(cls[c],cls[q]); } z=F(z); }while(z!=rep[c]); cd[c]=k; pstates+=len[c]; if(len[c]>maxlen) maxlen=len[c];
        if(k!=255){ lack++; int p=per(z); if(z==0){ unl++; if(len[c]!=1||k!=1) badlack++; }
            else if(p==2&&len[c]==1&&k==(1<<2|1<<5)) nA++;
            else if(p==5&&len[c]==5&&k==(1<<1|1<<3|1<<4|1<<6|1<<7)) nQ++;
            else if(p==12&&len[c]==3&&k==(255&~(1<<5))) nB++;
            else badlack++; } }
    if(unl!=1||nA!=(n%2?0:2)||nQ!=(n%5==0)||nB!=(n%12?0:4)||lack!=unl+nA+nB+nQ) badlack++;
    /* Tarjan, iterative, on nn nodes */
    int*num=calloc(nn,4),*low=malloc(4L*nn),*comp=malloc(4L*nn),*st=malloc(4L*nn),*call=malloc(4L*nn),*pos=calloc(nn,4); memset(comp,255,4L*nn); int sp=0,cp=0,cnt=0,nc=0;
    for(int s=0;s<nn;s++) if(!num[s]){ call[cp++]=s; num[s]=low[s]=++cnt; st[sp++]=s;
        while(cp){ int c=call[cp-1],q=-1; u64*r=adj+(long)c*W; while(pos[c]<nn){ int i=pos[c]; u64 w=r[i>>6]>>(i&63); if(!w){ pos[c]=((i>>6)+1)<<6; continue; } q=i+__builtin_ctzll(w); pos[c]=q+1; break; }
            if(q>=0){ if(!num[q]){ num[q]=low[q]=++cnt; st[sp++]=q; call[cp++]=q; } else if(comp[q]<0&&num[q]<low[c]) low[c]=num[q]; }
            else { cp--; if(cp&&low[c]<low[call[cp-1]]) low[call[cp-1]]=low[c]; if(low[c]==num[c]){ int z; do{ z=st[--sp]; comp[z]=nc; }while(z!=c); nc++; } } } }
    char*open=calloc(nc,1); long edges=0; for(int c=0;c<nn;c++) for(long w=0;w<W;w++){ u64 b=adj[(long)c*W+w]; while(b){ int q=(int)(w*64)+__builtin_ctzll(b); b&=b-1; if(q!=c) edges++; if(comp[q]!=comp[c]) open[comp[c]]=1; } }
    int closed=0; for(int i=0;i<nc;i++) closed+=!open[i]; int q3=n,exc; while(q3%2==0) q3/=2; exc= q3==3||q3==5;
    int*full=calloc(nc,4),*size=calloc(nc,4),*un=calloc(nc,4),*ab=calloc(nc,4),*un8=calloc(nc,4); for(int c=0;c<m;c++){ int k=comp[cls[c]]; size[k]++; full[k]+=cd[c]==255; un8[k]|=cd[c]; if(id[0]==c) un[k]=1; else if(cd[c]!=255) ab[k]++; }
    printf("n=%d%s: cycles %d, periodic states %ld of %ld, longest cycle %ld; cycles that lack a code %d%s; ",n,quo?" (mod rotation)":"",m,pstates,N,maxlen,lack,badlack?" NOT THOSE OF LEMMA 2":" (those of Lemma 2)"); if(quo) printf("classes of cycles under rotation %d, ",nn);
    printf("edges %ld, SCCs %d, closed classes %d:",edges,nc,closed); int bad=badlack; for(int i=0;i<nc;i++) if(!open[i]){ printf(" [cycles %d, with all eight codes %d, {0} in it %d, other cycles that lack a code in it %d, codes together %s]",size[i],full[i],un[i],ab[i],un8[i]==255?"all":"not all"); if(!exc&&n>=4&&!full[i]) bad++; }
    int e0=id[1]; printf("; e_0 ends on {0}: %d; n = 3*2^k or 5*2^k: %s; contradictions %d\n",e0==id[0],exc?"yes":"no",bad); return bad!=0; }
