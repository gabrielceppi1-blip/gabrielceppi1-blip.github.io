"""fab.py [corr.json…] : base + corrections + neuf/ → src/. Each old text must be there once. Without argument: corr.json. Then the readable program neuf.dev.js (or OUT)."""
import json,sys,os,shutil,glob,subprocess
BA=os.environ.get('BASE','base26');B='/tmp/claude-0/s/676820219990/scratchpad/v26/fluide/';L=sys.argv[1:] or ['corr.json'];S=os.environ.get('SRC','src');shutil.rmtree(B+S,ignore_errors=True);shutil.copytree(B+BA,B+S)
for f in glob.glob(B+'neuf/*.js'):shutil.copy(f,B+S)
n=0
for c in L:
    for f,a,b in json.load(open(B+c)):
        t=open(B+S+'/'+f,encoding='utf8').read();k=t.count(a);assert k==1,(c,f,k,a[:90]);open(B+S+'/'+f,'w',encoding='utf8').write(t.replace(a,b));n+=1
for f in glob.glob(B+S+'/*.js'):
    if open(f,encoding='utf8').read()!=(open(B+BA+'/'+os.path.basename(f),encoding='utf8').read() if os.path.exists(B+BA+'/'+os.path.basename(f)) else ''):
        r=subprocess.run(['node','--input-type=module','--check'],stdin=open(f),capture_output=True,text=True)
        if r.returncode:print(f,r.stderr[:400]);sys.exit(1)
r=subprocess.run(['bash',B+'outils/dev.sh',B+S,B+os.environ.get('OUT','neuf.dev.js')]);print(n,'corrections',r.returncode)
