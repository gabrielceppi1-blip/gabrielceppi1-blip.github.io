"""python3 monte.py: femme/IleC = Base + what corps hands in + what I hand in (corr.json of both, one after the other)."""
import json,os,shutil,sys
V='/tmp/claude-0/s/676820219990/scratchpad/v191/'; D=V+'femme/IleC'; shutil.rmtree(D,ignore_errors=True); shutil.copytree(V+'Base',D)
for p in sys.argv[1:] or ('corps','femme'):
    for f in os.listdir(V+p+'/neuf'):
        if os.path.isfile(V+p+'/neuf/'+f): shutil.copy(V+p+'/neuf/'+f,D+'/'+f)
    for f,a,b in json.load(open(V+p+'/corr.json')):
        t=open(D+'/'+f,encoding='utf8').read(); k=t.count(a)
        if k!=1: print('!!',p,f,k,a[:90]); continue
        open(D+'/'+f,'w',encoding='utf8').write(t.replace(a,b))
print('monte')
