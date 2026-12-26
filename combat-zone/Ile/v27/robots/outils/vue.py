import json,collections,sys
O=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/v27/robots/data/etat_%s.json'%(sys.argv[1] if len(sys.argv)>1 else 'b')))
D=O['D'];P=[d for d in D if d['s']=="porte ne s ouvre pas"]
if P: print(collections.Counter(str(d.get('offre')) for d in P).most_common(6),collections.Counter(d['ouverte'] for d in P),P[5])
for s in ["coffre qui ne s ouvre pas","coffre hors d atteinte","rejeté par la limite du jeu"]:
    for d in [d for d in D if d['s']==s][:12]: print(s,json.dumps({k:v for k,v in d.items() if k not in('s','qui','i')},ensure_ascii=False)[:200])
c=collections.Counter((d.get('n') or d.get('dans'),str(d.get('vu'))) for d in D if d['s'] in("chemin refusé","sortie refusée"));print(c.most_common(30))
V=O['visites'];print(len(V),collections.Counter(v.get('rien') for v in V))
print([(v['n'],v['niveaux'],v['h'],v['pas']) for v in V if v.get('niveaux')][:12])
print('sans dedans',sorted({v['n'] for v in V if v.get('rien')}))
c=collections.Counter((d['t'],d['non'],d.get('dans')) for d in D if d['s']=="objet au sol hors d atteinte");print(c.most_common(25))
print({k:(v if isinstance(v,int) else v['s']) for k,v in O['fait'].items() if k.startswith(('marche','atter'))})
