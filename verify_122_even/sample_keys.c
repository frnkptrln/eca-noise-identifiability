/* sample_keys.c -- verifying session.  The sample of the author's sample122.c at n = 62 (2000 states, seed 1) once
 * more, with the same pseudo-random numbers, to count the rotation classes of cycles in two ways:
 *   as sample122.c does: by the least rotation over the first 4096 states of the cycle after the state at which
 *     Brent's search stopped;
 *   exactly: by the least rotation over all states of the cycle.
 * If a cycle has more than 4096 states, the first key depends on the start, and one class can be counted twice.
 * For every class (exact name) the search of sample122.c for a single flip of a state of the cycle whose orbit meets
 * the all-ones state is repeated as well (first 4096 states of the cycle, 64 n steps).
 * Usage: sample_keys N SAMPLES SEED
 */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef uint64_t u64;
static int n; static u64 MASK;
static inline u64 rotl1(u64 x){ return ((x<<1)|(x>>(n-1))) & MASK; }
static inline u64 rotr1(u64 x){ return ((x>>1)|(x<<(n-1))) & MASK; }
static inline u64 step(u64 x){ u64 l = rotl1(x), r = rotr1(x); return ((~x&(l|r))|(x&(l^r))) & MASK; }
static u64 slow(u64 x){ u64 y=0; for(int i=0;i<n;i++){ int a=(x>>((i+n-1)%n))&1,b=(x>>i)&1,c=(x>>((i+1)%n))&1; if((122>>(4*a+2*b+c))&1) y|=1ull<<i; } return y; }
static u64 rs;
static inline u64 rnd(void){ rs ^= rs >> 12; rs ^= rs << 25; rs ^= rs >> 27; return rs * 2685821657736338717ULL; }   /* as in sample122.c */
static inline u64 canon(u64 x){ u64 c = x, y = x; for (int a = 1; a < n; a++){ y = rotl1(y); if (y < c) c = y; } return c; }
static int cmp(const void*a,const void*b){ u64 x=*(const u64*)a,y=*(const u64*)b; return x<y?-1:x>y; }
int main(int argc,char**argv){
  n=atoi(argv[1]); long samples=atol(argv[2]); rs=strtoull(argv[3],NULL,10)*0x9E3779B97F4A7C15ULL+1; MASK=(1ull<<n)-1;
  for(u64 k=1;k<2000;k++){ u64 x=(k*0x9E3779B97F4A7C15ULL)&MASK; if(step(x)!=slow(x)){ printf("rule formula wrong\n"); return 1; } }
  u64 *k1=malloc(samples*8), *k2=malloc(samples*8); long nk=0, zero=0, longc=0, withedge=0, noedge=0; u64 maxper=0;
  for(long s=0;s<samples;s++){ u64 x=rnd()&MASK, power=1, lam=1, tort=x, hare=step(x);
    while(tort!=hare){ if(power==lam){ tort=hare; power<<=1; lam=0; } hare=step(hare); lam++; }
    u64 z=hare; if(z==0){ zero++; continue; }
    u64 key=canon(z), full=key, y=step(z), per=1;
    while(y!=z){ u64 c=canon(y); if(per<4096 && c<key) key=c; if(c<full) full=c; y=step(y); per++; }
    if(per>maxper) maxper=per; if(per>4096) longc++;
    /* for the first start of every class (exact name): a state y among the first 4096 of the cycle and a cell j such that
       the orbit of y + e_j meets the all-ones state within 64 n steps (then it ends on 0) */
    int seen=0; for(long q=0;q<nk;q++) if(k2[q]==full){ seen=1; break; }
    if(!seen){ int found=0; u64 cnt=0; y=z;
      do{ for(int j=0;j<n&&!found;j++){ u64 w=y^(1ull<<j); for(int t=0;t<64*n;t++){ if(w==MASK){ found=1; break; } if(w==0) break; w=step(w); } }
          y=step(y); cnt++; }while(!found && y!=z && cnt<4096);
      if(found) withedge++; else noedge++; }
    k1[nk]=key; k2[nk]=full; nk++; }
  qsort(k1,nk,8,cmp); qsort(k2,nk,8,cmp); long d1=0,d2=0; for(long i=0;i<nk;i++){ if(i==0||k1[i]!=k1[i-1]) d1++; if(i==0||k2[i]!=k2[i-1]) d2++; }
  printf("n=%d\nsamples=%ld\nstarts_ending_on_zero=%ld\nstarts_ending_on_other_cycles=%ld\nof_these_on_cycles_with_more_than_4096_states=%ld\nlargest_period_met=%llu\n"
         "classes_counted_as_in_sample122=%ld\nclasses_counted_exactly=%ld\nclasses_with_a_single_flip_that_leads_to_the_all_ones_state=%ld\nclasses_without_one_found=%ld\n",
         n,samples,zero,nk,longc,(unsigned long long)maxper,d1,d2,withedge,noedge);
  return 0; }
