/* theorem4.h -- Theorem 4 of PROOF_26_all.md on one cycle: the statement (a), (b), (c), "111 iff p >= 1", the consequences for even and odd n,
 * and the internals of its proof (Steps 1 to 5, formulas (5) and (6)), followed in the frame U = sigma F.  Used by cycles26.c and random26.c. */
#include "rule26.h"
static long bad=0;
#define FAIL(what,x) do{ if(bad<20) printf("FAIL %s n=%d x=%llx\n",what,n,(unsigned long long)(x)); bad++; }while(0)
typedef struct { int a,M,p; long cycles,states; long maxper; } Kind; static Kind kind[64]; static int nk=0;
static long Lseen[4096]; static long njump=0;
static int binodd(long N,int k){ return (((unsigned long)k)&~((unsigned long)N))==0; }   /* Lucas */

/* (f): follow the domains through time in the frame U; jumps are found from the lengths alone */
static void track(u64 u0,int a,int M,int p){
    int r=1<<a, c=M+p, lap=M*(r+1), T=3*lap+2*r+5;
    Dom D; dom(u0,&D); if(D.c!=c){ FAIL("track c",u0); return; }
    int s[64],len[64],who[64],ns[64],nl[64],is=0,il=0;
    for(int i=0;i<c;i++){ s[i]=D.s[i]; len[i]=D.d[i]; who[i]= len[i]==1? is++ : il++; }
    int lastS[64],lastXofS[64],lastX[64],byX[64],LS[64],when[64][32];
    for(int i=0;i<64;i++){ lastS[i]=lastX[i]=-1; lastXofS[i]=byX[i]=-1; LS[i]=0; for(int j=0;j<32;j++) when[i][j]=-1; }
    u64 u=u0;
    for(int t=0;t<T;t++){ u64 w=U(u);
        for(int i=0;i<c;i++){ int f=-1; for(int o=0;o<len[i];o++) if(w>>((s[i]+o)%n)&1){ f=o; break; } if(f<0){ FAIL("empty domain",u0); return; } ns[i]=(s[i]+f)%n; }
        u64 S1=0,S2=0; Dom E; dom(w,&E); for(int i=0;i<E.c;i++) S1|=1ULL<<E.s[i]; for(int i=0;i<c;i++){ S2|=1ULL<<ns[i]; nl[i]=(ns[(i+1)%c]-ns[i]+n)%n; }
        if(S1!=S2||E.c!=c) FAIL("Step 1: first ones are the sources",u0);
        int inpair[64]; memset(inpair,0,sizeof inpair); int jmp[64],nj=0;
        for(int i=0;i<c;i++) if(len[i]==1&&nl[i]!=1){ int k=(i+1)%c; njump++;
            if(len[k]!=nl[i]||nl[k]!=1||ns[i]!=s[i]||ns[k]!=(s[k]+len[k]-1)%n) FAIL("Step 1: (1,d)->(d,1)",u0);
            if(inpair[i]||inpair[k]) FAIL("Step 1: pairs not disjoint",u0);
            inpair[i]=inpair[k]=1; jmp[nj++]=i; }
        for(int i=0;i<c;i++) if(!inpair[i]&&(nl[i]!=len[i]||ns[i]!=s[i])) FAIL("Step 1: something else moved",u0);
        for(int q=0;q<nj;q++){ int i=jmp[q],k=(i+1)%c,S=who[i],X=who[k],time=t+1;
            if(lastS[S]>=0){ if(time-lastS[S]!=r+1) FAIL("Step 3: r+1",u0); if(X!=(lastXofS[S]+1)%M) FAIL("Step 4: next long domain",u0); }
            lastS[S]=time; lastXofS[S]=X;
            if(lastX[X]>=0){ int L=time-lastX[X], pr=byX[X]; if(S!=(pr+p-1)%p) FAIL("Step 4: S' comes next",u0);
                if(v2(L)!=a) FAIL("Step 4: L=2^a odd",u0);
                if(LS[pr]==0){ LS[pr]=L; Lseen[L]++; } else if(LS[pr]!=L) FAIL("Step 4: L the same for all long domains",u0); }
            lastX[X]=time; byX[X]=S;
            if(when[S][X]>=0&&time-when[S][X]!=lap) FAIL("Step 5: lap",u0);
            when[S][X]=time; who[i]=X; who[k]=S; }
        memcpy(s,ns,sizeof s); memcpy(len,nl,sizeof len); u=w;
        for(int i=0;i<c;i++) if(len[i]>1&&lastX[who[i]]>=0) for(int k=0;k<=r;k++) if((int)(u>>((s[i]+2*k)%n)&1)!=binodd(t+1-lastX[who[i]],k)) FAIL("formula (5)",u0);
    }
    long sum=0; for(int S=0;S<p;S++){ if(!LS[S]) FAIL("L not seen",u0); sum+=LS[S]; } if(sum!=lap) FAIL("(6)",u0);
    for(int S=0;S<p;S++) for(int X=0;X<M;X++) if(when[S][X]<0) FAIL("Step 2: a short domain does not pass a long one",u0);
}
static int analyse(u64 y,long*len){          /* y on a cycle: returns the label */
    int c0,p0,h=0; chip(y,&c0,&p0); long L=0; u64 z=y; do{ h|=has111(z); L++; z=F(z); }while(z!=y); *len=L;
    if(h!=(p0>=1)) FAIL("Theorem 4: 111 iff p >= 1",y);
    if(p0>=1){ Dom D; dom(y,&D); int dl=0; for(int i=0;i<D.c;i++) if(D.d[i]>1){ dl=D.d[i]; break; }
        int M=c0-p0,a=-1; if(M<1){ FAIL("M >= 1",y); return 0; }
        for(int e=0;e<6;e++) if(dl==(2<<e)+1) a=e;
        if(a<0){ FAIL("(a)",y); return 0; }
        z=y; do{ dom(z,&D); if(D.c!=c0||D.p!=p0) FAIL("chi, p constant",y); for(int i=0;i<D.c;i++) if(D.d[i]!=1&&D.d[i]!=dl) FAIL("(a) all long lengths equal",y);
            u64 w=z; for(int k=0;k<(1<<a)+1;k++) w=F(w); if(w!=rot(z,1<<a)) FAIL("(c)",z); z=F(z); }while(z!=y);
        if(a==0? (p0&1) : (M%(1<<a)||((M>>a)-p0)%2)) FAIL("(b)",y);
        if(!(n&1)&&((p0&1)||M%(2<<a))) FAIL("consequence, n even",y);
        if((n&1)&&!((a==0&&!(p0&1)&&(M&1))||(a>=1&&(p0&1)&&((M>>a)&1)))) FAIL("consequence, n odd",y);
        track(rot(y,0),a,M,p0);
        int i; for(i=0;i<nk;i++) if(kind[i].a==a&&kind[i].M==M&&kind[i].p==p0) break;
        if(i==nk){ kind[nk].a=a; kind[nk].M=M; kind[nk].p=p0; nk++; }
        kind[i].cycles++; kind[i].states+=L; if(L>kind[i].maxper) kind[i].maxper=L;
    } else { z=y; do{ int c,p; chip(z,&c,&p); if(c!=c0||p) FAIL("chi, p constant (p=0)",y); z=F(z); }while(z!=y); }
    return 1+p0+(h?64:0);
}
