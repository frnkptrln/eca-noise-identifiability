src=open('check.py').read();exec(src[:src.index("bad=[]")])
for n in range(3,16):
    N=1<<n;f=[step(35,n,x) for x in range(N)];c=[-1]*N;C=[]
    for s in range(N):
        p=[];x=s
        while c[x]==-1:c[x]=-2;p.append(x);x=f[x]
        if c[x]==-2:
            k=len(C);o=[x];y=f[x]
            while y!=x:o.append(y);y=f[y]
            C.append(o)
        else:k=c[x]
        for y in p:c[y]=k
    G=[{c[x^(1<<j)] for x in o for j in range(n)}-{i} for i,o in enumerate(C)]
    K=[len(runs(n,o[0]))//2 for o in C]
    def reach(i):
        S={i};q=[i]
        while q:
            for d in G[q.pop()]:
                if d not in S:S.add(d);q.append(d)
        return S
    R=[reach(i) for i in range(len(C))]
    same=all(j in R[i] for i in range(len(C)) for j in range(len(C)) if K[i]==K[j])
    up=all(any(K[d]==K[i]+1 for d in G[i]) for i in range(len(C)) if 3*K[i]<n)
    noup=all(K[d]<=K[i] for i in range(len(C)) if 3*K[i]>=n for d in G[i])
    down=all(any(K[d]==K[i]-1 for d in R[i]) for i in range(len(C)) if K[i]>=1)
    print(n,'cycles',len(C),'same kappa joined both ways',same,'| 3k<n edge up',up,'| 3k>=n no edge up',noup,'| path down',down)
