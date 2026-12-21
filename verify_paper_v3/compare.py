"""Compares my values (out_scan_*.jsonl, out_defs_*.txt) with each other, with proofs_open_c/out/g1, verify_open_c/out/g1,
with Table 1 and with the macros of numbers.tex.  Run after all own computations.  usage: python3 compare.py"""
import glob,json,os,re
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(H)
s={}
for f in glob.glob(H+'/out_scan_*.jsonl'):
    for l in open(f): j=json.loads(l); s[j['rule'],j['n']]=j
mask=lambda t: sum(1<<i for i,c in enumerate(t) if c=='1')
n=0; bad=[]
for f in glob.glob(H+'/out_defs_*.txt'):
    for l in open(f):
        m=re.match(r'rule\s+(\d+) n\s+(\d+) m\s+(\d+) gmin\s+(\d+) .*selected\s+(\d+) zero_selected (\d).*k_v\[000..111\] (\d+) kstar (\d)',l)
        if not m or (int(m[1]),int(m[2])) not in s: continue
        j=s[int(m[1]),int(m[2])]; n+=1
        if j['closed_classes']==1:
            if [a if b=='>' else b for a,b in zip(m[7],j['k_v'])]!=list(m[7]) or any(b=='>' and a<'2' for a,b in zip(m[7],j['k_v'])) or j['classes'][0]['cycles']!=int(m[5]) or int(m[4])!=j['m']-1: bad.append((m[1],m[2]))
        elif not (m[1]=='94' and int(m[2])%3==0 and m[5]=='3' and m[7]=='11101001'): bad.append((m[1],m[2]))
print('definitions against closed classes:',n,'cases, different:',bad)
A=V=0; bad=[]
for (r,k),j in sorted(s.items()):
    mine=sorted((c['cycles'],mask(c['codes000_111'])) for c in j['classes'])
    p=f'{R}/proofs_open_c/out/g1/g1_{r}_{k}.txt'
    if os.path.exists(p):
        t=open(p).read(); d=dict(re.findall(r'^(\w+)=(\S+)$',t,flags=re.M)); A+=1
        cl=sorted((int(a),sum(1<<int(c) for c in b)) for a,b in re.findall(r'closed_class_\d+: scc=\d+ size=(\d+) codes=(\d*)',t))
        if (int(d['cycles']),int(d['periodic_states']),int(d['closed_classes']),cl)!=(j['m'],j['periodic_states'],j['closed_classes'],mine): bad.append(('proofs_open_c',r,k))
    p=f'{R}/verify_open_c/out/g1/g1v_{r}_{k}.txt'
    if os.path.exists(p):
        ls=[l.split() for l in open(p)]; h={l[0]:l[1] for l in ls if len(l)==2}; V+=1
        cl=sorted((q['size'],q['codes']) for q in (dict(zip(l[2::2],map(int,l[3::2]))) for l in ls if l[0]=='closedclass'))
        if (int(h['cycles']),int(h['closed']),cl)!=(j['m'],j['closed_classes'],mine): bad.append(('verify_open_c',r,k))
print('files of proofs_open_c:',A,'files of verify_open_c:',V,'different:',bad)
kz=lambda r,k: s[r,k]['closed_classes']==1 and s[r,k]['kstar']=='0'
val=lambda r,k: {'0':'0','1':'1','>=2':'2'}[s[r,k]['kstar']] if s[r,k]['closed_classes']==1 else '1'
rows=[l for l in open(R+'/paper/table_kstar.tex') if '&' in l]; c=0; bad=[]
for r in (154,43,142,94,26):
    cells=[x.strip(' \\\n').replace('$^\\dagger$','') for x in [l for l in rows if l.startswith(f'{r} & computed')][0].split('&')[2:]]
    for k,x in zip(range(4,23),cells): c+=1; bad+=[] if val(r,k)==x else [(r,k,x)]
print('Table 1, computed cells:',c,'different:',bad)
m=dict(re.findall(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}\s*$",open(R+'/paper/numbers.tex').read(),flags=re.M))
J=lambda x: ', '.join(map(str,x)); pw=lambda k: k&(k-1)==0
mine={'KposTwentyTwo':J(k for k in range(3,31) if not kz(22,k)),'KzeroThirtySeven':J(k for k in range(8,31) if kz(37,k)),
 'KposFortyFive':J(k for k in range(8,31) if k!=29 and not kz(45,k)),'KposSeventyThree':J(k for k in range(8,31) if not kz(73,k)),
 'KzeroOneTwentyTwo':J(k for k in range(4,31,2) if kz(122,k)),'KoneOneTwentyTwo':J(k for k in range(4,31,2) if s[122,k]['kstar']=='1'),
 'CheckerboardNotSelected':J(k for k in range(4,31,2) if not s[122,k]['classes'][0]['CB']),
 'ZeroOnlyOneTwentyTwo':J(k for k in range(5,31,2) if s[122,k]['classes'][0]['cycles']==1 and s[122,k]['classes'][0]['zero']),
 'TwentySixEvenZero':J(k for k in range(6,31,2) if not pw(k) and kz(26,k)),'TwentySixEvenPos':J(k for k in range(6,31,2) if not pw(k) and not kz(26,k)),
 'KposThirtyFive':J(k for k in range(8,23) if not kz(35,k)),'KposSixty':J(k for k in range(8,23) if not kz(60,k)),'KposNinety':J(k for k in range(8,23) if not kz(90,k)),
 'TwentySixTwentyTwoChi':' and '.join(map(str,s[26,22]['chi_values_111'])),'TwentySixSixteenWith':str(s[26,16]['with_111']),
 'TwentySixSixteenReach':str(s[26,16]['with111_gamma_eq_m']),'TwentySixSixteenCarrier':str(s[26,16]['with_111_through_carrier_word']),
 'NinetyFourDoubledInK':'%d of %d at $n=10$, %d of %d at $n=14$, %d of %d at $n=20$ and %d of %d at $n=22$'%sum(((s[94,k]['nonzero_in_K'],s[94,k]['nonzero_without_101']) for k in (10,14,20,22)),())}
print('macros compared:',len(mine),'different:',[(k,m[k],v) for k,v in mine.items() if m[k]!=v])
print('rule 94, cycles without 101 in K, n = 8..29, 3 not dividing n:',[(k,s[94,k]['in_K']) for k in range(8,30) if k%3])
print('   as Theorem 6.6(d) says:',all(s[94,k]['in_K']==(0 if k%6!=2 else 1 if pw(k) else k//2) for k in range(8,30) if k%3),'; the set is that of the rotations of C_Z:',all(s[94,k]['set_equal'] for k in (8,14,20,26)))
print('rule 122, n = 3..30: k_v <= 1 for every v:',all(s[122,k]['kstar'] in '01' for k in range(3,31)),'; k_010 = 1 and k* = 1 at odd n:',all(s[122,k]['k_v'][2]=='1' for k in range(3,31,2)),'; periodic states with 010 are checkerboards:',all(s[122,k]['periodic_with_010_not_CB']==0 for k in range(3,31)),'; exceptions of the first fact are the named cycles:',all(s[122,k]['these_are_as_stated'] for k in range(3,31)))
print('rule 22, n = 3..30: one closed class and it contains {0} (that is R(n)):',all(s[22,k]['closed_classes']==1 and s[22,k]['classes'][0]['zero'] for k in range(3,31)),'; {0} alone iff k* >= 1:',all((s[22,k]['classes'][0]['cycles']==1)==(not kz(22,k)) for k in range(3,31)))
print('rule 26, even n not a power of two with k* >= 1: value of k*:',{k:s[26,k]['kstar'] for k in range(6,31,2) if not pw(k) and not kz(26,k)})
