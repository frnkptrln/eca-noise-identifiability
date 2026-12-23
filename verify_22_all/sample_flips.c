/* sample_flips.c -- verification session, own program (an independent sample for Section 9.4).
 * S pseudo-random states of the ring of N cells (N <= 63) are followed to their cycles.  For every class of cycles
 * met (classes up to rotation, named by the least rotation among the states of the cycle) other than {0}, the
 * program looks for a state s of the cycle and a cell j such that the orbit of s + e_j reaches the zero state
 * (at most MAXF flips per class are tried).
 * usage: sample_flips N S SEED MAXF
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
static uint64_t periodic_of(uint64_t w, uint64_t *steps){ uint64_t tort=w, hare=F(w), pw=1, lam=1, st=1; while(tort!=hare){ if(pw==lam){ tort=hare; pw<<=1; lam=0; } hare=F(hare); lam++; st++; } if(steps) *steps=st; return hare; }
int main(int argc,char**argv){
    n=atoi(argv[1]); M=(1ULL<<n)-1; long S=atol(argv[2]); s64=strtoull(argv[3],0,10)|1; long MAXF=atol(argv[4]);
    static uint64_t rep[200000]; static long cnt[200000]; static int hasflip[200000]; int ncl=0; long zero=0, flips=0; uint64_t maxsteps=0;
    for(long s=0;s<S;s++){
        uint64_t st; uint64_t y=periodic_of(rnd()&M,&st); if(st>maxsteps) maxsteps=st;
        if(y==0){ zero++; continue; }
        uint64_t z=y, b=least_rot(y); do{ uint64_t c=least_rot(z); if(c<b) b=c; z=F(z); }while(z!=y);
        int f=-1; for(int c=0;c<ncl;c++) if(rep[c]==b){ f=c; break; }
        if(f<0){
            if(ncl>=200000){ fprintf(stderr,"too many classes\n"); return 1; }
            f=ncl++; rep[f]=b; cnt[f]=0; hasflip[f]=0;
            long tried=0; z=y;
            do{ for(int j=0;j<n && !hasflip[f] && tried<MAXF;j++){ tried++; flips++; if(periodic_of(z^(1ULL<<j),0)==0) hasflip[f]=1; } z=F(z); }while(z!=y && !hasflip[f] && tried<MAXF);
        }
        cnt[f]++;
    }
    int without=0; for(int c=0;c<ncl;c++) if(!hasflip[c]) without++;
    printf("n=%d samples=%ld samples_ending_in_zero=%ld classes_met_other_than_zero=%d classes_with_a_flip_to_zero=%d classes_without_one_within_%ld_flips=%d flips_tried=%ld longest_run_steps=%llu\n",
        n,S,zero,ncl,ncl-without,MAXF,without,flips,(unsigned long long)maxsteps);
    for(int c=0;c<ncl;c++) if(!hasflip[c]) printf("  no flip to zero found: class %llx (met %ld times)\n",(unsigned long long)rep[c],cnt[c]);
    return 0;
}
