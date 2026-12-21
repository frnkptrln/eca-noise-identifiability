/* dump26.c -- prints x, F(x), U(x), chi, p for every state of the ring of n cells (compared with xcheck26.py) */
#include "rule26.h"
int main(int argc,char**argv){ (void)argc; ring(atoi(argv[1]));
    for(u64 x=0;x<=MASK;x++){ int c,p; chip(x,&c,&p); printf("%llu %llu %llu %d %d %d\n",(unsigned long long)x,(unsigned long long)F(x),(unsigned long long)U(x),c,p,has111(x)); }
    return 0; }
