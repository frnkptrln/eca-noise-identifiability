/* Rule 45 on 64 cells: the orbit of e_0 (seed 0) or 1 + e_0 (seed 1), up to rotation, with checkpoints.
   Two different states have the same image only if both vanish on all cells of one parity class (or are alternating).  So an orbit can run into a
   rotation of itself only at the image of such a state ("marked" state).  Every marked state is stored in its least rotation; if one occurs a second time, the
   orbit is closed up to rotation, and as the state is not constant, no state of the orbit is ever constant.
   Usage: bahn64 seed file [seconds]     cell i = bit i;  file: text, "step state" of every marked state, and the current state */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <time.h>
typedef uint64_t u;
#ifndef N
#define N 64
#endif
#define M (~0ull>>(64-N))                       /* the ring of N <= 64 cells, N even; N = 64 is the case that matters, smaller N are for tests */
#define E (0x5555555555555555ull&M)
#define O (0xaaaaaaaaaaaaaaaaull&M)
static inline u rl(u x){return (x<<1|x>>(N-1))&M;} static inline u rr(u x){return (x>>1|x<<(N-1))&M;}
static u slow(u x){ u a=rl(x),c=rr(x),y=0; for(int v=0;v<8;v++) if(45>>v&1) y|=((v&4)?a:~a)&((v&2)?x:~x)&((v&1)?c:~c); return y&M; }
static inline u G(u x){ return (rl(x)^(x|~rr(x)))&M; }
static u canon(u x){ u b=x; for(int j=1;j<N;j++){ u y=(x<<j|x>>(N-j))&M; if(y<b) b=y; } return b; }
static int per(u x){ for(int p=1;p<N;p++) if(N%p==0&&((x<<p|x>>(N-p))&M)==x) return p; return N; }
static u *S,*X,*C; static long m=0,cap=0;
static long find(u c){ for(long i=0;i<m;i++) if(C[i]==c) return i; return -1; }
static void add(u s,u x){ if(m==cap){cap=cap?2*cap:4096; S=realloc(S,8*cap);X=realloc(X,8*cap);C=realloc(C,8*cap);} S[m]=s;X[m]=x;C[m]=canon(x);m++; }
int main(int argc,char**argv){
  int seed=atoi(argv[1]); const char*fn=argv[2]; double limit=argc>3?atof(argv[3]):1e18; u x=seed?M^1:1ull,s=0;
  u r=88172645463325252ull; for(int i=0;i<1000000;i++){ r^=r<<13;r^=r>>7;r^=r<<17; if(G(r&M)!=slow(r&M)) return 1; }
  FILE*f=fopen(fn,"r"); if(f){ char t[16]; unsigned long long a,b; while(fscanf(f,"%15s %llu %llx",t,&a,&b)==3){ if(!strcmp(t,"mark")) add(a,b); else if(!strcmp(t,"now")){ s=a; x=b; } else return 2; } fclose(f); }
  else if((x&E)==0||(x&O)==0) add(0,x);
  double t0=time(0),last=t0; char tmp[512]; snprintf(tmp,512,"%s.neu",fn); u s0=s;
  for(;;){
    /* 2^28 pairs of steps: w = not G(x), then G(G(x)) = rl(w) ^ (w & ~rr(w)) */
    for(long k=0;k<(1l<<(N==64?28:16));k++){
      u w=rl(x)^(rr(x)&~x);                                              /* w = not G(x) */
      if(__builtin_expect((~w&E)==0||(~w&O)==0,0)){ u y=~w&M,c=canon(y); long i=find(c); printf("mark %llu %016llx per %d -> %d\n",(unsigned long long)s+1,(unsigned long long)y,per(y),per(G(y)));
        if(i>=0||y==0){ printf("CLOSED at step %llu, state %016llx; earlier at step %llu, state %016llx\n",(unsigned long long)s+1,(unsigned long long)y,i>=0?(unsigned long long)S[i]:0ull,i>=0?(unsigned long long)X[i]:0ull); fflush(stdout); add(s+1,y); goto save; }
        add(s+1,y); }
      x=rl(w)^(w&~rr(w)); s+=2;
      if(__builtin_expect((x&E)==0||(x&O)==0,0)){ u c=canon(x); long i=find(c); printf("mark %llu %016llx per %d -> %d\n",(unsigned long long)s,(unsigned long long)x,per(x),per(G(x)));
        if(i>=0||x==0){ printf("CLOSED at step %llu, state %016llx; earlier at step %llu, state %016llx\n",(unsigned long long)s,(unsigned long long)x,i>=0?(unsigned long long)S[i]:0ull,i>=0?(unsigned long long)X[i]:0ull); fflush(stdout); add(s,x); goto save; }
        add(s,x); }
    }
    double t=time(0); int end=t-t0>limit; if(t-last<60&&!end) continue; last=t;
    printf("step %llu, %ld marked, %.3f ns per step\n",(unsigned long long)s,m,(t-t0)*1e9/(double)(s-s0)); fflush(stdout);
save: f=fopen(tmp,"w"); for(long i=0;i<m;i++) fprintf(f,"mark %llu %016llx\n",(unsigned long long)S[i],(unsigned long long)X[i]); fprintf(f,"now %llu %016llx\n",(unsigned long long)s,(unsigned long long)x); fclose(f); rename(tmp,fn);
    if(m&&(find(C[m-1])<m-1||X[m-1]==0)) return 0; if(end) return 3;
  }
}
