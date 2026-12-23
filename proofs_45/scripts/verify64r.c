/* verify64.c with a record of the finished segments, so that a run that is interrupted can be continued (23 December 2026).
   As verify64.c: every segment between consecutive logged states of one chain of ketten64 (rule 45, 64 cells) is recomputed with plain 64-bit
   operations (formula (1) of proofs_45/PROOF_45.md, checked against the rule number), then the link is checked: the image of the state at the
   link is a rotation of the image of the mark it names.  New: after each segment one line "ok q from to state" (or "WRONG ...") is appended to the
   record file and written to disk; at the start the lines "ok" of the record are read, compared with the log (steps and end state of the segment)
   and not computed again.  The lines that differ from verify64.c are marked "record".
   Usage: verify64r log chain threads record */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <pthread.h>
#include <time.h>
#include <unistd.h>
typedef uint64_t u;
static inline u G(u x){ return (x<<1|x>>63)^(x|~(x>>1|x<<63)); }
static u slow(u x){ u a=x<<1|x>>63,c=x>>1|x<<63,y=0; for(int v=0;v<8;v++) if(45>>v&1) y|=((v&4)?a:~a)&((v&2)?x:~x)&((v&1)?c:~c); return y; }
static u *S,*X; static long *Pm,np=0; static long m=0; static long next=0,bad=0,done=0; static pthread_mutex_t mu=PTHREAD_MUTEX_INITIALIZER; static u total=0,stepsdone=0; static long *order; static char *isdone; static FILE *rec; static long fromrecord=0;   /* record */
static void *work(void*a){ (void)a; for(;;){ pthread_mutex_lock(&mu); long q=-1; while(next<m-1){ long c=order[next++]; if(!isdone[c]){ q=c; break; } } pthread_mutex_unlock(&mu); if(q<0) return 0;   /* record: segments of the record are skipped */
    u x=X[q],n=S[q+1]-S[q]; for(u t=0;t<n;t++){ x=G(x); }
    pthread_mutex_lock(&mu); if(x!=X[q+1]){ bad++; printf("WRONG segment %ld: step %llu to %llu\n",q,(unsigned long long)S[q],(unsigned long long)S[q+1]); } done++; stepsdone+=n;
    fprintf(rec,"%s %ld %llu %llu %016llx\n",x==X[q+1]?"ok":"WRONG",q,(unsigned long long)S[q],(unsigned long long)S[q+1],(unsigned long long)x); fflush(rec); fsync(fileno(rec));   /* record */
    pthread_mutex_unlock(&mu); } }
static int cmp(const void*a,const void*b){ long i=*(long*)a,j=*(long*)b; u li=S[i+1]-S[i],lj=S[j+1]-S[j]; return li<lj?1:li>lj?-1:0; }
int main(int argc,char**argv){ FILE*f=fopen(argv[1],"r"); long K=atol(argv[2]); int th=atoi(argv[3]); char line[200]; S=malloc(8*4000000); X=malloc(8*4000000); Pm=malloc(8*4000000); int linkonly=0; if(argc<5){ printf("usage: verify64r log chain threads record\n"); return 2; }   /* record */ u lk_s=0,lk_x=0; long k2=-1,i2=-1;
  u r=0x2545F4914F6CDD1Dull; for(int i=0;i<1000000;i++){ r^=r<<13;r^=r>>7;r^=r<<17; if(G(r)!=slow(r)){ printf("formula wrong\n"); return 1; } }
  while(fgets(line,200,f)){ long k,c,d; unsigned long long a,b;
    if(line[0]=='s'&&sscanf(line+1,"%ld %llx",&k,&a)==2&&k==K){ S[m]=0; X[m]=a; m++; }
    else if(line[0]=='m'&&sscanf(line+1,"%ld %llu %llx",&k,&a,&b)==3&&k==K){ if(m&&S[m-1]==a&&X[m-1]==b){ Pm[np++]=m-1; continue; } S[m]=a; X[m]=b; Pm[np++]=m; m++; }   /* Pm[j]: the index of mark j among the states */
    else if(line[0]=='l'&&sscanf(line+1,"%ld %llu %llx %ld %ld",&k,&a,&b,&c,&d)==5&&k==K){ lk_s=a; lk_x=b; k2=c; i2=d; } }
  if(k2<0){ printf("chain %ld has no link\n",K); return 1; }
  long nmarks=m; S[m]=lk_s; X[m]=lk_x; m++;                       /* the last segment ends at the state of the link */
  for(long i=1;i<m;i++){ if(S[i]<=S[i-1]){ printf("steps not increasing at %ld\n",i); return 1; } total+=S[i]-S[i-1]; }
  long marked=0; for(long i=1;i<m;i++){ u x=X[i]; int mk=(x&0x5555555555555555ull)==0||(x&0xaaaaaaaaaaaaaaaaull)==0; marked+=mk; if(x==0||x==~0ull||G(x)==0||G(x)==~0ull){ printf("constant at %ld\n",i); return 1; } }
  printf("chain %ld: start %016llx, %ld logged states after the start (%ld of them marked), link at step %llu to mark %ld of chain %ld; %llu steps to recompute\n",K,(unsigned long long)X[0],m-1,marked,(unsigned long long)lk_s,i2,k2,(unsigned long long)total); fflush(stdout);
  order=malloc(8*m); for(long i=0;i<m-1;i++) order[i]=i; qsort(order,m-1,8,cmp);
  isdone=calloc(m,1); rec=fopen(argv[4],"r");                                                                        /* record: read what earlier starts have finished */
  if(rec){ while(fgets(line,200,rec)){ long q; unsigned long long a,b,x; if(sscanf(line,"ok %ld %llu %llu %llx",&q,&a,&b,&x)!=4) continue;
      if(q<0||q>=m-1||a!=S[q]||b!=S[q+1]||x!=X[q+1]){ printf("record line does not fit the log: %s",line); return 1; }
      if(!isdone[q]){ isdone[q]=1; fromrecord++; done++; stepsdone+=S[q+1]-S[q]; } } fclose(rec); }
  rec=fopen(argv[4],"a"); if(!rec){ printf("cannot write the record\n"); return 1; }
  printf("record %s: %ld of %ld segments (%.1f %% of the steps) finished in earlier starts and not computed again\n",argv[4],fromrecord,m-1,100.0*stepsdone/total); fflush(stdout);
  pthread_t T[16]; time_t t0=time(0); if(linkonly){ printf("only the link is checked in this run\n"); next=m; done=m-1; } for(int i=0;i<th&&!linkonly;i++) pthread_create(&T[i],0,work,0);
  for(;!linkonly;){ struct timespec w={60,0}; nanosleep(&w,0); pthread_mutex_lock(&mu); long d=done; u sd=stepsdone; pthread_mutex_unlock(&mu); printf("%ld s: %ld of %ld segments, %.1f %% of the steps, %ld wrong\n",(long)(time(0)-t0),d,m-1,100.0*sd/total,bad); fflush(stdout); if(d==m-1) break; }
  for(int i=0;i<th&&!linkonly;i++) pthread_join(T[i],0);
  /* the link: mark i2 of chain k2 */
  if(k2!=K){ printf("link to another chain: check that chain too\n"); return bad!=0; }
  if(i2>=np){ printf("mark %ld does not exist\n",i2); return 1; } u y=X[Pm[i2]],z1=G(lk_x),z2=G(y); int rot=-1; for(int j=0;j<64;j++){ u w=j?(z2<<j|z2>>(64-j)):z2; if(w==z1){rot=j;break;} }
  if(linkonly) printf("stretches: not recomputed in this run. Link:"); else printf("segments: %ld wrong of %ld (%ld computed in this start, %ld in earlier starts, by the record). Link:",bad,m-1,m-1-fromrecord,fromrecord); printf(" image of the state at step %llu = image of the state at step %llu (mark %ld), rotated by %d cells; that image is %s.\n",(unsigned long long)lk_s,(unsigned long long)S[Pm[i2]],i2,rot,(z2==0||z2==~0ull)?"CONSTANT":"not constant");
  if(!bad&&rot>=0&&z2!=0&&z2!=~0ull) printf("%s: F^%llu(x0) is the rotation by %d cells of F^%llu(x0), and not constant; so the orbit of x0 never becomes constant.\n",linkonly?"LINK VERIFIED":"VERIFIED",(unsigned long long)(lk_s+1),rot,(unsigned long long)(S[Pm[i2]]+1));
  (void)nmarks; return bad!=0||rot<0; }
