src=open('check.py').read();exec(src[:src.index("bad=[]")])
def cyc(R,n,x):
    o=[x];y=step(R,n,x)
    while y!=x:o.append(y);y=step(R,n,y)
    return o
for n in (11,12,17,18,24):
    N=1<<n
    q=lambda x:(not runs(n,x)) or all(l>=(2 if s else 4) for s,l in runs(n,x))
    # all quiet states with k runs, built from excesses would be faster; plain scan for n<=18, words for n=24
    def end(x):
        seen={}
        while x not in seen:seen[x]=1;x=step(37,n,x)
        return cyc(37,n,x)
    if n<=18:Q=[x for x in range(1,N-1) if q(x)]
    else:
        import itertools
        Q=set()
        for k in (3,4):
            for ex in itertools.product(range(7),repeat=2*k):
                if sum(ex)==n-6*k:
                    w=''.join('0'*(4+ex[2*i])+'1'*(2+ex[2*i+1]) for i in range(k));Q|={rot(n,word(w),i) for i in range(n)}
        Q=sorted(Q)
    m=n//6;res={}
    for x in Q:
        k=len(runs(n,x))//2
        if k<m-1:continue
        for j in range(n):
            o=end(x^(1<<j));z=min(o)
            t=('quiet',len(runs(n,z))//2) if q(z) else ('not quiet',)
            if min(cyc(37,n,x))!=z:res[k,t]=res.get((k,t),0)+1
    print('n',n,'m',m,'spare at k=m-1:',n-6*(m-1),'edges (k runs -> type of cycle): flips',dict(sorted(res.items(),key=str)))
