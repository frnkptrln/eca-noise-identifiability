# rule 37: the case k = 0: 0 + e_0 ends on a quiet cycle with one run of ones; and the step k -> k+1 (T >= 7), every k, n = 11..40;
# and for n = 6m: from every quiet cycle with m-1 runs one can reach every quiet cycle with m runs through a rotation of C_w (n = 12, 18), by the graph on these cycles only
from chk_lib import *
bad=0
for n in range(11,41):
    c=cyc(1,n,37); bad+= not all(quiet(x,n) and nr(x,n)==1 for x in c)
    for k in range(1,n//6+1):
        T=n-6*k
        if T>=7:
            x=st('0'*(T+4)+'11'+'000011'*(k-1)); y=x^(1<<5); c=cyc(y,n,37)
            bad+= not (quiet(x,n) and nr(x,n)==k and all(quiet(z,n) and nr(z,n)==k+1 for z in c))
        if T>=1:
            # one spare cell once around: 2k flips, each state quiet with k runs, ends on the rotation by one cell
            x=st('0'*(T+4)+'11'+'000011'*(k-1)); z=x
            b=[i for i in range(n) if (x>>i&1)!=(x>>((i+1)%n)&1)]   # last cells of the runs, in order around the ring
            for i in b:
                z^=1<<i; bad+= not(quiet(z,n) and nr(z,n)==k)
            bad+= z!=rot(x,n,n-1)
print('k=0 step, k->k+1 step, round trip, n = 11..40: failures',bad)
for n in (12,18):
    m=n//6
    Q=quietstates(n,m-1); M=quietstates(n,m); w=st('0000'+'1'+'00000'+'11'+'000011'*(m-2))
    allowed={}
    W=set()
    for s in range(n):
        for x in cyc(rot(w,n,s),n,37): W.add(x)
    U=Q|M|W
    def nb(c):
        return {cyc(x^(1<<j),n,37) for x in c for j in range(n)}
    res=[]
    for start in (cyc(next(iter(sorted(Q))),n,37),):
        S={start};q=[start]
        while q:
            for d in nb(q.pop()):
                if d not in S and min(d) in U: S.add(d);q.append(d)
        st_=set().union(*S)
        res.append((Q<=st_,M<=st_,W<=st_))
    # each m-run cycle back to an (m-1)-run cycle in two edges
    back=all(any(min(d) in W and any(min(e) in Q for e in nb(d)) for d in nb(cyc(x,n,37))) for x in M)
    print(n,'from one (m-1)-cycle all (m-1)-cycles, all m-cycles, all C_w reached:',res,' every m-cycle -> C_w -> (m-1):',back)
