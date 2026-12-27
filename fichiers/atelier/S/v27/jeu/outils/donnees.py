"""python3 donnees.py : data/ of the match for MONTAMBRE 2, from what the map team has laid in v27/carte/pret (m2_jeu.json, m2_carte.json, m2_sol.bin.gz) and from the plan. To run again whenever they change.
data/m2_placements.json : what the game calls PL (placements.json), with the zone, the lines, the net of the bots, the posts ; data/m2_hauteur.bin : the heights, u16, 1537 a side, -16..150 (trial: the page of the map team may give its own)."""
import json,gzip,os,re
import numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';J=S+'v27/jeu/';P=S+'v27/carte/pret/'
g=json.load(open(P+'m2_jeu.json'));C=json.load(open(P+'m2_carte.json'));plan=json.load(open(S+'v27/plan/plan27.json'))
N=C['N'];D=np.frombuffer(gzip.open(P+'m2_sol.bin.gz').read()[:2*N*N],'u1').astype('u4');d=(D[:N*N]|D[N*N:]<<8).reshape(N,N);h=(np.cumsum(d,axis=1)&65535).astype('<u2');h.tofile(J+'data/m2_hauteur.bin')
# doors and chests measured for the models that have no table of their own (outils/mesure)
m=json.load(open(J+'data/m2_lieux.json')) if os.path.exists(J+'data/m2_lieux.json') else {'portes':{},'coffres':{}}
Q=plan['quartiers']
PL=dict(ile=2,nom='MONTAMBRE 2',m2=1,bas=C['bas'],haut=C['haut'],demi=g['demi'],bord=768,rail=dict(g['rail'],passages=[[c['x'],c['y']] for c in plan['rail']['croisements'] if c['genre'].startswith('passage')]),
 helis=g['helis'],shops=g['shops'],duel=g.get('duel') or [g['shops'][3][0]+14,g['shops'][3][1]+10,g['shops'][3][2],0],inst=C['inst'],vehicules=g['vehicules'],quads=[v[1:] for v in g['vehicules'] if v[0]=='quad'],cibles=[],fils=[],routes=g['routes'],ponts=g['ponts'],grues=[],dalles=[],
 noms=g['noms'],mouettes=[[330,-290],[-560,-40],[0,470],[640,-320]],balancoires=[],fins=[],
 zone=dict(bord=g['zone']['bord'],etapes=plan['zone']['etapes']),tyroliennes=g['tyroliennes'],bots=g['bots'],snipers=g['snipers'],quartiers=[dict(nom=q['nom'],centre=q['centre'],contour=q['contour'],butin=q['butin']) for q in Q],or27=[[q['nom'],q['centre'][0],q['centre'][1]] for q in Q],portes_m=m['portes'],coffres_m=m['coffres'])
json.dump(PL,open(J+'data/m2_placements.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print({k:len(v) for k,v in PL.items() if hasattr(v,'__len__')},os.path.getsize(J+'data/m2_placements.json')//1024,'Ko')
