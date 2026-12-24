# bash prends.sh : takes the newest files of the eight maps (cartes/<id>/sortie, outils/images) into f/ and checks them. To be run again at the very end by the boss, before the assembly.
cd /tmp/claude-0/s/676820219990/scratchpad/v192/pose; python3 - <<'P'
import json,os,shutil,struct,time
S='/tmp/claude-0/s/676820219990/scratchpad/';V=S+'v192/';F=V+'pose/f/';IM=V+'outils/images/';JEU=[S+'plus191/',S+'v15/donnees/petit/'];IDS='cloitre rotonde serre toits chai train palace theatre'.split();voulu={};tot=0;faute=[]
for m in IDS:
    d=V+f'cartes/{m}/sortie/';j=d+f'plus_esc_{m}.json';b=d+f'plus_esc_{m}.bin'
    if not(os.path.exists(j) and os.path.exists(b)): faute.append(f'{m} : pas encore construite');continue
    for _ in range(3):   # a builder may be writing at this very moment
        try: J=json.load(open(j));n=os.path.getsize(b);break
        except Exception: time.sleep(2)
    K=J['carte'];fin=max([p['x']+p['i']*(4 if p['w'] else 2) for p in J['parts']]+[J['col']['p']+J['col']['n']*18]);
    if fin>n: faute.append(f'{m} : le .bin est trop court ({n} pour {fin}) : construction en cours ? relancer')
    for k in('A','B','drapeau','lim','lum'):
        if k not in K: faute.append(f'{m} : il manque {k} dans la fiche')
    L=os.path.basename(K['lum']['f']);miens={f'plus_esc_{m}.json':j,f'plus_esc_{m}.bin':b,L:d+L};im=set()
    for f in J['mats'].values():
        for k in 'dna':
            if f.get(k): im.add(f[k])
    du_jeu=0
    for x in sorted(im):
        if any(os.path.exists(q+x) for q in JEU): du_jeu+=1;continue
        if os.path.exists(IM+x): miens[x]=IM+x
        else: faute.append(f'{m} : image introuvable {x}')
    p=0
    for x,s in miens.items():
        if not os.path.exists(s): faute.append(f'{m} : manque {x}');continue
        voulu[x]=s;p+=os.path.getsize(s)
    age=time.strftime('%H:%M',time.gmtime(os.path.getmtime(b)));print(f"{m:9s} {age}  {p/1e6:5.2f} Mo (formes {n/1e6:.2f}, images {sum(os.path.getsize(s) for x,s in miens.items() if x.startswith('esct'))/1e6:.2f}), {du_jeu} images du jeu, {sum(q['i'] for q in J['parts'])//3} triangles, {'nav' if K.get('nav') else 'sans nav'}")
for m in IDS:
    x=f'carte_{m}.webp'
    for s in(V+f'pose/images/{x}',):
        if os.path.exists(s): voulu[x]=s
        else: faute.append(f'{m} : pas de photo {x}')
import filecmp
for x in os.listdir(F):       # what no map uses any more goes away
    if (x.startswith('esc') or x.startswith('plus_esc')) and x not in voulu: os.remove(F+x)
n=0
for x,s in voulu.items():
    if os.path.exists(F+x) and filecmp.cmp(F+x,s,False): continue
    shutil.copy(s,F+'.n');os.replace(F+'.n',F+x);n+=1
tot=sum(os.path.getsize(F+x) for x in voulu);print(f'{n} fichiers changés ; en tout {len(voulu)} fichiers, {tot/1e6:.1f} Mo (dans la page : {tot*1.0/1e6:.1f} Mo ×', 'le codage de la page)');json.dump(sorted(voulu),open(V+'pose/fichiers.json','w'),indent=0)
print('\n'.join('ATTENTION '+f for f in faute) or 'tout est là')
P
