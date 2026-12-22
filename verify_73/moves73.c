/* moves73.c -- Lemmas 3 and 4 of PROOF_73.md in whole rings.
 * Every tight state (all windows of length 1, 2, 3; every combination of phases of the windows of length 3) of the ring of n cells with a window that begins at cell 0, every place where
 * the windows on the left side of one of the moves (a)-(e) occur (also "one wall twice"), the flips of the table at the times that the proof names.  Checked at each step: the word between the two walls is the
 * one of the table; all other cells develop as without the flip; the end is periodic, with the windows of the lemma and the walls outside unchanged.  Then the paths of Lemma 4.
 * usage: moves73 n [paths]   ;   moves73 -words : only the words of the table under the word map G  */
#include "r73.h"
static int count=1; static long bad=0,nmoves=0,nonce=0,nflips=0,nphase=0; static int maxflip=0;
#define FAIL(...) do{ if(bad<20){ printf("FAIL n=%d ",n); printf(__VA_ARGS__); printf("\n"); } bad++; }while(0)
typedef struct { const char*w; int j; const char*orb; } Step;           /* at the time with the word w flip the j-th cell; then the words of orb follow */
typedef struct { const char*name; int k; int from[3]; int l; int to[3]; int ns; Step s[3]; const char*fin; } Move;
/* the table, transcribed from the document; the last word is on the end cycle */
static const Move M0[]={
 {"(a) 12->21",2,{1,2},2,{2,1},2,{{"01100",2,"00100 00000 01110 01010 00000"},{"01110",2,"00110 00110"}},0},
 {"(b) 31->13",2,{3,1},2,{1,3},2,{{"000110",3,"001110 001010 000000 011110 010010 000000"},{"011110",4,"011010 011000 011010"}},0},
 {"(c) 22->31",2,{2,2},2,{3,1},1,{{"001100",3,"000100 010000 000110 010110 000110"}},0},
 {"(d) 111->32",3,{1,1,1},2,{3,2},2,{{"0110110",4,"0111110 0100010 0001000 0100010"},{"0001000",5,"0001100 0101100 0001100"}},0},
 {"(d) 32->111",2,{3,2},3,{1,1,1},2,{{"0001100",5,"0001000 0100010 0001000"},{"0100010",3,"0110010 0110000 0110110 0110110"}},0},
 {"(e) 33->112",2,{3,3},3,{1,1,2},2,{{"00011000",4,"00001000 01100010 01101000 01100010"},{"01101000",6,"01101100 01101100"}},0},
};
static const Step PH={"01011000",4,"01001000 00000010 01111000 01001010 00000000 01111110 01000010 00011000 01011010 00011000"};   /* (e), opposite phases */
#define NM 6
static u64 F_(u64 x){ return F(x); }
static int rd(u64 x,int pos,const char*w,int len,int mir){ for(int i=0;i<len;i++){ int c= mir? pos+len-1-i : pos+i; if((int)(x>>(c%n)&1)!=w[i]-'0') return 0; } return 1; }
static u64 region(int pos,int len){ u64 r=0; for(int i=0;i<len;i++) r|=1ULL<<((pos+i)%n); return r; }
/* one flip of the table at the first time at which the word is there */
static int step(u64*px,int pos,int len,const Step*s,int mir){
    u64 x=*px,r=region(pos,len); int t=0; while(!rd(x,pos,s->w,len,mir)){ x=F_(x); if(++t>6) return 0; }
    u64 free_=x; int c= mir? pos+len-s->j : pos+s->j-1; x^=1ULL<<(c%n); nflips+=count;
    const char*o=s->orb; int first=1; while(*o){ if(!first){ x=F_(x); free_=F_(free_); } first=0; if(!rd(x,pos,o,len,mir)) { FAIL("word %s expected, mirror %d",o,mir); return 0; } if((x&~r)!=(free_&~r)){ FAIL("outside disturbed"); return 0; } o+=len; if(*o==' ') o++; }
    /* periodic now? */
    u64 y=x; int p=0; do{ y=F_(y); p++; }while(y!=x&&p<=12); if(y!=x){ FAIL("not periodic"); return 0; }
    *px=x; return 1; }
/* move q (mirror image if mir) at window i; returns the number of flips, 0 if the windows do not fit, -1 on failure */
static int domove(u64*px,int i,const Move*q,int mir){
    int L[64],f[64],w=windows(*px,L,f); if(w<q->k) return 0; int len=0; for(int a=0;a<q->k;a++){ int want= mir? q->from[q->k-1-a]:q->from[a]; if(L[(i+a)%w]!=want) return 0; len+=want+(a?2:0); }
    int pos=f[i], nf=0; u64 x=*px, W0=walls(x)&~region(pos,len);
    if(!strncmp(q->name,"(e)",3)){ int t=0; u64 y=x; while(t<4&&!rd(y,pos,"00011000",len,0)){ y=F_(y); t++; } if(t==4){ nphase+=count; if(!step(&x,pos,len,&PH,mir)) return -1; nf++; } }
    for(int a=0;a<q->ns;a++){ if(!step(&x,pos,len,&q->s[a],mir)) return -1; nf++; }
    int L2[64],f2[64],w2=windows(x,L2,f2); if(w2!=w-q->k+q->l) { FAIL("number of windows"); return -1; }
    int s=-1; for(int a=0;a<w2;a++) if(f2[a]==pos) s=a; if(s<0){ FAIL("place"); return -1; }
    for(int a=0;a<w2;a++){ int want= a<q->l? (mir? q->to[q->l-1-a]:q->to[a]) : L[(i+q->k+a-q->l)%w]; if(L2[(s+a)%w2]!=want){ FAIL("windows after the move %s",q->name); return -1; } }
    if((walls(x)&~region(pos,len))!=W0){ FAIL("walls outside"); return -1; }
    if(count){ nmoves++; if(w==q->k) nonce++; } if(nf>maxflip) maxflip=nf; *px=x; return nf; }
static const Move* mv(const char*nm){ for(int i=0;i<NM;i++) if(!strcmp(M0[i].name,nm)) return &M0[i]; exit(9); }
static long nst=0,npath=0; static int maxmoves=0; static int paths=0; static long perm[NM][2];
static int nn1(u64 x){ int L[64],w=windows(x,L,0),c=0; for(int i=0;i<w;i++) c+=L[i]!=1; return c; }
/* the path of Lemma 4(a), by the proof: two neighbours among the windows whose length is not 1; the left one is moved to the right */
static void lemma4a(u64 x){ int cnt=0; while(nn1(x)>1){ int L[64],w=windows(x,L,0),i=0; while(L[i]==1) i++; 
        for(;;){ w=windows(x,L,0); int nxt=(i+1)%w; if(L[nxt]!=1) break; const Move*q= L[i]==2? mv("(a) 12->21"):mv("(b) 31->13"); if(domove(&x,i,q,L[i]==2)<=0){ FAIL("Lemma 4(a): move"); return; } cnt++;
            i=nxt; }                 /* no wall changes its place in the order, or window 0 would not begin after the first wall: tested by the next move */
        int a=L[i],b=L[(i+1)%w],before=nn1(x),r; if(a==2&&b==2) r=domove(&x,i,mv("(c) 22->31"),0); else if(a==3&&b==2) r=domove(&x,i,mv("(d) 32->111"),0); else if(a==2&&b==3) r=domove(&x,i,mv("(d) 32->111"),1); else r=domove(&x,i,mv("(e) 33->112"),0);
        if(r<=0){ FAIL("Lemma 4(a): %d %d",a,b); return; } cnt++; if(nn1(x)>=before){ FAIL("number of windows with length not 1 did not fall"); return; } }
    npath++; if(cnt>maxmoves) maxmoves=cnt; }
static void test(u64 x){ nst++;
    { u64 y=x; int p=0; do{ y=F_(y); p++; }while(y!=x&&p<=2); if(y!=x) FAIL("tight state not periodic"); }
    int L[64],f[64],w=windows(x,L,f); for(int q=0;q<NM;q++) for(int mir=0;mir<2;mir++) for(int i=0;i<w;i++){ u64 y=x; int r=domove(&y,i,&M0[q],mir); if(r) perm[q][mir]++; if(r<0) FAIL("move %s mirror %d at %d of %llx",M0[q].name,mir,i,(unsigned long long)x); }
    count=0; if(paths&&n>=10) lemma4a(x);
    count=1; }
static void gen(int at,u64 x){            /* windows from cell at on; wall after each window */
    if(at==n){ test(x); return; }
    for(int l=1;l<=3;l++) if(at+l+2<=n){ u64 y=x|(3ULL<<(at+l)); gen(at+l+2,y); if(l==3) gen(at+l+2,y|1ULL<<(at+1)); } }
static void lemma4b(void){ int q=n/3,r=n%3; long steps=0; u64 x=0; int at=0; 
    if(r){ int l=r+1; x|=3ULL<<l; at=l+2; for(int i=1;i<q;i++){ x|=3ULL<<(at+1); at+=3; } if(at!=n){ FAIL("T-cycle"); return; }
        u64 seen=0; int place=0; for(int s=0;s<n;s++){ if(seen>>place&1){ FAIL("place twice"); } seen|=1ULL<<place; int L[64],f[64],w=windows(x,L,f),i=0; while(L[i]==1) i++; if(f[i]!=place||nn1(x)!=1){ FAIL("place"); return; }
            if(domove(&x,i,l==2?mv("(a) 12->21"):mv("(b) 31->13"),l==2)<=0){ FAIL("Lemma 4(b)"); return; } steps++; place=(place+3)%n; }
        if(place!=0||seen!=MASK) FAIL("not all places"); }
    else { for(int i=0;i<q;i++) x|=6ULL<<(3*i); int L[64],f[64],w=windows(x,L,f),i=0; while(f[i]!=0) i++;
        if(domove(&x,i,mv("(d) 111->32"),0)<=0){ FAIL("first"); return; } steps++; 
        for(int s=0;s<q-3;s++){ w=windows(x,L,f); i=0; while(L[i]!=2) i++; if(s==0&&f[i]!=5) FAIL("window of length 2 at %d",f[i]); if(domove(&x,i,mv("(a) 12->21"),1)<=0){ FAIL("moving"); return; } steps++; int L3[64],f3[64],w3=windows(x,L3,f3),ok=0; for(int a=0;a<w3;a++) ok|= f3[a]==5&&L3[a]==1; if(!ok) FAIL("window {5}"); }
        w=windows(x,L,f); i=0; while(L[i]!=2) i++; if(L[(i+1)%w]!=3||f[(i+1)%w]!=0) FAIL("neighbour of {0,1,2}"); if(domove(&x,i,mv("(d) 32->111"),1)<=0){ FAIL("last"); return; } steps++;
        for(int j=0;j<n;j++) if((int)(x>>j&1)!=(j%3!=2)) { FAIL("residue 2"); break; } }
    printf("n=%d: Lemma 4(b): %s, %ld moves, failures %ld\n",n,r?"the window of length 2 or 3 visits all n places in steps of 3":"zeros 0 mod 3 -> 2 mod 3 by the path of the proof",steps,bad); }
int main(int argc,char**argv){ ring(atoi(argv[1])); paths=argc>2&&!strcmp(argv[2],"paths"); int only4b=argc>2&&!strcmp(argv[2],"4b");
    if(!only4b){ gen(0,0); printf("n=%d: tight states with a window that begins at 0: %ld, moves %ld (one wall twice %ld, opposite phases %ld), flips %ld, most flips in a move %d; by move and mirror image:",n,nst,nmoves,nonce,nphase,nflips,maxflip); for(int q=0;q<NM;q++) printf(" %s %ld/%ld",M0[q].name,perm[q][0],perm[q][1]); 
        if(paths) printf("; Lemma 4(a): %ld paths, at most %d moves",npath,maxmoves);
        printf("; failures %ld\n",bad); }
    if(n>=10) lemma4b();
    return bad!=0; }
