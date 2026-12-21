import subprocess,re
R='/home/claude/pruef_copy/repo/paper/'
num=open(R+'numbers.tex').read(); tab=open(R+'table_kstar.tex').read()
def run():
    p=subprocess.run(['python3','-m','pytest','-q','paper/test_paper.py','-p','no:cacheprovider']+sum([['--deselect','paper/test_paper.py::'+t] for t in('test_pdf_builds','test_figures_are_reproduced','test_generated_files_are_fresh')],[]),cwd='/home/claude/pruef_copy/repo',capture_output=True,text=True)
    return re.findall(r'FAILED \S+::(\S+)',p.stdout)
macros=dict(re.findall(r"\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}\s*$",num,flags=re.M))
try:
    miss=[]
    for k,v in macros.items():
        # change the last digit of the value
        i=max(j for j,ch in enumerate(v) if ch.isdigit()); w=v[:i]+str((int(v[i])+1)%10)+v[i+1:]
        open(R+'numbers.tex','w').write(num.replace(r'\newcommand{\%s}{%s}'%(k,v),r'\newcommand{\%s}{%s}'%(k,w)))
        f=run(); 
        if not f: miss.append(k)
    print(len(macros),'macros, last digit changed, freshness test switched off; not noticed:',miss)
    open(R+'numbers.tex','w').write(num)
    open(R+'table_kstar.tex','w').write(tab.replace(r'94 & computed & 1',r'94 & computed & 0')); print('table cell',run())
finally:
    open(R+'numbers.tex','w').write(num); open(R+'table_kstar.tex','w').write(tab)
print('restored',run())
