# python3 appliquer.py <folder of sources> corr.json … : each old text exactly once
import json,sys
R=sys.argv[1].rstrip('/')+'/'
for j in sys.argv[2:]:
    for f,o,n in json.load(open(j,encoding='utf8')):
        t=open(R+f,encoding='utf8').read();k=t.count(o)
        if k!=1: print('À REPRENDRE',j.split('/')[-1],f,k,'fois :',o[:120].replace('\n','⏎'));continue
        open(R+f,'w',encoding='utf8').write(t.replace(o,n))
