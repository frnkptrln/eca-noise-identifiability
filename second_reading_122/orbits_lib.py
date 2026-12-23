# own code: rule 122 on ring states as Python ints (bit i = cell i)
import sys
def F(x,n):
    m=(1<<n)-1
    l=((x<<1)|(x>>(n-1)))&m   # x_(i-1)
    r=((x>>1)|((x&1)<<(n-1)))&m
    return (l|r)&~(l&x&r)&m
