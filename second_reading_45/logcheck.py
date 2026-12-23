"""Reads proofs_45/out/n64/log.txt with own code: chain 1 start, monotone steps, every recorded state vanishes on a parity class, the link; and
whether any two recorded states anywhere have images that are rotations of each other (a missed link, also for e_0)."""
import collections
M=2**64-1; E=0x5555555555555555; O=M^E
bit=lambda x,i:x>>(i%64)&1
def G(x):                                             # cell by cell from the rule number
    return sum((45>>(4*bit(x,i-1)+2*bit(x,i)+bit(x,i+1))&1)<<i for i in range(64))
rot=lambda x,k:((x<<k)|(x>>(64-k)))&M if k else x
canon=lambda x:min(rot(x,k) for k in range(64))
start={};marks=collections.defaultdict(list);link={}
for l in open('/home/claude/eca-noise-identifiability/proofs_45/out/n64/log.txt'):
    p=l.split()
    if p[0]=='s': start[int(p[1])]=int(p[2],16)
    elif p[0]=='m': marks[int(p[1])].append((int(p[2]),int(p[3],16)))
    elif p[0]=='l': link[int(p[1])]=(int(p[2]),int(p[3],16),int(p[4]),int(p[5]))
assert start[0]==1 and start[1]==M^1
for k,m in marks.items():
    assert all(a[0]<b[0] for a,b in zip(m,m[1:])); assert all(x&E==0 or x&O==0 for _,x in m)
    print('chain',k,'marks',len(m),'last step',m[-1][0])
s,x,k2,i2=link[1]; z1,z2=G(x),G(marks[k2][i2][1])
print('link chain 1: step',s,'to chain',k2,'step',marks[k2][i2][0],'rotation',[j for j in range(64) if rot(z2,j)==z1],'constant',z2 in(0,M))
seen={};dup=0
for k,m in marks.items():
    for st,y in m:
        c=canon(G(y))
        if c in seen: dup+=1; print('coincidence',seen[c],(k,st))
        seen[c]=(k,st)
print('recorded states',sum(map(len,marks.values())),'coincidences of images up to rotation besides the links:',dup)
print('expected number of such states on 5.72e12 random states: %.0f'%(5720088039685*2/2**32))
