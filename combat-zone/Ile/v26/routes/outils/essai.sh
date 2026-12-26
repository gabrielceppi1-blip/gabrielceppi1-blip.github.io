#!/bin/bash
# essai.sh : the game with our corrections, then the counts
S=/tmp/claude-0/s/676820219990/scratchpad; R=$S/v26/routes; cd $R; python3 corr.py || exit 1; rm -rf $R/essai; cp -r ${BASE:-$S/v25/Final25} $R/essai; cp neuf/*.js essai/; python3 - <<'P'
import json
R='/tmp/claude-0/s/676820219990/scratchpad/v26/routes/'
for f,a,b in json.load(open(R+'corr.json')):
    t=open(R+'essai/'+f,encoding='utf8').read();assert t.count(a)==1,(f,a[:60]);open(R+'essai/'+f,'w',encoding='utf8').write(t.replace(a,b))
P
nice node outils/audit.cjs $R/essai ${DATA:-$S/plus25} atelier/log/audit_apres.json 2>&1 | cut -c1-1000
