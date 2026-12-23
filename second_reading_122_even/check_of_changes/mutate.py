import subprocess,os,re
D='copy/proofs_122_even/PROOF_122_even.md'
orig=open(D,encoding='utf-8').read(); L=orig.split('\n')
M=[('read','sample classes, sentence',546,'(116, 218 and 7 classes)','(117, 218 and 7 classes)'),
('read','largest period, sentence',546,'13454','13455'),
('read','1623 in the sample paragraph',546,'1623','1632'),
('read','1623 in row (a) of Section 0',41,'1623','1632'),
('read','341 classes, both places of line 546',546,'341','342'),
('read','k*=1 list of row C1',35,'30, 34, 42, and','30, 34, 44, and'),
('read','Z(n) list of 7.3',429,'50, 66. With','50, 58. With'),
('read','ttest list',542,'116, 120)','116, 118)'),
('read','56 of 60',542,'(56 of','(57 of'),
('read','new row n=64 of 7.3',425,'| 64 | 0 | 2 | 2 |','| 64 | 0 | 3 | 2 |'),
('read','row n=38 of 7.2',362,'21997','21979'),
('read','states at n=42',377,'36694794','36694749'),
('read','flips at n=50',431,'5967962700','5967962007'),
('unread','fails at 26 and 58 (7.5)',459,'at n = 58; these','at n = 54; these'),
('unread','k* list of 7.6',476,'30, 34, 42 and k*','30, 34, 44 and k*'),
('unread','row C2 list of Section 0',36,'At n = 10, 18, 34, 42, 50, 66 no','At n = 10, 18, 34, 42, 50, 58 no'),
('unread','direct preimages (Section 9)',636,'10 and 36','10 and 38'),
('unread','run time',436,'seven minutes','nine minutes'),
('unread','list under the table of 7.2',367,'34, 42 (even','34, 44 (even')]
for kind,what,ln,a,b in M:
    l=L[ln-1]; assert a in l,(what,l[:80])
    N=L[:]; N[ln-1]=l.replace(a,b)
    open(D,'w',encoding='utf-8').write('\n'.join(N))
    r=subprocess.run("nice -n 15 bash -c 'ulimit -v 2500000; timeout 120 python3 -m pytest -p no:cacheprovider -q copy/proofs_122_even/test_122_even.py'",shell=True,capture_output=True,text=True,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
    f=re.findall(r'^FAILED \S+::(\w+)',r.stdout,re.M)
    print(kind,'|',ln,'|',what,'|',a,'->',b,'|',f or 'all pass',flush=True)
open(D,'w',encoding='utf-8').write(orig)
