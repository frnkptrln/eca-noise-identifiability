"""n = 6: periodic states with exactly one 101, and all pairs (y, j), y periodic, whose flip never shows a 101."""
n=6;N=64
f={0:0,1:1,2:1,3:1,4:1,5:0,6:1,7:0}
g=lambda x,i:(x>>(i%n))&1
F=[sum(f[4*g(x,i-1)+2*g(x,i)+g(x,i+1)]<<i for i in range(n)) for x in range(N)]
occ=[[i for i in range(n) if (g(x,i-1),g(x,i),g(x,i+1))==(1,0,1)] for x in range(N)]
def lim(x):
    for _ in range(200): x=F[x]
    return x
per={lim(x) for x in range(N)}; per|={F[x] for x in per}
while True:
    q=per|{F[x] for x in per}
    if q==per: break
    per=q
print("periodic with one 101:",[x for x in per if len(occ[x])==1])
print("pairs whose flip never shows 101:",[(y,j) for y in per for j in range(n) if not occ[lim(y^(1<<j))]])
