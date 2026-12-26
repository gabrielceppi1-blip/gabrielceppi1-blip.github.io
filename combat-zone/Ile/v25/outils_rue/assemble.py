"""python3 monts/assemble.py : Ile3/ = v21/Final + the hooks of R (corr.json) + those of T2 (corr_sols_monts.json) + pret/*.js. Says which hook does not find its place."""
import json,os,shutil,glob,subprocess
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'v22/rue/';O=D+'Ile3/'
shutil.rmtree(O,ignore_errors=True);os.makedirs(O)
for f in glob.glob(S+'v21/Final/*.js'):shutil.copy(f,O)
for d in('plus16','menus16'):
    if os.path.isdir(D+'Ile/'+d):shutil.copytree(D+'Ile/'+d,O+d)
bad=0;n=0
for nom,L in(('R',json.load(open(D+'corr.json',encoding='utf8'))),('T2',json.load(open(S+'v22/pret/corr_sols_monts.json',encoding='utf8')))):
    for f,a,b in L:
        t=open(O+f,encoding='utf8').read();k=t.count(a)
        if k!=1:print('À REPRENDRE',nom,f,k,'fois :',a[:110].replace('\n','⏎'));bad+=1;continue
        open(O+f,'w',encoding='utf8').write(t.replace(a,b));n+=1
for f in glob.glob(S+'v22/pret/*.js'):shutil.copy(f,O)
for f in('rue.js','vitres.js','sol_rue.js','nettete.js'):shutil.copy(D+'neuf/'+f,O)
for f in glob.glob(O+'*.js'):
    r=subprocess.run(['node','--input-type=module','--check'],stdin=open(f),capture_output=True,text=True)
    if r.returncode:print('SYNTAXE',os.path.basename(f),r.stderr[:200]);bad+=1
print(n,'crochets posés,',bad,'à reprendre')
