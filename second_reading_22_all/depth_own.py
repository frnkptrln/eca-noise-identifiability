# own check of Lemma II: configurations w with F^k(w)=t, built up one preimage at a time.
# E_k[i] = surviving windows of length 2k+1 centred at i (i mod p). u in E_k[i] needs F(u) in E_{k-1}[i]; then trim.
import sys
def F(u):  return ''.join('1' if (u[i]+u[i+1]+u[i+2]).count('1')==1 else '0' for i in range(len(u)-2))
PRE={}
def pre(w):  # all u with F(u)=w
    out=[]
    for a in ('00','01','10','11'):
        cur=[a]
        for c in w:
            cur=[u+b for u in cur for b in '01' if (((u[-2:]+b).count('1')==1)==(c=='1'))]
        out+=cur
    return out
def trim(E,p):
    E=[set(x) for x in E]
    while True:
        ch=False
        for i in range(p):
            st={u[:-1] for u in E[(i+1)%p]}; en={u[1:] for u in E[(i-1)%p]}
            k={u for u in E[i] if u[1:] in st and u[:-1] in en}
            if len(k)<len(E[i]): E[i]=k; ch=True
        if not ch: return E
def run(q,K):
    p=len(q); ring=lambda x:F(x[-1]+x+x[0])
    x=q
    while ring(x)!=q: x=ring(x)
    prev=x
    E=[{q[i]} for i in range(p)]
    for k in range(1,K+1):
        E=trim([{u for w in E[i] for u in pre(w)} for i in range(p)],p)
        # F^(k-1)(w) at i-1,i,i+1 against the predecessor on the cycle
        v=0
        for i in range(p):
            t3=prev[i-1]+prev[i]+prev[(i+1)%p]
            for u in E[i]:
                r=u
                for _ in range(k-1): r=F(r)
                v+=(r!=t3)
        print(q,'D=%d'%(k-1),'surviving edges',sum(map(len,E)),'violations',v,flush=True)
for a in sys.argv[2:]: run(a,int(sys.argv[1]))
