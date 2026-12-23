"""Random sample (fixed seed) of 240 of the 2621 stretches of chain 1, sorted by length."""
import random
P=[(0,2**64-2)]
for l in open('/home/claude/eca-noise-identifiability/proofs_45/out/n64/log.txt'):
    p=l.split()
    if p[1]=='1' and p[0] in 'ml': P.append((int(p[2]),int(p[3],16)))
S=[(b[0]-a[0],a[1],b[1]) for a,b in zip(P,P[1:])]; assert len(S)==2621
random.seed(20261223); T=sorted(random.sample(S,240))
import sys; print('sampled',len(T),'stretches',sum(t[0] for t in T),'of',P[-1][0],'steps',file=sys.stderr)
for t in T: print('%d %x %x'%t)
