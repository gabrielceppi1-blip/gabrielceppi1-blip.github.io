"""Contrôle automatique du site simulé (essai.py) contre le site d'aujourd'hui : modèles posés, noms du programme, matières, images, petites maps. Finit par TOUT EST BON ou la liste des écarts."""
import io,os,pickle,re,collections,numpy as np
from base import *
import base,graphe,motifs
from graphe import SRC,mots
from PIL import Image
sys_=__import__('sys');sys_.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/place/donnees');from recoupe import bouts;sys_.path.insert(0,D)
J2=json.load(open(D+'essai/liste.json'));E2={e[0]:e for e in J2['f']};OU2={}
for p in J2['p']:
    o=0
    for h,t in zip(p[1][::2],p[1][1::2]): OU2[h]=(p[0],o,t);o+=t
la={x.split()[2] for x in subprocess.run(['git','-C',R,'ls-tree','-r',C,'combat/f/'],capture_output=True,text=True).stdout.splitlines()} and {l.split('/')[-1] for l in subprocess.run(['git','-C',R,'ls-tree','-r','--name-only',C,'combat/f/'],capture_output=True,text=True).stdout.splitlines()}
ici=set(os.listdir(D+'essai/f'));BL={}
def blob2(h):
    if h in ici:
        if h.startswith('p') and h not in BL: BL.clear();BL[h]=open(D+'essai/f/'+h,'rb').read()
        return BL[h] if h in BL else open(D+'essai/f/'+h,'rb').read()
    return blob(h)
def brut2(h):
    if h not in OU2: return blob2(h)
    p,o,t=OU2[h];return blob2(p)[o:o+t]
def lire2(n):
    b=brut2(E2[n][3]);return zlib.decompress(b) if E2[n][2] else b
sha=lambda b,n=14: hashlib.sha1(b).hexdigest()[:n]
import hashlib
mal=collections.defaultdict(list)
# 1. chaque fichier de la liste existe, à la bonne taille, avec la bonne empreinte
for p in J2['p']:
    if p[0] not in ici|la: mal['paquet absent'].append(p[0]);continue
    if p[0] in ici:
        b=blob2(p[0]);o=0
        if sha(b,13)!=p[0][1:]: mal['paquet abîmé'].append(p[0])
        for h,t in zip(p[1][::2],p[1][1::2]):
            if sha(b[o:o+t])!=h: mal['morceau abîmé'].append(h)
            o+=t
        if o!=len(b): mal['paquet mal compté'].append(p[0])
for n,e in E2.items():
    for h,z in[(e[3],e[1])]+([(e[8],e[7])] if len(e)>8 else []):
        if h in OU2: ok=OU2[h][2]==z
        elif h in ici: b=blob2(h);ok=len(b)==z and sha(b)==h
        else: ok=h in la and (h==E[n][3] and z==E[n][1] or len(E[n])>8 and h==E[n][8] and z==E[n][7])
        if not ok: mal['fichier introuvable'].append(n)
    if e[4:7]!=E[n][4:7] or len(e)!=len(E[n]) or e[9:]!=E[n][9:]: mal['réglage changé'].append(n)
print('1. fichiers',len(E),'→',len(E2))
# 2. modèles : ceux d'hier moins les retirés ; mêmes formes, mêmes murs, mêmes matières
A,DE,M,_=graphe.monde();A2,DE2,M2,_=graphe.monde(E2,lire2);RT=json.load(open(D+'plus/a_retirer.json'))
parti={k for L in RT['modeles'].values() for k in L}|{k for L in RT['recoupe'].values() for k in L}
pose_br=set(json.loads(lire2('m2_placements.json'))['inst'])
viv,FORTS=map(set,pickle.load(open(D+'viv.pkl','rb')));pm=viv;import force;from morts import VIF,VOIT,RV,MORTS,TABLES
for n in pose_br:
    if n not in A2 and n in A: mal['modèle posé perdu'].append(n)
for n in VOIT:
    if n in A and n not in A2: mal['voiture perdue'].append(n)
for n in A:
    if n not in A2:
        if n not in parti or n in pose_br|pm: mal['modèle perdu'].append(n)
    elif A[n]!=A2[n] or DE[n]!=DE2[n]: mal['modèle changé'].append(n)
def mat_ok(n):
    for P in A2[n]['parts'].values():
        for p in P:
            a,b=M.get(p['m']),M2.get(p['m'])
            if a!=b: mal['matière changée'].append(p['m']+' '+n)
            for k in('couleur','relief','rugosite_metal'):
                f=(a or {}).get(k)
                if f in E and f not in E2: mal['image perdue'].append(f+' '+n)
for n in A2: mat_ok(n)
par=collections.defaultdict(list)
for n in A2: par[DE2[n]].append(n)
k=0
for n in E2:
    if n.endswith(('.bin','.gz')) and E2[n][3]!=E[n][3]:
        a,b=lire(n),lire2(n)
        if n.endswith('.gz'): import gzip;a,b=gzip.decompress(a),gzip.decompress(b)
        k+=1
        if a==b: continue
        if n[:-4] not in RT['recoupe']: mal['contenu changé'].append(n);continue
        for m in par[n[:-4]]:
            c=A2[m].get('col')
            if any(a[i:j]!=b[i:j] for i,j in bouts(A2[m])) or c and c.get('n') and a[c['p']:c['p']+c['n']*4]!=b[c['p']:c['p']+c['n']*4]: mal['formes changées'].append(m)
print('2. modèles',len(A),'→',len(A2),'; posés dans le Battle Royale',len(pose_br),'; demandés par le programme vivant ou posés',len(pm),'; fichiers de formes comparés',k)
# 3. .json : même contenu une fois ouverts (sauf modèles et matières retirés)
mm=set(RT['mats_morts'])
for n in E2:
    if n.endswith('.json') and E2[n][3]!=E[n][3]:
        a,b=json.loads(lire(n)),json.loads(lire2(n))
        if a!=b:
            if not isinstance(a,dict) or set(a)!=set(b) or any(a[q]!=b[q] for q in a if q not in('assets','mats')) or set(a['assets'])-set(b['assets'])-parti or set(a['mats'])-set(b['mats'])-mm-{x for x in a['mats'] if x not in M2}: mal['.json changé'].append(n)
# 4. noms du programme : tout fichier nommé (en entier, ou fabriqué par un début de nom) est encore là
ote=set(E)-set(E2);CODE='\n'.join(VIF.values())+open(D+'index.html').read();J_=set()
for n in E2:
    if n.endswith('.json'): J_|=set(re.findall(r'[\w. -]+\.(?:webp|bin|json|mp3|webm|woff2)',lire2(n).decode()))
doute=[]
for n in ote:
    b=n.rsplit('.',1)[0]
    if n in CODE or n in J_: mal['nommé mais ôté'].append(n)
    elif n.endswith('.webp') and not n.startswith('lum_') and re.search(r"['\"`]"+re.escape(b)+r"['\"`]",CODE): mal['nommé mais ôté'].append(n)
    else:
        s=[s for r_,q,s in RV if r_.match(n) and not s.startswith('+')]
        if s and not n.startswith(('plus_','lum_')): doute.append((n,s[0]))
TX=CODE+' '.join(lire2(n).decode() for n in E2 if n.endswith('.json') and n!='m2_murs.json');reg=[]
for n in ote:
    m=re.match(r'(.+?)_(col|nor|arm|arm_|n|c|r|a)\.webp$',n)
    if m and re.search(r'(?<!\w)'+re.escape(m[1])+r'(?!\w)',TX): reg.append(n)
print('   images ôtées dont le début de nom existe encore quelque part (à regarder) :',len(reg),reg[:12])
if doute: mal['motif'].extend(doute)
print('4. fichiers ôtés',len(ote),collections.Counter(n.rsplit('.',1)[-1] for n in ote))
# 5. images changées : mêmes dimensions ; couleurs jamais changées ; écarts
T=json.load(open(D+'table.json'));dec=lambda b: np.array(Image.open(io.BytesIO(b)).convert('RGBA')).astype(np.int16);c=collections.Counter();pire=[0,0,0]
for n in E2:
    if not n.endswith('.webp'): continue
    for i in(3,8):
        if len(E2[n])<=i or E2[n][i]==E[n][i]: continue
        a,b=dec(brut(E[n][i])),dec(brut2(E2[n][i]))
        if a.shape!=b.shape: mal['dimensions'].append(n);continue
        d=np.abs(a-b);rgb=[float(d[...,x].mean()) for x in range(3)];al=float(d[...,3].mean());c['images']+=1
        if max(rgb)>0 and not n.endswith(('_n.webp','_nor.webp','_arm.webp')): mal['couleur touchée'].append(n)
        if max(rgb)>1.5 or al>1.5: mal['écart trop grand'].append((n,rgb,al))
        if al>0 and not n.endswith('_arm.webp'): mal['transparence touchée'].append(n)
        pire=[max(pire[0],max(rgb)),max(pire[1],al),max(pire[2],int(d[...,3].max()))];c['pareilles au point près']+=not d.any()
print('5.',dict(c),'pire écart moyen relief',round(pire[0],2),'hauteur',round(pire[1],2),'(au plus',pire[2],')')
print('ÉCARTS',{k:(len(v),v[:6]) for k,v in mal.items()} if mal else 'aucun : TOUT EST BON')  # la partie 6 (qui nomme encore un ôté) est longue : à lancer sans limite de temps
tot=lambda j:0
S=__import__('retire').sert(J2);import retire
gd=sum(int(l.split()[3]) for l in subprocess.run(['git','-C',R,'ls-tree','-r','-l',C],capture_output=True,text=True).stdout.splitlines() if 'combat/f/' in l and l.split('/')[-1] in S and l.split('/')[-1] not in ici and l.split('/')[-1]!='liste.json')
ng=sum(os.path.getsize(D+'essai/f/'+h) for h in ici if h in S);print('poids de f/ après',round((gd+ng+os.path.getsize(D+'essai/liste.json'))/1e6,1),'Mo ; site',round((gd+ng+os.path.getsize(D+'essai/liste.json'))/1e6+948.651-941.868,1))
import retire as _r;m1=_r.manque(J,blob);m2_=_r.manque(J2,blob2);print('5b. images citées ou modèles posés absents : avant',len(m1),', après',len(m2_))
if m2_-m1: mal['manque nouveau'].extend(sorted(m2_-m1))
# 6. où le programme parle encore d'un fichier ou d'un modèle ôté
AN={n:n for n in A if n not in A2};AN|={n:n for n in ote};AN|={n[:-5]:n for n in ote if n.endswith('.webp')};pat=re.compile(r'(?<![\w])('+'|'.join(sorted(map(re.escape,AN),key=len,reverse=True))+r')(?![\w])');out=[]
for q,t in SRC.items():
    L=collections.defaultdict(set)
    for i,l in enumerate(t.split('\n'),1):
        for m in pat.finditer(l): L[m[1]].add(i)
    if L: out.append((q,'MORT (petites maps, 2 contre 2, grandes fins)' if q in MORTS else 'tableau de mesures' if q in TABLES else 'VIVANT',L))
import motifs as mo
fab=collections.defaultdict(set)
for r_,q,s in mo.R:
    if q not in TABLES and not s.startswith('+') and len(re.sub(r'\W','',s))>3:
        k_=[n for n in ote if r_.match(n)]
        if k_: fab[(q,s)]|=set(k_)
open(D+'endroits.txt','w').write('\n'.join(f'{q} [{w}] {len(L)} noms : '+', '.join(f'{n} (l. {min(v)})' for n,v in sorted(L.items())[:400]) for q,w,L in sorted(out,key=lambda x:x[1]!='VIVANT'))+'\n\nNOMS FABRIQUÉS\n'+'\n'.join(f'{q} {s} : {len(v)} fichiers, ex. {sorted(v)[:3]}' for (q,s),v in fab.items()))
print('6. modules vivants qui nomment un ôté :',{q:len(L) for q,w,L in out if w=='VIVANT'});print('   noms fabriqués :',{f'{q} {s}':len(v) for (q,s),v in list(fab.items())[:14]})
print('ÉCARTS',{k:(len(v),v[:6]) for k,v in mal.items()} if mal else 'aucun : TOUT EST BON')
