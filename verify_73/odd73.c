/* odd73.c -- Sections 6.3 and 6.4 of PROOF_73.md on all odd states of a ring of n = 2N cells.
 * part 1 (usage: odd73 all N, N <= 13): every state of the ring.  Odd states by their runs; the same set by (7); (8); F x is an odd state with the same base class or 0, and 0 iff alternating.
 * part 2 (usage: odd73 lemma7 N): every odd state y with the even cells as base class: all functions s with (R1)-(R3) by a search over the gaps; x built from s as in Lemma 7; F x = y; the number of
 *   these s equals the number of odd states x with F x = y (counted by applying F to all odd states); (9); then the depth of every odd state by F, and the words of D_1 .. D_6 against Lemma 8. */
#include "r73.h"
static long bad=0;
#define FAIL(...) do{ if(bad<20){ printf("FAIL n=%d ",n); printf(__VA_ARGS__); printf("\n"); } bad++; }while(0)
#define B(x,i) (int)((x)>>((((i)%n)+n)%n)&1)
static int oddruns(u64 x){ if(!x||x==MASK) return 0; int s=0; while(B(x,s)==B(x,s-1)) s++; for(int i=s;i<s+n;){ int k=1; while(B(x,i+k)==B(x,i)&&k<n) k++; if(!(k&1)) return 0; i+=k; } return 1; }
/* (7) with the cells of parity b as the p_j */
static int seven(u64 x,int b){ u64 E=0x5555555555555555ULL&MASK, Q= b? E : (E<<1)&MASK; u64 v=x&Q; return (v&~(rot(x,1)&rot(x,n-1)))==0; }
static void all(void){ long no=0,nz=0; u64 E=0x5555555555555555ULL&MASK;
    for(u64 x=0;x<=MASK;x++){ int o=oddruns(x), s0=x&&x!=MASK&&seven(x,0), s1=x&&x!=MASK&&seven(x,1); if(o!=(s0||s1)) FAIL("(7) %llx",(unsigned long long)x); if(!o) continue; if(s0&&s1) FAIL("two base classes %llx",(unsigned long long)x);
        no++; int b=s1; u64 y=F(x); int alt= x==(b?(E<<1)&MASK:E);
        for(int j=0;j<n;j+=2){ int p=j+b,u=B(x,p),v=B(x,p+1),v1=B(x,p-1),u1=B(x,p+2); if(B(y,p)!=(u==0||v1!=v)) FAIL("(8) p"); if(B(y,p+1)!=(u==0&&u1==0)) FAIL("(8) q"); }
        if((y==0)!=alt) FAIL("0 iff alternating"); if(y==0) nz++; else if(!oddruns(y)||!seven(y,b)) FAIL("F x is no odd state with this base class"); 
        /* base class: runs of ones begin and end there */
        for(int i=0;i<n;i++) if(B(x,i)&&(!B(x,i-1)||!B(x,i+1))&&(i&1)!=b) FAIL("base class"); }
    printf("n=%d: states %llu, odd states %ld, mapped to 0: %ld, failures %ld\n",n,(unsigned long long)MASK+1,no,nz,bad); }
/* odd states with base class = even cells, as pairs (u,v) of N bits; x(2j) = u_j, x(2j+1) = v_j */
static int N; static u64 NM;
static u64 nr(u64 x,int k){ k=((k%N)+N)%N; return k? ((x<<k)|(x>>(N-k)))&NM : x; }
static u64 join(u64 u,u64 v){ u64 x=0; for(int j=0;j<N;j++) x|=(u>>j&1)<<(2*j)|(v>>j&1)<<(2*j+1); return x; }
static u64*st; static long ns; static uint32_t*cnt; static int*dep;
static int cmp(const void*a,const void*b){ u64 x=*(u64*)a,y=*(u64*)b; return x<y?-1:x>y; }
static long find(u64 x){ long lo=0,hi=ns-1; while(lo<=hi){ long m=(lo+hi)/2; if(st[m]==x) return m; if(st[m]<x) lo=m+1; else hi=m-1; } return -1; }
/* gap word of y: g[i] = 0 for J, else the length; m[i] = the mark at which the gap begins */
static int gaps(u64 y,int*g,int*m){ int k=0,mk[64]; for(int j=0;j<N;j++) if(y>>(2*j)&1) mk[k++]=j; for(int i=0;i<k;i++){ int d=mk[(i+1)%k]-mk[i]; if(d<=0) d+=N; g[i]= d==1&&(y>>(2*mk[i]+1)&1)&&!(k==1&&N>1)? 0 : d; m[i]=mk[i]; } return k; }
static long nsol; static int G[64],M[64],S[64],K; static u64 Y; static long tot7;
static void leaf(void){ if(K==1&&S[0]) return; for(int i=0;i<K;i++){ int a=S[(i+K-1)%K],b=S[i],c=S[(i+1)%K]; if(K>1&&b&&c) return; if(G[i]==0&&(a||b||c)) return; if(G[i]==1&&!(a||b||c)) return; }
    u64 u=NM,v=0; for(int i=0;i<K;i++){ if(!S[i]&&!S[(i+K-1)%K]) u&=~(1ULL<<M[i]); if(S[i]) for(int t=0;t<(G[i]?G[i]:1);t++) v|=1ULL<<((M[i]+t)%N); }
    u64 x=join(u,v); nsol++; tot7++; if(F(x)!=Y) FAIL("F x != y"); if(!oddruns(x)) FAIL("x not odd"); }
static void rec(int i){ if(i==K){ leaf(); return; } S[i]=0; rec(i+1); if(G[i]!=0&&!(i&&S[i-1])){ S[i]=1; rec(i+1); S[i]=0; } }
int main(int argc,char**argv){ (void)argc; N=atoi(argv[2]); ring(2*N); NM=(1ULL<<N)-1; if(!strcmp(argv[1],"all")){ all(); return bad!=0; }
    /* list the odd states: u free, v a subset of the pairs of neighbouring ones */
    long cap=0; for(u64 u=1;u<=NM;u++) cap+=1L<<__builtin_popcountll(u&nr(u,N-1)); st=malloc(8*cap); for(u64 u=1;u<=NM;u++){ u64 P=u&nr(u,N-1),v=P; for(;;){ if(v!=NM) st[ns++]=join(u,v); if(!v) break; v=(v-1)&P; } }
    qsort(st,ns,8,cmp); cnt=calloc(ns,4); dep=calloc(ns,4); long to0=0;
    for(long i=0;i<ns;i++){ u64 y=F(st[i]); if(!y){ to0++; continue; } long k=find(y); if(k<0) FAIL("F leaves the odd states"); else cnt[k]++; }
    long nine=0; for(long i=0;i<ns;i++){ Y=st[i]; K=gaps(Y,G,M); nsol=0; rec(0); if(nsol!=cnt[i]) FAIL("Lemma 7: %ld functions, %u preimages of %llx",nsol,cnt[i],(unsigned long long)Y);
        int ex=0; if(K>=2) for(int a=0;a<K;a++){ if(G[a]==0&&G[(a+1)%K]==1&&G[(a+2)%K]==0) ex=1; if(K>=3&&G[a]==0&&G[(a+1)%K]==1&&G[(a+2)%K]==1&&G[(a+3)%K]==0) ex=1; } if(ex){ nine++; if(cnt[i]) FAIL("(9)"); } }
    /* depth of every odd state */
    int maxd=0; long nd[64]={0},inf=0; for(long i=0;i<ns;i++){ u64 x=st[i]; int d=0; while(x&&d<200){ x=F(x); d++; } if(x){ inf++; dep[i]=0; } else { dep[i]=d; if(d<64) nd[d]++; if(d>maxd) maxd=d; } }
    printf("N=%d: odd states (one base class) %ld, preimages by Lemma 7 %ld, by F %ld, states with J 1 J or J 1 1 J %ld, failures %ld; no depth %ld, sizes of D_1.. :",N,ns,tot7,ns-to0,nine,bad,inf); for(int d=1;d<=maxd;d++) printf(" %ld",nd[d]);
    /* the words, up to rotation, of D_2 .. D_6 */
    for(int d=2;d<=6;d++){ char seen[4000]=""; int kinds=0; long chk=0; for(long i=0;i<ns;i++) if(dep[i]==d){ int g[64],m[64],k=gaps(st[i],g,m); chk++;
            if(d==2){ for(int a=0;a<k;a++){ int o=g[a]==0; if(o==(g[(a+1)%k]==0)||(!o&&g[a]>2)) FAIL("D_2"); } }
            if(d==3){ if(N%3||k!=N/3) FAIL("D_3"); for(int a=0;a<k;a++) if(g[a]!=3) FAIL("D_3"); }
            if(d==6){ if(N%6) FAIL("D_6 not empty"); int A=k==N/3,Bb=k==2*(N/3); for(int a=0;a<k;a++){ if(g[a]+g[(a+1)%k]!=6||(g[a]!=2&&g[a]!=4)) A=0; } if(k%4) Bb=0; else { int s=0; while(s<4&&g[s]!=3) s++; if(s==4) Bb=0; else for(int a=0;a<k;a++) if(g[(s+a)%k]!=(a%4==0?3:1)) Bb=0; } if(!A&&!Bb) FAIL("D_6"); }
            /* least rotation as a string */
            char best[80]=""; for(int r=0;r<k;r++){ char w[80]; int l=0; for(int a=0;a<k;a++) w[l++]= g[(r+a)%k]?'0'+g[(r+a)%k]:'J'; w[l]=0; if(!best[0]||strcmp(w,best)<0) strcpy(best,w); } strcat(best," "); if(strlen(seen)<3800){ char pat[90]; sprintf(pat," %s",best); char tmp[4010]; sprintf(tmp," %s",seen); if(!strstr(tmp,pat)){ strcat(seen,best); kinds++; } } }
        if(d==3||d==6||(N<=9)) printf(" | D_%d: %s",d,seen[0]?seen:"empty"); else printf(" | D_%d: %d words",d,kinds); }
    printf(" | failures %ld\n",bad); return bad!=0; }
