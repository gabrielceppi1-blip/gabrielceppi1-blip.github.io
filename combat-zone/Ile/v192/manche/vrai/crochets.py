"""The corrections of the places (pose) then those of the rounds (manche) on the copy of the sources."""
import json, sys
V='/tmp/claude-0/s/676820219990/scratchpad/v192/'
for d in ('pose','manche'):
    for f, o, n in json.load(open(V+d+'/corr.json',encoding='utf8')):
        t=open(sys.argv[1]+f,encoding='utf8').read();k=t.count(o)
        if k!=1: print('CONFLIT',d,f,k,o[:100]); continue
        open(sys.argv[1]+f,'w',encoding='utf8').write(t.replace(o,n))
