/* full.c -- verifying session, night of 22 to 23 December 2026.
 * Rule 122 on a ring of n cells (even n <= 26), by enumeration of all 2^n states.
 * Own code; nothing of the author's programs is used.  Bit i of a word is cell i.
 * Output: the one-flip graph G1 on the cycles (not on rotation classes), its strongly connected components and
 * closed classes, and a line "CHECK name ok|FAIL" for every statement of PROOF_122_even.md that can be tested
 * on all states.
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static int n, m;
static uint32_t NS, mask;
static inline uint32_t rl(uint32_t x){ return ((x<<1)|(x>>(n-1)))&mask; }   /* (rl x)_i = x_{i-1} = sigma x */
static inline uint32_t rr(uint32_t x){ return ((x>>1)|(x<<(n-1)))&mask; }   /* (rr x)_i = x_{i+1} */
static inline uint32_t F(uint32_t x){ uint32_t A=rl(x), C=rr(x); return ((~x&(A|C))|(x&(A^C)))&mask; }
static uint32_t Fslow(uint32_t x){ /* from the rule number */
  uint32_t y=0; for(int i=0;i<n;i++){ int a=(x>>((i+n-1)%n))&1, b=(x>>i)&1, c=(x>>((i+1)%n))&1;
    if((122>>(4*a+2*b+c))&1) y|=1u<<i; } return y; }
static inline uint32_t rot(uint32_t x,int k){ k%=n; if(k<0)k+=n; if(k==0) return x; return ((x<<k)|(x>>(n-k)))&mask; }
static inline uint32_t iso(uint32_t x){ return x&~rl(x)&~rr(x)&mask; }      /* centres of the code 010 */
static int codes(uint32_t x){ uint32_t A=rl(x),C=rr(x); int r=0;
  for(int v=0;v<8;v++){ uint32_t t=((v&4)?A:~A)&((v&2)?x:~x)&((v&1)?C:~C)&mask; if(t) r|=1<<v; } return r; }
static int kappa(uint32_t x){ /* number of runs of odd length; 0 for the constant states */
  uint32_t w=(x^rr(x))&mask; /* w_i = 1 iff wall between i and i+1 */
  if(!w) return 0; int first=-1, prev=-1, k=0;
  for(int i=0;i<n;i++) if((w>>i)&1){ if(first<0) first=i; else if((i-prev)&1) k++; prev=i; }
  if((first+n-prev)&1) k++; return k; }

static uint32_t *cid; static uint8_t *per;
#define TEMP 0xFFFFFFFFu
static uint32_t ncyc=0, capc=0; static uint32_t *clen,*crep; static uint8_t *ccodes; static int *ckap;
static void newcyc(void){ if(ncyc+2>capc){ capc=capc?2*capc:1024; clen=realloc(clen,capc*4); crep=realloc(crep,capc*4);
   ccodes=realloc(ccodes,capc); ckap=realloc(ckap,capc*sizeof(int)); } ncyc++; clen[ncyc]=0; crep[ncyc]=TEMP; ccodes[ncyc]=0; ckap[ncyc]=-1; }

/* hash set of edges */
static uint64_t *hs; static uint64_t hcap=0, hcnt=0;
static void hins(uint64_t k){
  if(2*(hcnt+1)>hcap){ uint64_t oc=hcap; uint64_t *o=hs; hcap=hcap?2*hcap:1<<16; hs=malloc(hcap*8); memset(hs,0xFF,hcap*8); hcnt=0;
    for(uint64_t i=0;i<oc;i++) if(o[i]!=~0ull) hins(o[i]); free(o); }
  uint64_t h=(k*0x9E3779B97F4A7C15ull)>>20; h&=hcap-1;
  while(hs[h]!=~0ull){ if(hs[h]==k) return; h=(h+1)&(hcap-1);} hs[h]=k; hcnt++; }
static int cmp64(const void*a,const void*b){ uint64_t x=*(const uint64_t*)a,y=*(const uint64_t*)b; return x<y?-1:x>y; }
static int fails=0;
static void chk(const char*name,int ok,const char*note){ printf("CHECK %-28s %s %s\n",name,ok?"ok":"FAIL",note?note:""); if(!ok) fails++; }

int main(int argc,char**argv){
  n=atoi(argv[1]); if(n<4||n>26||(n&1)){ fprintf(stderr,"even n in 4..26\n"); return 1; }
  m=n/2; NS=1u<<n; mask=NS-1;
  { uint32_t lim=NS<(1u<<14)?NS:(1u<<14); for(uint32_t x=0;x<lim;x++) if(F(x)!=Fslow(x)){ printf("rule formula wrong\n"); return 1; }
    for(uint32_t k=0;k<2000;k++){ uint32_t x=(k*2654435761u)&mask; if(F(x)!=Fslow(x)){ printf("rule formula wrong\n"); return 1; } } }
  cid=calloc(NS,4); per=calloc(NS/8+1,1);
  uint32_t pcap=1<<16, *path=malloc(pcap*4);
  uint64_t nper=0;
  for(uint32_t s=0;;s++){
    if(!cid[s]){ uint32_t len=0, cur=s;
      while(cid[cur]==0){ cid[cur]=TEMP; if(len==pcap){ pcap*=2; path=realloc(path,pcap*4);} path[len++]=cur; cur=F(cur); }
      uint32_t id;
      if(cid[cur]==TEMP){ newcyc(); id=ncyc; uint32_t k=len-1; while(path[k]!=cur) k--;
        for(uint32_t i=k;i<len;i++){ uint32_t x=path[i]; per[x>>3]|=1<<(x&7); clen[id]++; if(x<crep[id]) crep[id]=x; ccodes[id]|=codes(x); nper++; }
      } else id=cid[cur];
      for(uint32_t i=0;i<len;i++) cid[path[i]]=id; }
    if(s==mask) break; }
#define PER(x) ((per[(x)>>3]>>((x)&7))&1)
  uint32_t codd=0, ceven=0; for(int i=0;i<n;i++){ if(i&1) codd|=1u<<i; else ceven|=1u<<i; }
  uint32_t Z=cid[0], CB=cid[codd];
  uint32_t T=(1u<<(n-1))|1u|2u, Dn=codd|1u;
  printf("rule=122\nn=%d\ncycles=%u\nperiodic_states=%llu\n",n,ncyc,(unsigned long long)nper);
  chk("F(c_odd)=c_even,CB 2-cycle", F(codd)==ceven && F(ceven)==codd && cid[ceven]==CB && clen[CB]==2 && clen[Z]==1 && F(0)==0, "");

  /* ---- Lemma 1, Proposition 4(a), Lemma 11 on all states */
  { int a_ok=1,b_ok=1,c_ok=1,d_ok=1,p4a=1,l11=1; uint64_t cnt=0, nN=0;
    for(uint32_t x=0;;x++){ uint32_t A=rl(x),C=rr(x),y=F(x);
      if(y!=(((A^C))^(A&~x&C&mask))) d_ok=0;
      if(!iso(x)){ nN++; if(y!=((A|x|C)&~(A&x&C)&mask)) a_ok=0; if(iso(y)) b_ok=0;
        if(n<=22 && x!=0 && x!=mask){ if(kappa(y)>kappa(x)) l11=0; } }
      else if(PER(x) && x!=codd && x!=ceven) c_ok=0;
      int onpar=(x!=0)&&(((x&codd)==0)||((x&ceven)==0)); if(cid[x]==CB) cnt++; if((cid[x]==CB)!=onpar) p4a=0;
      if(x==mask) break; }
    chk("Lemma1(a)",a_ok,""); chk("Lemma1(b)",b_ok,""); chk("Lemma1(c)",c_ok,""); chk("Lemma1(d)",d_ok,"");
    char buf[100]; sprintf(buf,"states ending on CB=%llu, 2^(m+1)-2=%llu",(unsigned long long)cnt,(unsigned long long)((1ull<<(m+1))-2));
    chk("Prop4(a)",p4a && cnt==(1ull<<(m+1))-2,buf);
    sprintf(buf,"states without 010: %llu%s",(unsigned long long)nN,n<=22?"":" (kappa test skipped, n>22)"); chk("Lemma11",l11,buf); }

  /* ---- Theorem 2, t <= 8n, by the formula on the ring of n+2 cells */
  { int ok=1; int n2=n+2; uint32_t m2=(n2==32)?0xFFFFFFFFu:((1u<<n2)-1); uint32_t a=1u; /* e_0 on Z/(n+2) */
    uint32_t x=T;
    for(int t=0;t<=8*n;t++){ a=(((a<<1)|(a>>(n2-1)))^((a>>1)|(a<<(n2-1))))&m2; /* A_t = L^(t+1) e_0 */
      uint32_t pred=0;
      for(int j=-m+1;j<=m;j++){ int aj=j<0?-j:j; int idx=((aj&1)==((t+1)&1))?aj:aj+1; int v=(a>>idx)&1; if(v) pred|=1u<<((j+n)%n); }
      if(pred!=x) ok=0; x=F(x); }
    chk("Theorem2 (t<=8n)",ok,""); }
  /* ---- Corollary 3 */
  { uint32_t x=T,y=Dn; for(int t=0;t<m-1;t++){ x=F(x); y=F(y);} chk("Cor3(a)",x==y && cid[Dn]==cid[T],"");
    int pw=((n+2)&(n+1))==0; int a=0; while(((n+2)>>a)%2==0) a++; int thr=(1<<(a-1))-1;
    int reach=(cid[T]==Z); int first=-1; x=T; for(int t=0;t<=4*n && first<0;t++){ if(x==0) first=t; x=F(x);} 
    char buf[100]; sprintf(buf,"reaches 0: %d, first time %d, m=%d",reach,first,m);
    chk("Cor3(b)",reach==pw && (!pw || first==m),buf);
    int okc=1; x=T; for(int t=0;t<=4*n;t++){ if((int)PER(x)!=(t>=thr)) okc=0; x=F(x);} sprintf(buf,"a=%d threshold=%d",a,thr); chk("Cor3(c)",okc,buf);
    chk("Cor3(d)",(int)PER(T)==(n%4==0) && cid[T]!=CB,""); }
  /* ---- Lemma 8 */
  { int ok=1, okp=1; for(uint32_t y=0;y<(1u<<m);y++){ uint32_t x=0,l=0,z=0; for(int i=0;i<m;i++){ if((y>>i)&1) x|=3u<<(2*i);
        if(((y>>i)^(y>>((i+1)%m)))&1) l|=1u<<i; } for(int i=0;i<m;i++) if((l>>i)&1) z|=3u<<(2*i);
      if(F(x)!=rl(z)) ok=0; if((m&1) && !(__builtin_popcount(y)&1) && !PER(x)) okp=0; }
    chk("Lemma8",ok,""); chk("Lemma8 periodic (m odd)",okp,(m&1)?"":"(m even: not applicable)"); }
  /* ---- Proposition 9 */
  if(n%8==6){ uint32_t x=0; int pos=2; while(pos<n){ for(int i=0;i<4;i++) x|=1u<<(pos+i); pos+=8; } /* 00 (1111 0000)^k 1111 */
    uint32_t b=x^4u; chk("Prop9", PER(x) && x!=0 && x!=codd && x!=ceven && F(F(b))==mask && F(F(F(b)))==0 && cid[x]!=Z && cid[x]!=CB,""); }

  /* ---- one-flip graph */
  for(uint32_t x=0;;x++){ if(PER(x)){ uint32_t c=cid[x]; for(int j=0;j<n;j++){ uint32_t d=cid[x^(1u<<j)]; if(d!=c) hins(((uint64_t)c<<32)|d); } }
    if(x==mask) break; }
  uint64_t ne=hcnt; uint64_t *E=malloc((ne+1)*8); { uint64_t k=0; for(uint64_t i=0;i<hcap;i++) if(hs[i]!=~0ull) E[k++]=hs[i]; }
  qsort(E,ne,8,cmp64);
  printf("edges=%llu\n",(unsigned long long)ne);
  uint32_t *off=calloc(ncyc+2,4); for(uint64_t i=0;i<ne;i++) off[(E[i]>>32)+1]++; for(uint32_t c=1;c<=ncyc+1;c++) off[c]+=off[c-1];
  /* off[c] .. off[c+1]-1 index E for source c (E sorted by source) */
  /* Tarjan, iterative */
  uint32_t *idx=calloc(ncyc+1,4),*low=calloc(ncyc+1,4),*scc=calloc(ncyc+1,4),*stk=malloc((ncyc+1)*4),*cs=malloc((ncyc+1)*4),*ci=malloc((ncyc+1)*4);
  uint8_t *onst=calloc(ncyc+1,1); uint32_t counter=0, sp=0, nscc=0;
  for(uint32_t r=1;r<=ncyc;r++) if(!idx[r]){ uint32_t cp=0; cs[0]=r; ci[0]=off[r]; idx[r]=low[r]=++counter; stk[sp++]=r; onst[r]=1;
    while(1){ uint32_t v=cs[cp]; if(ci[cp]<off[v+1]){ uint32_t w=(uint32_t)E[ci[cp]++];
        if(!idx[w]){ idx[w]=low[w]=++counter; stk[sp++]=w; onst[w]=1; cp++; cs[cp]=w; ci[cp]=off[w]; }
        else if(onst[w] && idx[w]<low[v]) low[v]=idx[w]; }
      else { if(low[v]==idx[v]){ nscc++; uint32_t w; do{ w=stk[--sp]; onst[w]=0; scc[w]=nscc; }while(w!=v); }
        if(cp==0) break; cp--; if(low[v]<low[cs[cp]]) low[cs[cp]]=low[v]; } } }
  uint8_t *open=calloc(nscc+1,1); uint32_t *ssize=calloc(nscc+1,4); uint8_t *scodes=calloc(nscc+1,1);
  for(uint64_t i=0;i<ne;i++){ uint32_t c=E[i]>>32,d=(uint32_t)E[i]; if(scc[c]!=scc[d]) open[scc[c]]=1; }
  for(uint32_t c=1;c<=ncyc;c++){ ssize[scc[c]]++; scodes[scc[c]]|=ccodes[c]; }
  uint32_t nclosed=0, K=0; for(uint32_t s=1;s<=nscc;s++) if(!open[s]){ nclosed++; K=s; }
  printf("sccs=%u\nclosed_classes=%u\n",nscc,nclosed);
  for(uint32_t s=1;s<=nscc;s++) if(!open[s]){ printf("closed_class: size=%u codes=",ssize[s]); for(int v=0;v<8;v++) if((scodes[s]>>v)&1) printf("%d",v);
     printf(" zero_in=%d cb_in=%d\n",scc[Z]==s,scc[CB]==s); }
  /* degrees at {0} and CB; paths to {0} */
  uint32_t indZ=0,indCB=0,outZ=0,outCB=0; for(uint64_t i=0;i<ne;i++){ uint32_t c=E[i]>>32,d=(uint32_t)E[i]; if(d==Z) indZ++; if(d==CB) indCB++; if(c==Z) outZ++; if(c==CB) outCB++; }
  /* reverse reachability of {0} */
  uint8_t *reach=calloc(ncyc+1,1); reach[Z]=1; uint32_t nreach=1; { int ch=1; while(ch){ ch=0; for(uint64_t i=0;i<ne;i++){ uint32_t c=E[i]>>32,d=(uint32_t)E[i]; if(reach[d]&&!reach[c]){ reach[c]=1; nreach++; ch=1; } } } }
  printf("in_degree_of_zero=%u\ncycles_with_path_to_zero=%u\nin_degree_of_cb=%u\nout_degree_of_zero=%u\nout_degree_of_cb=%u\n",indZ,nreach,indCB,outZ,outCB);
  printf("zero_in_closed=%d cb_in_closed=%d\n",!open[scc[Z]],!open[scc[CB]]);
  /* rotation classes of cycles */
  { uint32_t rc=0; for(uint32_t c=1;c<=ncyc;c++){ int least=1; for(int s=1;s<n;s++) if(cid[rot(crep[c],s)]<c) least=0; if(least) rc++; } printf("rotation_classes_of_cycles=%u\n",rc); }

  /* ---- Proposition 4(b),(c) */
  { int pw=((n+2)&(n+1))==0; uint8_t *isOm=calloc(ncyc+1,1); for(int s=0;s<n;s++) isOm[cid[rot(T,s)]]=1;
    int okb=(outZ==1); for(uint64_t i=0;i<ne;i++){ uint32_t c=E[i]>>32,d=(uint32_t)E[i]; if(c==Z && d!=CB) okb=0; if(c==CB && !isOm[d]) okb=0; }
    uint32_t nOm=0; for(uint32_t c=1;c<=ncyc;c++) if(isOm[c]) nOm++; if(outCB!=nOm) okb=0;
    if(pw){ if(!(nOm==1 && isOm[Z])) okb=0; } else { if(isOm[Z]||isOm[CB]) okb=0; }
    char buf[100]; sprintf(buf,"rotations of Omega: %u, out-degree of CB: %u",nOm,outCB); chk("Prop4(b)",okb,buf);
    /* (c) */
    uint8_t *hasT=calloc(ncyc+1,1), *toCB=calloc(ncyc+1,1); for(int s=0;s<n;s++){ uint32_t x=rot(T,s); if(PER(x)) hasT[cid[x]]=1; }
    for(uint64_t i=0;i<ne;i++){ uint32_t c=E[i]>>32,d=(uint32_t)E[i]; if(d==CB) toCB[c]=1; }
    int okc=1; for(uint32_t c=1;c<=ncyc;c++){ if(c==Z||c==CB) continue; if(toCB[c]!=hasT[c]) okc=0; if(n%4==0){ if(toCB[c]!=isOm[c]) okc=0; } else if(toCB[c]) okc=0; }
    if(!toCB[Z]) okc=0; sprintf(buf,"in-degree of CB: %u",indCB); chk("Prop4(c)",okc,buf);
    /* Proposition 5 */
    if(n>=8 && !pw){ int ok=1; for(uint32_t c=1;c<=ncyc;c++) if(isOm[c] && ccodes[c]!=(0xFF&~4)) ok=0; chk("Prop5",ok,""); }
    /* Theorem 7 */
    if(n>=8){
      if(n%4==0){ int ok=(scc[Z]==scc[CB]); uint8_t *toZ=calloc(ncyc+1,1); for(uint64_t i=0;i<ne;i++) if((uint32_t)E[i]==Z) toZ[E[i]>>32]=1;
        for(uint32_t c=1;c<=ncyc;c++) if(isOm[c] && (scc[c]!=scc[Z] || !toZ[c] || !toCB[c])) ok=0; chk("Thm7(a)",ok,""); }
      else { int ok=1; for(uint32_t s=1;s<=nscc;s++) if(!open[s] && ((scc[Z]==s)!=(scc[CB]==s))) ok=0; chk("Thm7(b)",ok,""); }
      int Zn=(indZ==0);
      if(nclosed==1){ /* Theorem A: the selected cycles are the cycles of K */
        int kzero=(scodes[K]==0xFF); int cbsel=(scc[CB]==K), zsel=(scc[Z]==K);
        char buf2[120]; sprintf(buf2,"unique closed class: kstar=%d cb_selected=%d zero_selected=%d",kzero?0:1,cbsel,zsel);
        chk("Thm7(c) via Thm A",cbsel==zsel,buf2);
        if(!pw) chk("Thm6 via Thm A",kzero==cbsel,buf2);
        if(n%4==2 && !pw && Zn) chk("Thm7(d) via Thm A",!cbsel && !zsel && !kzero && open[scc[Z]] && open[scc[CB]],buf2);
        printf("kstar_by_theorem_A=%d\n",kzero?0:1);
      } else printf("NOTE more than one closed class: selection not decided by G1 alone\n");
      if(nreach==ncyc){ int ok=(nclosed==1 && scc[Z]==K && scc[CB]==K); if(!pw){ if(scodes[K]!=0xFF) ok=0; } else { if(ssize[K]!=2) ok=0; } chk("Thm7(e)",ok,"hypothesis holds"); }
      else printf("NOTE Thm7(e): hypothesis fails (not every cycle has a path to {0})\n");
      chk("Dichotomy (conjectured)",nreach==ncyc || Zn,Zn?"second case: no edge into {0}":"first case: every cycle has a path to {0}");
      chk("Cor10",!Zn || n%8==2,Zn?"Z(n) holds":"Z(n) fails");
    }
    printf("Z(n)=%d\n",indZ==0);
  }
  /* ---- Corollary 13: kappa on cycles */
  { int ok=1; int hist[64]; memset(hist,0,sizeof hist);
    for(uint32_t x=0;;x++){ if(PER(x)){ uint32_t c=cid[x]; if(c!=Z && c!=CB){ int k=kappa(x); if(ckap[c]<0) ckap[c]=k; else if(ckap[c]!=k) ok=0; } } if(x==mask) break; }
    for(uint32_t c=1;c<=ncyc;c++) if(c!=Z && c!=CB){ hist[ckap[c]]++; int q=n+ckap[c]; if((q&(q-1))==0) ok=0; }
    printf("cycles_by_kappa:"); for(int k=0;k<64;k++) if(hist[k]) printf(" %d:%d",k,hist[k]); printf("\n");
    chk("Cor13 (kappa constant; n+kappa not 2^j)",ok,""); }
  /* states without 010 that are not constant, by their number of odd runs: orbit reaches 0 / does not */
  if(n<=18){ long dead[64], alive[64]; memset(dead,0,sizeof dead); memset(alive,0,sizeof alive);
    for(uint32_t x=1;x<mask;x++) if(!iso(x)){ int k=kappa(x); if(cid[x]==Z) dead[k]++; else alive[k]++; }
    printf("kinks:"); for(int k=0;k<64;k++) if(dead[k]+alive[k]) printf("  %d: %ld/%ld",k,dead[k],alive[k]); printf("\n"); }
  /* basin of the zero state */
  { uint64_t bz=0; for(uint32_t x=0;;x++){ if(cid[x]==Z) bz++; if(x==mask) break; } printf("basin_of_zero_states=%llu\n",(unsigned long long)bz); }
  printf("FAILS=%d\n",fails);
  return 0; }
