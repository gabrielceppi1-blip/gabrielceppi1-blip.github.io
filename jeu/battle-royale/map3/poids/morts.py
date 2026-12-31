"""Ordre du 29 déc. : plus de maps multi ni zombies. Fait plus/a_retirer.json : tout ce que ni le Battle Royale (données m2_*), ni un module encore vivant du programme ne demande. Au moindre doute : gardé.
MORTS = modules qui ne servent qu'aux petites maps, aux lieux de deux contre deux et aux grandes fins ; un module zombies ou multi importé par un module vivant compte comme VIVANT."""
import pickle,re,collections
from base import *
from graphe import SRC,mots
import motifs,force
MORTS={x+'.js' for x in '''cartes cartes_esc petites26 deux_cartes deux_data deux_pose lieux_esc liste_esc lieux_g2 matieres_g2 decor_liste nav_esc serre_esc nuit carte_bus carte_ville pose_data ville25
 finale finale2 finale2_foule finale2_mots finale2_objets finale2_plans finale2_scene finale2_vallee finale3_objets finale_objets behemoth betes convoi quetes soldats blasons tournoi'''.split()}
TABLES={'toits27_data.js','corrige27.js','autos_lieux.js'}  # des mesures rangées par nom de modèle : elles ne demandent rien
VIF={q:t for q,t in SRC.items() if q not in MORTS|TABLES};INDEX=open(D+'index.html').read();CODE='\n'.join(VIF.values())+INDEX
MOT=set(re.findall(r'[A-Za-z_]\w*',re.sub(r'/\*.*?\*/',' ',CODE,flags=re.S)));FORT=set().union(*[F for q,F in force.FORT.items() if q in VIF])
RV=[(r,q,s) for r,q,s in motifs.R if q in VIF and not re.fullmatch(r'\+?\.?(webp|bin|json|mp3)|\$\{[^}]*\}\.(webp|bin|json|mp3)',s)]
A,DE,M,dbl,U,JS=pickle.load(open(D+'g.pkl','rb'));JV={n:X for n,X in JS.items() if not n.startswith('plus_esc_') and n not in('m2_murs.json','butin_2.json','portes_2.json')};J1=set().union(*JV.values())
JF=set()
for x in J1: JF|=set(re.split(r'[ ,|;:/]+',x))
def tenu(n,plus=()):
    for r,q,s in RV:
        if q in plus or not r.match(n): continue
        if not s.startswith('+'): return q+' '+s
        d=n[:-len(s)+1]
        if d.rstrip('_') in FORT or d in J1 or d.split('_')[0]=='sol': return q+' '+s
    return None
inst=set(json.loads(lire('m2_placements.json'))['inst']);TOUJOURS=re.compile(r'arme|grenade|soins|machines|dedans_meubles|train|plus_film|nature')
LIT={'batiments','objets','lieux','village','rues0','rues1','rues2','rues3','train','armes','armes2','soins','machines'}
# le monde remplace encore les vieilles voitures par les neuves (autosLieux) : garder tout ce que celles du Battle Royale peuvent devenir, dans chaque état
T_=dict(re.findall(r"(?:^|[,{\s])([a-z_]\w*):\[(\[\[.*?\]\]),",open(D+'code/autos_lieux.js').read(),flags=re.M));VOIT={'auto2_berline'}
for n in set(T_)&inst: VOIT|={'auto2_'+k+s for k in re.findall(r"\['(\w+)'",T_[n]) for s in('','_epave','_brule')}
viv={n for n in A if n in VOIT or n in inst or DE[n].startswith('m2') or TOUJOURS.search(DE[n]) or n in FORT or n in J1}
viv|={n for n in A if n not in viv and tenu(n,('autos2.js',))}
viv|={n for n in A if any(n[:i] in viv for i,c in enumerate(n) if c=='_')}  # les pièces d'un modèle gardé : pickup_porte_g est fabriqué par `${objet}_${k}${n}`, aucun motif ne le voit (31 déc.)
pile=list(viv)
while pile:
    n=pile.pop();X=set();mots({k:v for k,v in A[n].items() if k not in('parts','col')},X)
    for q in (X&set(A))-viv: viv.add(q);pile.append(q)
for n in A:
    m=re.match(r'porte_(.+?)_(\d+|service|coulisse_[gd])$',n)
    if m and m[1] in viv: viv.add(n)
per=collections.defaultdict(list)
for n in A: per[DE[n]].append(n)
fich={};mod={};rec={}
for b in sorted(x[:-5] for x in E if x.endswith('.json') and x not in JS and x!='m2_modeles.json'):
    tous=list(json.loads(lire(b+'.json'))['assets']);v=[k for k in tous if k in viv and DE.get(k)==b or k not in A];m=[k for k in tous if k not in v]
    ecr=[k for k in tous if k in viv and DE.get(k)!=b]  # refait par un fichier lu après
    if TOUJOURS.search(b) or not m: continue
    if not v and b not in LIT and not(b in FORT): mod[b]=tous;fich[b+'.bin']=fich[b+'.json']='modèles des petites maps et des anciennes maisons, posés nulle part dans le Battle Royale'
    else: rec[b]=[k for k in m if k not in ecr]
rec={b:L for b,L in rec.items() if L}
for n in E:
    if n.startswith('plus_esc_'): fich[n]='lieu de deux contre deux'
    if n.startswith('lum_') and n[4:-5] in A and n[4:-5] not in viv and n[:-5] not in FORT: fich[n]='lumière d’un modèle posé nulle part'
# matières : portées par un modèle gardé, ou nommées par un module vivant
AJ=[];MJ={}
for n in E:
    if n.endswith('.json') and n not in JS and n not in fich:
        X=json.loads(lire(n));MJ[n]=X.get('mats',{});L=set(rec.get(n[:-5],()));AJ+=[a for D_ in(X['paquets'].values() if 'paquets' in X else [X]) for k,a in D_['assets'].items() if k not in L]
utiles={p['m'] for a in AJ for P in a['parts'].values() for p in P};toutes={m for X in MJ.values() for m in X}
mats_morts=sorted(m for m in toutes-utiles if m not in MOT and m not in JF and not re.search(r"['\"`]"+re.escape(m)+r"['\"`]",CODE) and not tenu(m));mm=set(mats_morts)
im=lambda f_:{X[m][k] for X in MJ.values() for m in X if f_(m) for k in('couleur','relief','rugosite_metal') if X[m].get(k)}
g=im(lambda m:m not in mm);DOUTE=re.compile(r'^(plus_armes|nat_|butin|portes|montre_|pack|menu|carte|m2_|liste|mots|perso|heros|film|musique|voix)')
z=lambda n:E[n][1]+(E[n][7] if len(E[n])>8 else 0)
def preuve(n):
    b=n.rsplit('.',1)[0]
    if DOUTE.match(n): return 'doute'
    if n in CODE or b in FORT or b in MOT or re.search(r"['\"`/ ]"+re.escape(b)+r"['\"`. ]",CODE): return 'nommé'
    if n in JF or b in JF: return 'données'
    return tenu(n) or tenu(b)
MODELE={x+s for x in per for s in('.bin','.json')}
img=[];autres=[]
for n in sorted(E):
    if n in fich or n in g or n in MODELE or n.startswith('lum_'): continue
    if not preuve(n): (img if n.endswith('.webp') else autres).append(n)
# tranché à la main le 31 déc. (doute.py) : gardés seulement par un motif trop large (carte_+, voix_+, p_${}…) ; plus aucun lieu, voix, monstre ni mode de ce nom dans le programme. carte_2 = la vraie carte ; voix_sb_* = la fin de partie (sacre.js)
EN_PLUS=re.compile(r'carte_(?!2\.)\w+\.webp|voix_(?!sb_)\w+\.mp3|p_(zombie\d|toxique|mutant|garde|gonfle|colosse|behemoth|chien)(_n)?\.webp|aff_(fond|figure)_(escarmouche|infecte|confirme|zombies)\.webp|menu_zombies\.webp|musique_(boss|depart|finale)\.mp3|mots\.json')
for n in E:
    if EN_PLUS.fullmatch(n): fich[n]='vieux modes : vignettes des petites maps, voix, monstres et affiches'
for n in autres: fich[n]='demandé seulement par les petites maps, le deux contre deux ou les grandes fins'
json.dump({'fichiers':fich,'modeles':mod,'recoupe':rec,'images':img,'garde_mats':sorted(toutes-mm),'mats_morts':mats_morts},open(D+'plus/a_retirer.json','w'),ensure_ascii=False,indent=0)
pickle.dump((sorted(viv),sorted(FORT)),open(D+'viv.pkl','wb'))
if __name__=='__main__':
    s=lambda L: round(sum(map(z,L))/1e6,1);k=collections.defaultdict(list)
    for n,w in fich.items(): k[w].append(n)
    print('modèles gardés',len(viv),'sur',len(A));[print(w,len(L),s(L)) for w,L in k.items()];print('autres :',[(n,z(n)//1000) for n in sorted(autres,key=z,reverse=True)[:14]])
    print('recoupés',{b:(len(L),len(per[b])) for b,L in rec.items()});print('images',len(img),s(img),collections.Counter(re.split('[_.]',n)[0] for n in img).most_common(24));print('matières mortes',len(mm),'sur',len(toutes))
    print('voitures gardées',sorted(VOIT&set(A)));[print('  gardé',p,round(sum(z(n) for n in E if n.startswith(p))/1e6,1),collections.Counter(str(preuve(n))[:40] for n in E if n.startswith(p)).most_common(3)) for p in('fin2','anim_fin','tv_','aff_','film','kit_','sol_','concrete','p_','carte_','lum_','cm_','bf_')]
    print('gardés par motif :',collections.Counter(tenu(n,('autos2.js',)) for n in viv if n not in inst and not DE[n].startswith('m2') and n not in FORT and n not in J1 and not TOUJOURS.search(DE[n])).most_common(6))
