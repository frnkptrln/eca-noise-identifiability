/* sample_classes.c -- verification session, own program.
 * A spot check of the completeness of the author's list of classes of cycles (classes22_N.txt) at a ring size N:
 * S pseudo-random states are followed to their cycles; the least rotation among the states of each cycle found
 * must be the representative of a class of the list.
 * usage: sample_classes N CLASSFILE S SEED
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int n; static uint64_t M;
static inline uint64_t rl(uint64_t x){ return ((x<<1)|(x>>(n-1)))&M; }
static inline uint64_t rr(uint64_t x){ return ((x>>1)|(x<<(n-1)))&M; }
static inline uint64_t F(uint64_t x){ uint64_t a=rl(x), c=rr(x); return (a^x^c)&~(a&x&c)&M; }
static inline uint64_t least_rot(uint64_t y){ uint64_t b=y, r=y; for(int i=1;i<n;i++){ r=rr(r); if(r<b) b=r; } return b; }
static uint64_t s64;
static inline uint64_t rnd(void){ s64^=s64<<13; s64^=s64>>7; s64^=s64<<17; return s64*0x2545F4914F6CDD1DULL; }
int main(int argc,char**argv){
    n=atoi(argv[1]); M=(1ULL<<n)-1; FILE*fc=fopen(argv[2],"r"); long S=atol(argv[3]); s64=strtoull(argv[4],0,10)|1;
    static uint64_t rep[100000]; static long hits[100000]; int ncl=0;
    unsigned long long id, r_, t_, L_; int a1,a2,a3,a4,a5,a6;
    while(fscanf(fc,"%llu %llx %llu %d %d %d %llu %d %d %d",&id,&r_,&t_,&a1,&a2,&a3,&L_,&a4,&a5,&a6)==10) rep[ncl++]=r_;
    long miss=0; uint64_t maxsteps=0;
    for(long s=0;s<S;s++){
        uint64_t w=rnd()&M, tort=w, hare=F(w), pw=1, lam=1, steps=1;
        while(tort!=hare){ if(pw==lam){ tort=hare; pw<<=1; lam=0; } hare=F(hare); lam++; steps++; }
        if(steps>maxsteps) maxsteps=steps;
        uint64_t y=hare, b=least_rot(hare); do{ uint64_t c=least_rot(y); if(c<b) b=c; y=F(y); }while(y!=hare);
        int f=-1; for(int c=0;c<ncl;c++) if(rep[c]==b){ f=c; break; }
        if(f<0){ miss++; if(miss<=5) printf("a cycle that is in no class of the list: least rotation %llx\n",(unsigned long long)b); } else hits[f]++;
    }
    int nh=0; for(int c=0;c<ncl;c++) if(hits[c]) nh++;
    printf("n=%d classes_in_the_list=%d samples=%ld samples_whose_cycle_is_not_in_the_list=%ld classes_met=%d samples_ending_in_zero=%ld longest_run_steps=%llu\n",
        n,ncl,S,miss,nh,hits[0],(unsigned long long)maxsteps);
    return 0;
}
