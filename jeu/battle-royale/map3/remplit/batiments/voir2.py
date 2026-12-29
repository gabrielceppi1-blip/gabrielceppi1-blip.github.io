import json,glob,os,math
from collections import Counter,defaultdict
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';P=S+'final/etat/pret/'
B=S+'remplit/batiments/essai/'
KIT={}
for f in sorted(glob.glob(S+'*/pret/*.json'))+sorted(glob.glob(P+'*.json')):
    try:j=json.load(open(f))
    except Exception: continue
    if isinstance(j,dict) and 'assets' in j and os.path.exists(f[:-5]+'.bin'):
        for n in j['assets']: KIT[n]=(f,j)
C=json.load(open(B+'pret/m2_carte.json'));D=json.load(open(B+'data/m2_placements.json'))
ks=Counter()
for n in C['inst']:
    if n.startswith('entrepot') and n in KIT: ks[tuple(KIT[n][1]['assets'][n].keys())]+=1
print(ks); a=KIT['entrepot_bf_mairie'];x=a[1]['assets']['entrepot_bf_mairie'];print(a[0],{k:(v if len(str(v))<200 else str(v)[:200]) for k,v in x.items()})
print('kit de',Counter(os.path.basename(KIT[n][0]) for n in C['inst'] if n.startswith('entrepot') and n in KIT).most_common(60)); print('sans kit',[n for n in C['inst'] if n.startswith('entrepot') and n not in KIT][:10])
L=defaultdict(list)
for q in C['bat']: L[q.get('lieu')].append(q['n'].replace('entrepot_',''))
for k,v in L.items(): print(k,len(v),' '.join(v)[:230])
bp=D['bots'];print({k:len(v) for k,v in bp.items()},bp['points'][:3],[ (k,bp[k][:3]) for k in bp if k!='points'])
