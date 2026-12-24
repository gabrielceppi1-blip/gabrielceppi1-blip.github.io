# bash prends.sh : takes the newest files of the eight maps (cartes/<id>/sortie, outils/images) into f/ and checks them. To be run again at the very end by the boss, before the assembly.
cd /tmp/claude-0/s/676820219990/scratchpad/v192/pose; python3 - <<'P'
import json,os,shutil,struct,time,zlib
import numpy as np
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
def serre(j,b):          # the shapes, packed as neuf/serre_esc.js opens them, and opened again here to be sure
    J=json.load(open(j));b=open(b,'rb').read();out=[]
    def seize(at,n,c):
        v=np.frombuffer(b,np.uint16,n*c,at).reshape(-1,c);d=np.diff(v.astype(np.int32),axis=0,prepend=np.zeros((1,c),np.int32)).astype(np.int16).T.ravel();z=((d.astype(np.int32)<<1)^(d.astype(np.int32)>>15))&65535
        out.append((z&255).astype(np.uint8).tobytes()+(z>>8).astype(np.uint8).tobytes())
    huit=lambda at,n:out.append(np.frombuffer(b,np.uint8,n*4,at).reshape(-1,4).T.tobytes())
    for p in J['parts']:
        n=p['n'];seize(p['p'],n,4);huit(p['r'],n);seize(p['u'],n,2)
        if 'l' in p: seize(p['l'],n,2)
        if 'k' in p: huit(p['k'],n)
        i=np.frombuffer(b,np.uint32 if p['w'] else np.uint16,p['i'],p['x']).astype(np.int64);d=np.diff(i,prepend=0);z=np.where(d<0,-2*d-1,2*d)
        if z.size and z.max()>=1<<24: raise SystemExit('index trop loin')
        out.append((z&255).astype(np.uint8).tobytes()+(z>>8&255).astype(np.uint8).tobytes()+(z>>16).astype(np.uint8).tobytes())
    seize(J['col']['p'],J['col']['n'],9);return b'ESC1'+zlib.compress(b''.join(out),9)
for x in os.listdir(F):       # what no map uses any more goes away
    if (x.startswith('esc') or x.startswith('plus_esc')) and x not in voulu: os.remove(F+x)
n=0
for x,s in voulu.items():
    if x.endswith('.bin'):
        try: z=serre(s[:-4]+'.json',s)
        except Exception as e: faute.append(f'{x} : illisible ({e}), construction en cours ? relancer');continue
        if os.path.exists(F+x) and open(F+x,'rb').read()==z: continue
        open(F+'.n','wb').write(z)
    elif os.path.exists(F+x) and filecmp.cmp(F+x,s,False): continue
    else: shutil.copy(s,F+'.n')
    os.replace(F+'.n',F+x);n+=1
tot=sum(os.path.getsize(F+x) for x in voulu);print(f'{n} fichiers changés ; en tout {len(voulu)} fichiers, {tot/1e6:.1f} Mo (dans la page : {tot*1.0/1e6:.1f} Mo ×', 'le codage de la page)');json.dump(sorted(voulu),open(V+'pose/fichiers.json','w'),indent=0)
print('\n'.join('ATTENTION '+f for f in faute) or 'tout est là')
P
