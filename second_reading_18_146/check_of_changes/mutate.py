import os,subprocess,sys,time
D='/home/claude/nacht/check/new_18_146'; C=D+'/copy'; doc=C+'/proofs_18_146/PROOF_18_146.md'
orig=open('/home/claude/eca-noise-identifiability/proofs_18_146/PROOF_18_146.md',encoding='utf-8').read()
M=[ # five asked for
('at most 40 cycles are expanded','at most 50 cycles are expanded'),
('a single edge for 259 classes and two edges for 1 class','a single edge for 258 classes and two edges for 1 class'),
('on rings of up to 11 cells (test `test_claim_a`)','on rings of up to 12 cells (test `test_claim_a`)'),
('by `g1ring.c` for n = 4..29 (Section 8)','by `g1ring.c` for n = 4..30 (Section 8)'),
('for n = 21..32 from the computed G1','for n = 20..32 from the computed G1'),
# the rest of V7
('All 464 classes','All 463 classes'),('one class with 4 kinks has','one class with 10 kinks has'),
('of (1100)^4, with 8 kinks','of (1100)^4, with 6 kinks'),('within 20000 steps','within 30000 steps'),
('1/2, 1/4, 1/8, 3/4 in turn','1/2, 1/4, 1/8, 7/8 in turn'),('with 2000000 states each','with 3000000 states each'),
('n = 4..17 (`scripts/kinkpath.py`','n = 4..18 (`scripts/kinkpath.py`'),
('gamma_min + 1 there','gamma_min + 2 there'),
('182 and n = 3..11: `out','182 and n = 3..12: `out'),('with 4 <= n <= 20, by','with 4 <= n <= 21, by'),
('from 4 to 32, special or not','from 4 to 33, special or not'),('n = 3..64, and','n = 3..65, and'),
('146, n = 4..29: `out/g1ring/`','146, n = 4..30: `out/g1ring/`'),
('**COMPUTED** for n <= 17, **SAMPLED**','**COMPUTED** for n <= 18, **SAMPLED**'),
('for all cycles with n <= 17 and','for all cycles with n <= 19 and'),
('computed for n <= 32 only (all','computed for n <= 33 only (all'),
# numbers of the text that line 373 implies are read
('random states at n = 31, 32, 63, 64: `out/kinkpath_sample.txt`','random states at n = 31, 32, 63, 65: `out/kinkpath_sample.txt`'),
('The same was done at n = 31, 32, 63 and 64','The same was done at n = 30, 32, 63 and 64'),
('at each of n = 30, 31, 32, samples','at each of n = 29, 31, 32, samples'),
('(computed for n <= 32, in the sense','(computed for n <= 33, in the sense'),
('without 111, for every n from 4 to 32 (test','without 111, for every n from 4 to 33 (test'),
('from the definitions (n <= 20)','from the definitions (n <= 21)'),
('by `verify_18_146/necklace.c` for n = 4..32','by `verify_18_146/necklace.c` for n = 4..33'),
]
env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1',TMPDIR=D+'/tmp')
def run(x=True):
    t=time.time()
    r=subprocess.run(['nice','-n','15','bash','-c',"ulimit -v 2500000; timeout 120 python3 -m pytest -p no:cacheprovider -q "+('-x ' if x else '')+C+'/proofs_18_146/test_18_146.py'],capture_output=True,text=True,cwd=C,env=env)
    f=[l.split('::')[1].split(' ')[0] for l in r.stdout.split('\n') if l.startswith('FAILED')]
    return r.returncode,r.stdout.strip().split('\n')[-1],f
print('unchanged copy:',run(False),flush=True)
for i,(a,b) in enumerate(M):
    if orig.count(a)!=1: print('SKIP',orig.count(a),a,flush=True);continue
    open(doc,'w',encoding='utf-8').write(orig.replace(a,b))
    rc,l,f=run(i>=5)
    print(i+1,'noticed by '+', '.join(f) if rc else 'NOT NOTICED','|',a,'->',b,'|',l,flush=True)
open(doc,'w',encoding='utf-8').write(orig)
print('restored; end')
