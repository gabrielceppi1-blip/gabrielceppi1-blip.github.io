"""rapport.py : marche_avant.json + marche_p1.json + dess/ -> RAPPORT.md, rapport.json"""
import json,math,collections as c
A,B=[json.load(open(f'marche_{n}.json')) for n in('avant','p1')];G=set(json.load(open('col/retailles.json')))|{'barriere_levante'};EC=json.load(open('ecarte.json'));PL=json.load(open('/tmp/claude-0/s/676820219990/scratchpad/equipes/final/etat/data/m2_placements.json'))['noms']
def nom(n):
    if isinstance(n,dict): return n.get('n') or n.get('nom') or n.get('t'),n['x'],n['y']
    return [v for v in n if isinstance(v,str)][0],*[v for v in n if not isinstance(v,str)][:2]
xy=[nom(n) for n in PL];lieu=lambda x,y:min(xy,key=lambda n:math.hypot(n[1]-x,n[2]-y))[0]
R={k:[r for r in A[k] if r[1]!='RESEAU' and r[1] not in G]+[r for r in B[k] if r[1] in G] for k in('invisibles','traverses')};av={k:[r for r in A[k] if r[1]!='RESEAU'] for k in R};s=lambda L:round(sum(r[0] for r in L))
clig,cach=json.load(open('dess/clig.json'));q=[json.load(open(f'dess/img_{i}.json')) for i in range(4)];im,ab=sorted(sum([a for a,_ in q],[]),reverse=True),sum([b for _,b in q],[]);cb=[l for l in B['liens_barres'] if l[0]!='RESEAU']
json.dump({'note':'reste = avant pour les modeles non repares, apres essai pour les repares ; parapets (m2_reseau) exclus, mal places dans ce calcul','avant':{k:[len(v),s(v)] for k,v in av.items()},'reste':R,'sans_sortie':B['sans_sortie'],'vide':B['vide'],'chemins_barres':cb,'modeles_ecartes':EC,'faces_superposees_non_triees':clig,'images_floues_ou_etirees':im,'images_absentes':ab},open('rapport.json','w'),ensure_ascii=False)
print({k:(len(av[k]),s(av[k]),'->',len(R[k]),s(R[k])) for k in R},'chemins',len(cb))
L=c.defaultdict(lambda:[0,0,[]])
for r in R['invisibles']: e=L[lieu(r[2],r[3])];e[0]+=r[0];e[2].append((r[0],f'{r[1]} ({r[2]:.0f},{r[3]:.0f},{r[4]:.0f}) mur invisible'))
for r in R['traverses']: e=L[lieu(r[3],r[4])];e[1]+=r[0];e[2].append((r[0]*2,f'{r[1]} ({r[3]:.0f},{r[4]:.0f},{r[5]:.0f}) se traverse'))
def lig(n,e):
    o=[]
    for _,t in sorted(e[2],reverse=True):
        if t.split()[0] not in [u.split()[0] for u in o]: o.append(t)
    return f"- **{n}** : {e[0]} contacts invisibles, {e[1]:.0f} m² traversés. "+' ; '.join(o[:3])
T=sorted(L.items(),key=lambda t:-t[1][0]-2*t[1][1]);k,v=R['invisibles'],R['traverses']
O=['# Marcheurs sur la V3.7 (30 déc., 9 h 50 à 10 h 30 UTC, hors jeu)',f"{A['marcheurs']} départs, {A['metres']//1000} km marchés, {A['contacts']} contacts. Parapets des routes NON jugés (placés en miroir par erreur ; corrigé dans marche.py, à relancer).",f"**Avant -> avec les réparations livrées** (addition modèle par modèle, l'ensemble exact n'a pas été remarché) : contacts invisibles {s(av['invisibles'])} -> {s(k)} ({len(av['invisibles'])} -> {len(k)} endroits) ; faces traversées {s(av['traverses'])} -> {s(v)} m².",f"Sans sortie : {len(B['sans_sortie'])} points, pas triés. Sous le vide : {len(B['vide'])}. Chemins de bots barrés hors parapets : {len(cb)} sur 61 033.",'','## Ce qui reste, par lieu, du plus gênant au moins gênant']+[lig(n,e) for n,e in T[:24]]+['','## Dessin (listes brutes dans rapport.json, RIEN de réparé)',f'- Images floues ou étirées : {len(im)} pièces ; pires : cargo du port (5 points/m), éolienne rp (17), péniche (31), camions br (39), cabanons ca (44).',f'- Faces à moins de 2 cm : {sum(x[0]>.5 for x in clig)} couples de plus de 0,5 m², non triés (chaque couple peut compter deux fois, marquages et affiches voulus compris).',f'- Images introuvables ou absentes : {len(ab)} matières, à vérifier dans le site.','- Objets qui flottent ou enfoncés : PAS mesuré (calcul planté).']
open('RAPPORT.md','w').write('\n'.join(O)+'\n');print(len(O),'lignes')
