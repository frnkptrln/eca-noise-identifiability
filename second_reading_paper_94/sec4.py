# Section 4, sentence on "the set of cycles with that value": for 3 | n the cycles whose unfrozen set is empty (all block words) are left by single flips
from extra_f import *
for n in (6,9,12):
    bw=[S(w) for w in blocks(n)]; bw={tuple(w[(i-r)%n] for i in range(n)) for w in bw for r in range(n)}
    leave=0
    for x in bw:
        for j in range(n):
            y=flip(x,j)
            for _ in range(200):y=F(y)
            if y not in bw: leave+=1;ex=(x,j,y)
    print(n,'block words',len(bw),'flips that end outside the block words',leave, ex if leave else '')
