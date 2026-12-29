import json,sys
src=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/final/vues31.py').read().split("ciel('geantes_ciel'")[0];exec(src)
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';PK=[q for q in json.load(open(S+'routes/places.json')) if q['lieu']=='VERTIGE']
R=collections=None
import collections
g=collections.defaultdict(list);[g[q['rangee']].append(q) for q in PK];r=max(g.values(),key=len);X=sum(q['x'] for q in r)/len(r);Y=sum(q['y'] for q in r)/len(r);print(len(r),X,Y,file=sys.stderr)
A=dict(v.split('|',1) for v in open(S+'final/jeu/sortie/v31b.txt').read().strip().split(';'))
ciel('parking_vt',X,Y,17,7,200,0);O.append('vertige_ciel|'+A['vertige_ciel']);O.append('vertige_1|'+A['vertige_1']);O.append('vertige_2|'+A['vertige_2']);vu('vertige_rue',118,-125,1.6,18,34);O.append('centmarch_1|'+A['centmarch_1'])
for k in('sangfroid_ciel','sangfroid_1','gareminui_1','btonfrais_ciel','btonfrais_1','portrouil_1','marebasse_1'): O.append(k+'|'+A[k])
libre('cave_salle',505.6,-732.4,24.9,509.6,-735.0,23.9);libre('tour_appart',386,-62,71.25,377,-54.5,70.3)
vu('ecole',112,-442,2,25,45);vu('carriere',-440,830,3,30,55);vu('fete',-226,-716,4,28,50)
print(';'.join(O))
