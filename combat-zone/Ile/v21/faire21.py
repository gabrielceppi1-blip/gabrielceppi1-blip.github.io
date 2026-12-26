"""python3 faire21.py <out> part… : v2/Final + the parts of v21 (corr.json, neuf/); the code of materiel/pret goes in too."""
import json,os,shutil,subprocess,glob,sys
S='/tmp/claude-0/s/676820219990/scratchpad/';O=S+'v21/'+sys.argv[1];T=O+'.n/';mal=0
shutil.rmtree(T,ignore_errors=True);shutil.copytree(S+'v2/Final',T,ignore=shutil.ignore_patterns('__pycache__'))
for d in sys.argv[2:]:
    for f in sorted(glob.glob(S+'v21/'+d+'/neuf/*')):
        if os.path.isfile(f):shutil.copy(f,T)
    p=S+'v21/'+d+'/corr.json';L=json.load(open(p,encoding='utf8')) if os.path.exists(p) else [];n=0
    if d=='fin2':L=[c for c in L if c[0]!='regles.js']  # the choice is made by the part « choix »
    for f,a,b in L:
        t=open(T+f,encoding='utf8').read();k=t.count(a)
        if k!=1:print('À REPRENDRE',d,f,k,'fois :',a[:150].replace('\n','⏎'));mal+=1;continue
        open(T+f,'w',encoding='utf8').write(t.replace(a,b));n+=1
    print(d,n,'sur',len(L))
# after the parts: the workshop of the film keeps empty stand-ins of the crowd and of the vehicles
for f in glob.glob(S+'v21/materiel/pret/*.js'):shutil.copy(f,T)
bad=0
for f in glob.glob(T+'*.js'):
    r=subprocess.run(['node','--input-type=module','--check'],stdin=open(f),capture_output=True,text=True)
    if r.returncode:print('SYNTAXE',os.path.basename(f),r.stderr[:300]);bad+=1
shutil.rmtree(O,ignore_errors=True);os.rename(T[:-1],O);print('fini',bad,'faux,',mal,'à reprendre')
