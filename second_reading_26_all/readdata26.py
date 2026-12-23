"""Paper, 'Computations': the stored one-flip graphs g1_26_n (n = 8..30) decide whether k* = 0; compare with W. Also fw_sweep k*."""
import csv,re
R='/home/claude/eca-noise-identifiability/'
W=lambda n:(n%3==2 and n>=5) or any((n%B==2 and n>2) or n%B==1+B//2 for b in range(2,14) for B in [2**b*(2**b+1)])
bad=0
for n in range(8,31):
    t=open(R+f'proofs_open_c/out/g1/g1_26_{n}.txt').read()
    cc=re.findall(r'closed_class_\d+:.*codes=(\d+)',t); zero=n&(n-1)==0
    ok=len(cc)==1 and ((cc[0]=='01234567')==(W(n) and not zero)); bad+=not ok
    print(n,cc,'W' if W(n) else '-',ok)
print('failures',bad)
rows=[r for r in csv.DictReader(open(R+'data/fw_sweep.csv')) if r.get('rule')=='26']
k=[(int(r['n']),r.get('kstar') or r.get('k_star')) for r in rows]
exp=lambda n:(2 if n.bit_length()%2 else 1) if n&(n-1)==0 else (0 if W(n) else 1)
print('fw_sweep',list(rows[0])[:12] if rows else None,k,all(int(v)==exp(n) for n,v in k if v))
