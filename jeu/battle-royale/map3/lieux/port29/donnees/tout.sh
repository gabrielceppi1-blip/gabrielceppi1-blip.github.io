cd /tmp/claude-0/s/676820219990/scratchpad/equipes/port29/donnees
bash base.sh; ../../../blender/env/bin/python sec.py 2>&1 | grep -a "RATE" | cut -c1-300; bash suite.sh v
echo DIFF; python3 - <<'P'
import re
L=lambda f:[re.sub(r'\s+',' ',l.split(' : ')[0]).strip() for l in open('../'+f,errors='replace') if ' tour ' in l]
a,b=L('flotte_base.log'),L('flotte.log');H=lambda f:[l[:330].strip() for l in open('../'+f,errors='replace') if re.match(r'(FLOTTE|VIDE|ENFONCE)',l)]
print('anciennes',len(a),'nouvelles',len(b),'en plus',[x for x in b if x not in a]);print('AVANT',*H('flotte_base.log'),sep='\n');print('APRES',*H('flotte.log'),sep='\n')
P
echo TOUTFIN
