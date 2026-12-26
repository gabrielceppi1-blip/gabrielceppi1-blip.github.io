"""Writes neuf/caisses_dehors.js from tmp/dehors2.json."""
import json
S='/tmp/claude-0/s/676820219990/scratchpad/v26/caisses/';R=json.load(open(S+'tmp/dehors2.json'));n=0;O=[]
for i in sorted(R):
    O.append("'"+i+"':{"+','.join("'"+k+"':"+('0' if v==0 else '['+','.join('%g'%w for w in v)+']') for k,v in sorted(R[i].items()))+'}');n+=len(R[i])
open(S+'neuf/caisses_dehors.js','w',encoding='utf8').write('''// The low crates that lie outside on the small maps, LIGNE 13 and Valbrune: straight, against a wall, a shed or a container, no longer askew in the middle of the way (v26/caisses/outils/dehors2.py). The shelters put down on purpose stay where they are.
// map:{'thing|x|y': [x, y, z, degrees] or 0: taken away}
const C={'''+',\n'.join(O)+'''};
export function rangees(m){const T=C[m?.id];if(T)for(const k in m.inst){if(!/^(caisse|carton|vie_caisse|vie_bac|casiers|munitions)/.test(k))continue;m.inst[k]=m.inst[k].map(q=>{const t=T[k+'|'+q[0].toFixed(1)+'|'+q[1].toFixed(1)];return t===undefined?q:t?[...t,...q.slice(4)]:null}).filter(Boolean);if(!m.inst[k].length)delete m.inst[k]}if(T&&m.shops?.length&&m.shops.length===m.inst.caisse_armee?.length)m.shops=m.inst.caisse_armee.map(q=>[q[0],q[1]]);return m}
''');print(n,'caisses,',len(R),'cartes')
