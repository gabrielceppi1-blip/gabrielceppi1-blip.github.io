"""The great clean-up of the data. Reads etude/page (every file of the delivered page), writes f/ (packs rewritten), otes.txt (files to leave out) and etude/bilan.json (what, why, how much).
Nothing is opened for writing in place: f/ holds only new files."""
import json,os,re,glob,collections,hashlib,zlib,shutil,sys
S='/tmp/claude-0/s/676820219990/scratchpad'; M=S+'/v2/menage'; P=M+'/etude/page/'; F=M+'/f/'; T=json.load(open(M+'/etude/tailles.json')); Z=json.load(open(M+'/etude/dims.json')); SRC=S+'/v2/Tout192/'
shutil.rmtree(F,ignore_errors=True); os.makedirs(F)
code='\n'.join(open(f,encoding='utf8').read() for f in glob.glob(SRC+'*.js'))
bilan=collections.defaultdict(lambda:dict(quoi=[],pourquoi='',page=0,leger=0,carte=0))
LT=json.load(open(S+'/web/legerv192/f/liste.json')); LEG={n:z for n,z,*_ in LT}
def carte(n,kind):      # bytes on the card, as serre.js squeezes them
    w,h=Z[n]; a=1 if kind=='n' else .5
    return w*h*a*4/3
def note(k,pourquoi,n,car=0,page=None,leger=None):
    b=bilan[k]; b['pourquoi']=pourquoi; b['quoi'].append(n); b['page']+=T[n][0] if page is None else page; b['leger']+=LEG.get(n,0) if leger is None else leger; b['carte']+=car
otes=set()
def ote(n,k,p,car=0):
    if n in T and n not in otes: otes.add(n); note(k,p,n,car)
# ---------- 1. files nobody asks for ----------
packs={}; brut={}
for f in sorted(os.listdir(P)):
    if f.endswith('.json'):
        d=open(P+f,'rb').read()
        if d.startswith(b'{"assets"'): packs[f[:-5]]=json.loads(d)
allj=''.join(open(P+f,encoding='utf8').read() for f in os.listdir(P) if f.endswith('.json'))
ote('heros_femme_b_c.x.webp','Images de soldats en trop','ancienne copie oubliée, aucun nom du code ne peut la demander')
for n in('p_soldat_n.webp','p_soldat2_n.webp'): ote(n,'Images de soldats en trop','relief remplacé par celui du corps commun (perso.json : relief « homme »)')
for n in('corps_femme.bin','corps_femme.json'): ote(n,'Ancien corps de femme (3D)','remplacé par perso_femme, plus jamais lu')
ote('bras.glb','Anciens bras (3D)','remplacés par les gants, plus aucun fichier .glb n’est lu')
for n in T:
    if re.match(r'etabli_(sac0|sac2|sac3|sac11|sac62|sac64|kabar\d?|radio|grenade_|coffret2)_',n): ote(n,'Établi : sacs, couteaux et radio jamais posés','objets essayés pour l’établi, absents de sa fiche')
    if re.match(r'plus_bus_tombe_[123]_Graves',n) or n in('plus_bus_Bus_carrosserie_arm.webp','plus_bus_Bus_panneaux_arm.webp'): ote(n,'Tombes et bus : copies des mêmes images','la fiche ne se sert que d’une des quatre')
    if re.match(r'plus_grenade_(dirty_carpet|wood_floor_deck)_',n): ote(n,'Stand de grenades : tapis et plancher jamais posés','aucune matière ne s’en sert')
    if re.match(r'plus_ville_camion_couche[0-9a-f]+_dds_col',n): ote(n,'Camion couché : copies en petit','la fiche se sert déjà des images du camion de l’armée')
    if re.fullmatch(r'vif_\w+\.webp',n): ote(n,'Peintures vivantes : deuxième copie','les mêmes images existent sous menu_vif_…, seules lues')
for n in('menu_depot','menu_akm','menu_m4','menu_ksr','menu_pistolet'): ote(n+'.webp','Images de l’ancien menu (1.0)','le menu ne les demande plus')
ote('feu_passageMaterial_031_col.webp','Images orphelines','aucune matière ne s’en sert')
for n in('bus_freins','c4_bip','lance_grenade','forge_marteau','portiere_ferme'): ote(n+'.mp3','Sons jamais joués','aucun appel dans le code')
for n in otes: assert n not in allj or n.endswith('.json'),n
# ---------- 2. objects never placed ----------
MORTS={'echantillon','echantillon2','herbe_0','herbe_1','herbe_2','ponton','barriere_tole','voie2_0','voie2_17','place','pont_rail','grue_geante','echelle',*[f'voie{i}' for i in range(1,19)]}
inst=json.load(open(P+'placements_2.json')); assert not MORTS&set(inst['inst'])
vus=set()
for f in glob.glob(M+'/etude/vus*.txt'):
    j=json.loads(open(f).read().split('\nERREURS')[0]); vus|=set(j['A'])|set(j['G'])|set(j['parts'])
assert not MORTS&vus,MORTS&vus
demandees=set()
for f in glob.glob(M+'/etude/vus*.txt'):
    j=json.loads(open(f).read().split('\nERREURS')[0]); demandees|=set(j['M'])|set(j['B'])
def pics(m): return[m[k] for k in('couleur','relief','rugosite_metal') if k in m]
sert=set()
for p,j in packs.items():
    for n,a in j['assets'].items():
        if n in MORTS: continue
        for l in a['parts'].values():
            for q in l: sert.add(q['m'])
changes=set(); dernier={}
for p,j in packs.items():
    for n in j['mats']: dernier[n]=p
avant=collections.defaultdict(list)      # picture -> kinds loaded today
NOMS_SANS=re.compile(r'^(Bois|Feuilles) (sapin|arbre_[ab])|^Loin arbre')
def charge(n,m):      # what faite() reads today
    if NOMS_SANS.search(n): return[]
    verre=bool(m.get('verre')) and not re.search('fence|shrub',n); o=[]
    if 'couleur' in m and not n.startswith('Vitrage') and not verre and not re.search(r'aircon.*02$',n): o.append((m['couleur'],'c'))
    if 'relief' in m and not verre: o.append((m['relief'],'n'))
    if 'rugosite_metal' in m and not verre: o.append((m['rugosite_metal'],'d'))
    return o
mats={n:packs[p]['mats'][n] for n,p in dernier.items()}
for n,m in mats.items():
    for f,k in charge(n,m): avant[f].append((n,k))
total0=sum(carte(f,v[0][1]) for f,v in avant.items() if f in Z)
# matters nobody wears any more
for n in list(mats):
    if n in sert or n in demandees or re.search(r"['\"`]"+re.escape(n)+r"['\"`]",code): continue
    for p,j in packs.items():
        if n in j['mats']: del j['mats'][n]; changes.add(p)
    del mats[n]
# ---------- 3. pictures that are loaded and never seen ----------
PAS=re.compile(r"^(maison_bois (?!tilesglass)|epicerie |manufacture building$|chateau_eau|auvent |vieille_ferme|pont_pierre|villa |mairie |maison_ruine|bricole |chalet |maison_brulee|bois_arbre|Ajour (bois_arbre|tas_)|Rayonnage Cardboard|cartons|botte|banc_bois Wood|Soin |auto_bleue (chair|panel|interior|steering|handle|wheel_panel|lamp$|Material)|bac_roulant|sacs_noirs|chariot_cafe chair|fourgon_noir|break_bleu Body|bulldozer Flashing|bateau_peche MainColor|chalutier_rouge aerations|Finale 4x4 interieur)")
MAT=re.compile(r"^(epicerie|villa (?!Whitello)|mairie main|bricole|chalet Material_00[13]|maison_brulee Material__51)")
vides=0
for n,m in list(mats.items()):
    d=dict(m); verre=bool(d.get('verre')) and not re.search('fence|shrub',n); feuille=re.search(r'^Feuilles|^Loin|shrub|searsia',n) and not re.search(r' n_',n)
    if verre:
        if 'couleur' in d: d['metal']=min(.3,d.get('metal',0)); del d['couleur']
        d.pop('relief',None); d.pop('rugosite_metal',None)
    elif n.startswith('Vitrage') or re.search(r'aircon.*02$',n) or n=='Peinture blanche':
        if 'couleur' in d:
            if 'rugosite_metal' not in d: d['metal']=min(.3,d.get('metal',0))
            del d['couleur']
    if feuille: d.pop('relief',None)
    if n=='Loin sapin':
        for k in('couleur','relief','rugosite_metal'): d.pop(k,None)
    if 'rugosite_metal' in d and '_arm_' in d['rugosite_metal'] and PAS.search(n) and MAT.search(n): del d['rugosite_metal']; d['rugosite']=.84; d['metal']=0
    if d!=m: vides+=1; mats[n]=d; packs[dernier[n]]['mats'][n]=d; changes.add(dernier[n])
# ---------- 4. the same picture under several names: one is kept ----------
H=collections.defaultdict(list); servies={f for m in mats.values() for f in pics(m)}
for f in servies:
    if f in T: H[hashlib.md5(open(P+f,'rb').read()).hexdigest()].append(f)
sep={f for n in('Brique','Brique brune') for f in pics(mats[n])}      # monde.js gives these their own scale: never shared
genre=lambda f:(bool(re.search('_feuilles',f)),bool(re.search('_loin',f)),'_arm_' in f)
FICHES=''.join(open(P+f,encoding='utf8').read() for f in os.listdir(P) if f.endswith('.json') and f[:-5] not in packs)      # the sheets of the eight places, of the bench…: what they name stays
rang=lambda f:(f not in FICHES,f.startswith('plus_'),f.startswith('Ajour'),not re.search(re.escape(f),code),f)
vers={}
for L in H.values():
    G=collections.defaultdict(list)
    for f in L:
        if f not in sep: G[genre(f)].append(f)
    for L in G.values():
        L.sort(key=rang)
        for f in L[1:]:
            vers[f]=L[0]
PETITES={'plus_grenade_grey_plaster_02_d.webp':'grey_plaster_02_d.webp','plus_grenade_worn_planks_d.webp':'worn_planks_d.webp','plus_ville_worn_planks_d.webp':'worn_planks_d.webp','plus_ville_worn_tile_floor_d.webp':'plus_dedans_worn_tile_floor_d.webp','plus_ville_worn_plaster_wall_d.webp':'plus_dedans_worn_plaster_wall_d.webp','plus_grenade_rusty_metal_02_d.webp':'rusty_metal_02_d.webp','plus_ville_rusty_metal_02_d.webp':'rusty_metal_02_d.webp','plus_ville_floor_tiles_06_d.webp':'floor_tiles_06_d.webp','plus_ville_volets.webp':'volets.webp'}
print('briques à part',sep)
for a,b in PETITES.items():
    if a in servies and b not in sep and a not in sep: vers[a]=vers.get(b,b); assert b in T,b
for a in list(vers):
    while vers[a] in vers: vers[a]=vers[vers[a]]
for p,j in packs.items():
    for n,m in j['mats'].items():
        for k in('couleur','relief','rugosite_metal'):
            if m.get(k) in vers: m[k]=vers[m[k]]; changes.add(p)
mats={n:packs[p]['mats'][n] for n,p in dernier.items() if n in packs[p]['mats']}
apres=collections.defaultdict(list)
for n,m in mats.items():
    for f,k in charge(n,m): apres[f].append((n,k))
total1=sum(carte(f,v[0][1]) for f,v in apres.items() if f in Z)
encore={f for p in packs.values() for m in p['mats'].values() for f in pics(m)}
for f in sorted(servies0:=({f for f in avant}|servies|{x for x in T if x.endswith('.webp') and x in allj})):
    if f in encore or f not in T or f in otes: continue
    if re.search(r"['\"`]"+re.escape(f)+r"['\"`]",code) or f.startswith(('etabli_','piste_','heros_','nat_','esct_','esc_')) or f in FICHES: continue
    g=carte(f,avant[f][0][1]) if f in avant else 0
    if f in vers: ote(f,'Images en double' if f not in PETITES else 'Images en double, en plus petit','la même image existe sous un autre nom : tout le monde se sert de celle-là',g)
    elif f in avant and any(n in mats for n,_ in avant[f]) : ote(f,'Images chargées mais jamais vues','vitres, feuilles et bois peints : le jeu les ouvrait puis les laissait de côté',g)
    elif f in avant: ote(f,'Images d’objets jamais posés','elles n’habillaient que des objets qu’aucune map ne pose',g)
    else: ote(f,'Images de vitres jamais ouvertes','une vitre se dessine sans image',0)
# ---------- 5. the packs written again, shapes without the dead objects ----------
PAR=dict(p=lambda q:q['n']*8,r=lambda q:q['n']*4,u=lambda q:q['n']*8,l=lambda q:q['n']*8,k=lambda q:q['n']*4,x=lambda q:q['i']*(4 if q.get('w') else 2))
formes=0; formesL=0
for p,j in packs.items():
    m=[n for n in j['assets'] if n in MORTS]
    for n in m: del j['assets'][n]
    if m or p=='objets':
        b=open(P+p+'.bin','rb').read(); o=bytearray(); ici={}
        def mets(at,l):
            if (at,l) in ici: return ici[at,l]
            while len(o)%4: o.append(0)
            ici[at,l]=len(o); o.extend(b[at:at+l]); return ici[at,l]
        for n,a in j['assets'].items():
            assert not a.get('garni')
            for l in a['parts'].values():
                for q in l:
                    for k,f in PAR.items():
                        if k in q and not isinstance(q[k],list): q[k]=mets(q[k],f(q))
            if isinstance(a.get('col'),dict) and a['col'].get('n'): a['col']['p']=mets(a['col']['p'],a['col']['n']*36)
        open(F+p+'.bin','wb').write(o); z0,z1=T[p+'.bin'][0],int(len(zlib.compress(bytes(o),9))*1.0316); formes+=z0-z1; changes.add(p)
        note('Objets 3D jamais posés sur aucune map','rails et pont de l’ancienne île, grue géante, ponton, herbes d’essai… : aucun plan ne les pose, aucun code ne les demande',p+'.bin : '+(', '.join(m) if len(m)<9 else 'voie1 à voie18, '+', '.join(x for x in m if not x.startswith('voie')))+(' et les armes de la 1.0 restées dans le fichier' if p=='objets' else ''),0,z0-z1,LEG.get(p+'.bin',0)-len(zlib.compress(bytes(o),9)))
for p in changes: json.dump(dict(assets=packs[p]['assets'],mats=packs[p]['mats']),open(F+p+'.json','w'),separators=(',',':'))
open(M+'/otes.txt','w').write('\n'.join(sorted(otes))+'\n')
json.dump(bilan,open(M+'/etude/bilan.json','w'),ensure_ascii=False,indent=1)
print('paquets réécrits',sorted(changes)); print('fichiers ôtés',len(otes),'matières allégées',vides,'doubles',len(vers)); print('carte : images du monde',round(total0/1e6),'->',round(total1/1e6),'Mo')
for k,b in sorted(bilan.items(),key=lambda x:-x[1]['page']): print(f"{k} | {len(b['quoi'])} | {b['page']/1e6:.2f} Mo page | {b['leger']/1e6:.2f} léger | {b['carte']/1e6:.1f} carte | {b['pourquoi']}")
print('TOTAL',*[round(sum(b[k] for b in bilan.values())/1e6,2) for k in('page','leger','carte')])

shutil.copyfile(S+'/ile/sortie/web/tree_small_02_loin.webp',F+'esct_arbre_loin.webp')      # the far trees of La Rotonde, that had been left out
