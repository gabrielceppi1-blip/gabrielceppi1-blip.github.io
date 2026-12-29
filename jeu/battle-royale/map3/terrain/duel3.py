"""applique.py <dossier data> : pose le bateau du duel et les 9 shops sur les données du moment (m2_placements.json, m2_modeles.json, fichiers.json, p/m2p_duel.bin). Peut être relancé sans danger. Il faut le programme qui va avec (regles.js, ile_m2.js) et le nouveau fichier m2p_duel.bin en ligne."""
import json,sys,os,shutil
I='/tmp/claude-0/s/676820219990/scratchpad/equipes/duel/donnees/';T=os.path.abspath(sys.argv[1])+'/';J=json.load(open(I+'m2p_duel.json'));SH=[None]*9
LARGE=[3600,3600]  # 4 km au large : au-delà de ce que la caméra dessine (2,6 km), dans un sens comme dans l'autre
ecris=lambda n,d:(json.dump(d,open(T+n+'.tmp','w'),ensure_ascii=False,separators=(',',':')),os.replace(T+n+'.tmp',T+n))
P=json.load(open(T+'m2_placements.json'));P['duel']=[*LARGE,J['pont'],0]
for n,L in J['inst'].items(): P['inst'][n]=[[LARGE[0]+t[0],LARGE[1]+t[1],*t[2:]] for t in L]
P['shops']=[n or v for n,v in zip(SH,P['shops'])];P['inst']['shop_etal']=[[*s,1,0] for s in P['shops']];ecris('m2_placements.json',P)
M=json.load(open(T+'m2_modeles.json'));M['paquets']['m2p_duel']={'assets':J['assets'],'mats':{}}
for k,v in J['mats'].items(): M['mats'].setdefault(k,v)
for n in J['assets']: M['ou'][n]='m2p_duel'
ecris('m2_modeles.json',M);os.makedirs(T+'p',exist_ok=True);shutil.copy(I+'m2p_duel.bin',T+'p/m2p_duel.bin')
if os.path.exists(T+'fichiers.json'):
    F=[f for f in json.load(open(T+'fichiers.json')) if f[0]!='m2p_duel.bin'];F.append(['m2p_duel.bin',T+'p/m2p_duel.bin',os.path.getsize(T+'p/m2p_duel.bin')])
    for f in F:
        if os.path.exists(T+f[0]) and len(f)>2: f[2]=os.path.getsize(T+f[0])
    ecris('fichiers.json',F)
print('posé : duel',P['duel'],'· shops',len(P['shops']))
