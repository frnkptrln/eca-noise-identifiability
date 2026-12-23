/* LD_PRELOAD: the 60 s wait of the main loop becomes 50 ms; the programs themselves stay unchanged */
#include <time.h>
#include <unistd.h>
int nanosleep(const struct timespec*a,struct timespec*b){ (void)a;(void)b; usleep(50000); return 0; }
