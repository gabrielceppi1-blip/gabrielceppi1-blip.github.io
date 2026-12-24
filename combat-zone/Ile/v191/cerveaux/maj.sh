cd /tmp/claude-0/s/676820219990/scratchpad/v191/cerveaux; python3 - <<'P'
import json
t=open('../Base/ia.js',encoding='utf8').read()
for f,o,n in json.load(open('corr.json',encoding='utf8')):
    if f=='ia.js': assert t.count(o)==1,o; t=t.replace(o,n)
open('vrai/ia.js','w',encoding='utf8').write(t)
P
cp neuf/cerveaux.js vrai/
