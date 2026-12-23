# own search for Theorem 5: at each depth only extend words that survived in the strongly connected part,
# and require F(window) to be a surviving window of the previous depth. Edge = word of length m=2d+3.
import sys
def F(u):  return ''.join('1' if (u[i]+u[i+1]+u[i+2]).count('1')==1 else '0' for i in range(len(u)-2))
def scc_edges(E):
    suc={};pre={};N=set()
    for u in E:
        a,b=u[:-1],u[1:]; suc.setdefault(a,[]).append(b); pre.setdefault(b,[]).append(a); N|={a,b}
    order=[];seen=set()
    for r in N:
        if r in seen: continue
        st=[(r,0)];seen.add(r)
        while st:
            v,k=st.pop(); s=suc.get(v,[])
            if k<len(s):
                st.append((v,k+1))
                if s[k] not in seen: seen.add(s[k]); st.append((s[k],0))
            else: order.append(v)
    comp={}
    for r in reversed(order):
        if r in comp: continue
        comp[r]=r; st=[r]
        while st:
            v=st.pop()
            for w in pre.get(v,[]):
                if w not in comp: comp[w]=r; st.append(w)
    R=[u for u in E if comp[u[:-1]]==comp[u[1:]]]
    return R,comp
def orbit(p):
    n=len(p); 
    g=lambda x:F(x[-1]+x+x[0])
    x=p;seen=[]
    while x not in seen: seen.append(x); x=g(x)
    per=(x==p); return per,seen
for v in ['000','111','101']:
    E=[a for a in (format(i,'03b') for i in range(8)) if a!=v]
    E,_=scc_edges(E)
    for d in range(1,40):
        S=set(E); m=2*d+3
        # words of length m whose 3 windows of length m-2 survive and whose image survives
        new=[]
        for w in E:
            for a in '01':
                if (a+w)[:-1] not in S: continue
                for b in '01':
                    u=a+w+b
                    if u[2:] in S and F(u) in S: new.append(u)
        E,comp=scc_edges(new)
        nodes={u[:-1] for u in E}
        if len(E)==len(nodes): break
    words=set(); succ={u[:-1]:u[1:] for u in E}
    done=set()
    for s in succ:
        if s in done: continue
        w='';x=s
        while x not in done: done.add(x); w+=x[0]; x=succ[x]
        words.add(min(w[i:]+w[:i] for i in range(len(w))))
    good=[];bad=[]
    for w in sorted(words,key=lambda s:(len(s),s)):
        r=w*(1 if len(w)>2 else 3); per,cyc=orbit(r)
        lacks=all(v not in y+y[:2] for y in cyc)
        (good if per and lacks else bad).append(w)
    print(v,'depth',d,'edges',len(E),'circuits',len(words),'\n  cycles lacking v:',good,'\n  other:',bad,flush=True)
