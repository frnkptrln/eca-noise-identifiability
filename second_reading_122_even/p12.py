def F(x,n):
    return [((122>>(4*x[i-1]+2*x[i]+x[(i+1)%n]))&1) for i in range(n)]
def runs(x):
    n=len(x);w=[i for i in range(n) if x[i-1]!=x[i]]
    return [((w[(k+1)%len(w)]-w[k]-1)%n+1,x[w[k]]) for k in range(len(w))]
def even(r): return [(a+a%2,v) for a,v in r]
def build(r): return [v for a,v in r for _ in range(a)]
def cyc(a,b): return len(a)==len(b) and any(a==b[i:]+b[:i] for i in range(max(1,len(b))))
c=0
for n in range(3,14):
    for s in range(1,2**n-1):
        x=[s>>i&1 for i in range(n)]; r=runs(x)
        if (1,1) in r: continue
        y=F(x,n)
        if len(set(y))==1: continue
        ry=runs(y); k=sum(a%2 for a,_ in r);ky=sum(a%2 for a,_ in ry); assert ky<=k
        if k==ky:
            h=build(even(r)); assert cyc(runs(F(h,len(h))),even(ry)),(n,s); c+=1
print("prop12 ok",c)
