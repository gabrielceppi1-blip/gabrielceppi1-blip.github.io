#!/bin/bash
cd $(dirname $0);bash fait.sh 2>&1 | grep -v "^FAIT" | cut -c1-420;python3 trouve_pt.py;python3 planche_pt.py v2;bash tout_pt.sh 2>&1 | cut -c1-420
python3 - <<'P'
import json,os
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
for q in('moulin','bergerie','kiosque'):
    t={'near':0,'moyen':0,'far':0}
    import subprocess,sys
    o=json.loads(subprocess.run([sys.executable,'-c',"import sys,json;sys.path.insert(0,'.');import plan_pt29 as P;print(json.dumps([[k[0],P.BOX[k[0]][2]] for k in P.OBJ]+[['entrepot_pt_'+n,'entrepot_pt_'+n] for n in[*P.BAT,'sol_'+P.QUI]]))"],env=dict(os.environ,PT=q),capture_output=True,text=True).stdout)
    for n,k in o:
        f=next(E+d+'/pret/'+k+'.json' for d in('petits1','manoir','place_cm','ferme') if os.path.exists(E+d+'/pret/'+k+'.json'));a=json.load(open(f))['assets'][n]
        for c in t: t[c]+=sum(p['i'] for p in a['parts'].get(c,[]))//3
    print('triangles',q,t)
P
echo TOUT FINI
