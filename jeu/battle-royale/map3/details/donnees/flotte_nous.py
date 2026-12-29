"""flotte_nous.py : dans les sorties de flotte.py, les lignes de NOS objets seulement ; a part, ce qui est accroche a un mur (normal) et ce qui flottait deja avant nous"""
import json,glob,collections
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/details/';N={(n,*[round(v,2) for v in q[:2]]) for n,o in json.load(open(D+'essai/pret/m2_carte.json'))['details31'].items() for q in o};M=collections.Counter();O=[];vu=set();import math,sys;G=[q for q in json.load(open(D+'essai/pret/m2_jeu.json'))['noms']];B=json.load(open(D+'essai/pret/m2_carte.json'))['bat'];pres=lambda q:min((math.hypot(b['x']-q[0],b['y']-q[1]),b.get('lieu') or '') for b in B)[1]
for f in glob.glob(D+'essai/flotte_*.json'):
    for g,n,q,mi,p,*_ in json.load(open(f)):
        if not (n.startswith('dt_') or (n,round(q[0],2),round(q[1],2)) in N) or (n,*q[:3]) in vu or pres(q)!=f.split('flotte_')[1][:-5]: continue      # only the file of its own place: the others do not know its ground
        vu.add((n,*q[:3]))
        if n in('dt_bac','dt_boitier','dt_clim','dt_descente','dt_cadre','dt_lierre'): M[n]+=1
        else: O.append((g,n,f.split('flotte_')[1][:-5],[round(v,1) for v in q[:3]],round(mi,2),round(p,2)))
print('accroches au mur (normal)',dict(M));print('A NOUS :',len(O),dict(collections.Counter((o[0],o[1]) for o in O)));[print('  ',o) for o in sorted(O,key=lambda o:-o[4])[:28]]

if 'refus' in sys.argv: json.dump([[o[1],*P] for o in O if o[0]=='FLOTTE' for P in [next(q[:2] for g,n,q,*_ in json.load(open(D+'essai/flotte_%s.json'%o[2])) if n==o[1] and [round(v,1) for v in q[:3]]==o[3])]],open(D+'donnees/refus.json','w'))
