"""python3 v25/assemble.py [out=Final25] : the whole V2.5 from its parts, always in the same order. Can be run again whenever a part changes.
Code: S/v25/<out>/ = v21/Final + the corrections of each part (ORDRE) + their new files. Data: S/plus25/ = plus21 by hard links + the data of each part (never written in place).
Prints one line per part, then what no longer fits. Exit code 1 when a correction finds no place, a file has a fault or a picture is missing."""
import json,os,shutil,glob,subprocess,sys,re,math
from collections import Counter
S='/tmp/claude-0/s/676820219990/scratchpad/';V=S+'v25/';P=V+'pret/';K=S+'v22/pret/';A=dict(x.split('=',1) for x in sys.argv[1:] if '=' in x)
O=V+A.get('out','Final25')+'/';D=S+'plus25/';J=lambda p:json.load(open(p,encoding='utf8'));mal=[];dit=print;BEAU=S+'v15/donnees/beau/'# the oldest pictures, added by the build
import fcntl;VERROU=open(V+'assemble.lock','w');fcntl.flock(VERROU,fcntl.LOCK_EX)  # a page that loads holds it (shared): the folders are never changed under it
# ---------- which part wins, in writing ----------
# order of the corrections: the engine of the street first (it brings the colours of the points), grounds, shops, places, factories, weapons, bodies, cars
ORDRE=[('R rue, image',S+'v22/rue/corr.json'),('T2 sols',K+'corr_sols_monts.json'),('O magasins',P+'corr_magasins.json'),('D lieux',P+'decors_corr.json'),('U industrie',P+'industrie/corr_industrie.json'),('W armes',P+'armes/corr.json'),('P2 corps',V+'corps/corr.json'),('V véhicules',P+'vehicules/corr.json'),('X exécutions',P+'executions/corr.json'),('X après corps',P+'executions/corr_apres_corps.json'),('S skins',P+'skins/corr.json'),('liaisons',V+'liaisons.json')]
# parts still on their way: taken as soon as their folder is there; left aside by name with sans=X,S
TARD=('X ','S ');SANS=tuple(x+' ' for x in A.get('sans','').split(',') if x);ORDRE=[(n,p) for n,p in ORDRE if not n.startswith(SANS or '\0') and (os.path.exists(p) or not n.startswith(TARD))];LA=[d for n,d in(('X ','executions/'),('S ','skins/')) if n not in SANS and os.path.isdir(P+d)]
# two teams change the same line: these corrections are left aside, the line that does both is in liaisons.json
# what the joints have already settled, in their own way
REPRIS=[*[('relecture',f,a) for f,a in(('monde.js','import {peauDecor,balancoires'),('monde.js','function material(n,kind,a){'),('monde.js',"const key=n+'|'+kind"),('monde.js','const f=/brique'),('monde.js','if(p.c!==undefined)g.setAttribute'),('autos2.js',"'auto2'+(globalThis"),('nettete.js','const sg=globalThis'))],('D lieux','monde.js','function material(n,kind,a){'),('V véhicules','perso.js','return bouts(fin2(r,D),D,')]
CODE=[K+'*.js',P+'*.js',V+'neuf/*.js',P+'industrie/*.js',P+'armes/neuf/*.js',V+'corps/neuf/*.js',P+'vehicules/neuf/*.js',*[P+d+'neuf/*.js' for d in LA]]
# shops of O that take the place of a house of M: (old kind, index) -> shop
BOUTIQUES=J(V+'boutiques.json') if os.path.exists(V+'boutiques.json') else {}
# ---------- code ----------
T=O[:-1]+'.n/';shutil.rmtree(T,ignore_errors=True);shutil.copytree(S+'v21/Final',T,ignore=shutil.ignore_patterns('__pycache__','*.py','android'))
def corrige(nom,p):
    if not os.path.exists(p):
        if nom!='liaisons':mal.append(f'{nom} : pas de {p[len(S):]}')
        return
    n=0;L=J(p)
    for c in L:
        f,a,b=c[:3];q=T+f
        if any(nom==x and f==y and a.startswith(z) for x,y,z in REPRIS):n+=1;continue
        if not os.path.exists(q):mal.append(f'{nom} : {f} n’existe pas');continue
        t=open(q,encoding='utf8').read();k=t.count(a)
        if k==1:open(q,'w',encoding='utf8').write(t.replace(a,b));n+=1
        elif k==0 and b in t:n+=1  # another part has already put the very same line
        else:mal.append(f'{nom} : {f}, texte trouvé {k} fois : '+a[:90].replace('\n','⏎'))
    dit(f'{nom:14} {n}/{len(L)} corrections')
for nom,p in ORDRE[:-1]:
    if nom!='X après corps':corrige(nom,p)  # that one speaks of a file of P2, copied just below
vu={}
for g in CODE:
    for f in sorted(glob.glob(g)):
        b=os.path.basename(f)
        if b in vu and open(vu[b],'rb').read()!=open(f,'rb').read():mal.append(f'{b} livré deux fois, différent : {vu[b][len(S):]} et {f[len(S):]} (le second est pris)')
        vu[b]=f;shutil.copy(f,T+b)
for x in ORDRE:
    if x[0]=='X après corps':corrige(*x)
corrige(*ORDRE[-1])  # the joints see the text of everybody
corrige('relecture',V+'relecture/corr_relecture.json')  # the code review
if os.path.exists(V+'dernier.json'):corrige('dernier',V+'dernier.json')  # what the assembled game itself has shown: distances, speed
for f in sorted(glob.glob(T+'*.js')):
    r=subprocess.run(['node','--input-type=module','--check'],stdin=open(f),capture_output=True,text=True)
    if r.returncode:mal.append(f'SYNTAXE {os.path.basename(f)} : '+r.stderr.strip().split('\n')[0][:160])
shutil.rmtree(O,ignore_errors=True);os.rename(T[:-1],O[:-1])
# ---------- data ----------
N=D[:-1]+'.n/';shutil.rmtree(N,ignore_errors=True);os.makedirs(N)
for f in os.listdir(S+'plus21'):os.link(S+'plus21/'+f,N+f)
def met(a,n):
    if os.path.exists(N+n):os.remove(N+n)
    os.link(a,N+n)
def ecrit(o,n):
    if os.path.exists(N+n):os.remove(N+n)
    json.dump(o,open(N+n,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
for d in(K,S+'v22/rue/sortie/',P,P+'industrie/',P+'armes/data/',V+'corps/jeu/data/',P+'vehicules/data/',*[P+d+'data/' for d in LA if os.path.isdir(P+d+'data')]):
    for f in os.listdir(d):
        if f.endswith('.webp') or(d.endswith('/data/') and os.path.isfile(d+f)):met(d+f,f)
bu,po=J(S+'plus21/butin_2.json'),J(S+'plus21/portes_2.json')
def paquet(src,nom):
    """One package under the name the engine reads; the pictures of the shared materials get their settled names."""
    j=J(src+'.json')
    for k,d in j['mats'].items():
        if k.startswith('kit_') and k!='kit_vitre':d.update(couleur=k+'_col.webp',relief=k+'_nor.webp',rugosite_metal=k+'_arm.webp')
    bu.update(j.get('butin') or {});po.update(j.get('portes') or {});ecrit(j,nom+'.json');met(src+'.bin',nom+'.bin');return j['assets']
genres={};pieds={};
def prend(src,nom):
    for k,a in paquet(src,nom).items():
        genres[k]=nom
        if a.get('pied') and max(a['pied'][2]-a['pied'][0],a['pied'][3]-a['pied'][1])>4:pieds[k]=a['pied']
prend(S+'v22/rue/sortie/plus_rue','plus_rue')
# the houses of the Vieux Bourg: asked for by cartes.js, not by the valley
for f in sorted(glob.glob(K+'maison_kit_*.json')):prend(f[:-5],'plus_'+os.path.basename(f)[:-5])
for f in sorted(glob.glob(P+'plus_*.json')):prend(f[:-5],os.path.basename(f)[:-5])
for n in('objets_vie','supermarche',*[os.path.basename(f)[:-5] for f in sorted(glob.glob(P+'boutique_*.json'))]):
    if os.path.exists(P+n+'.bin'):prend(P+n,'plus_'+n)
# ---------- the places of the valley ----------
pl=J(S+'plus21/placements_2.json');I=pl['inst'];ote={};pose=Counter();absent=Counter()
# what D takes away is his: nobody else replaces it (stations, garage, the places of the playgrounds)
Q=J(P+'decors_pose.json');a_D={(o['thing'],o['index']) for o in Q['oter']};cede=Counter()
def change(R,ou,qui,garde=lambda r:True):
    for r in R:
        if not garde(r):continue
        cle=(r['vieux'],r['i'])
        if cle in a_D:cede[qui+' '+r['neuf']]+=1;continue
        if cle in ote:mal.append(f"{qui} : {r['vieux']} {r['i']} ({r['lieu']}) déjà pris par {ote[cle]}");continue
        q=list(I[r['vieux']][r['i']])
        if abs(q[0]-r['x'])>.05 or abs(q[1]-r['y'])>.05:mal.append(f"{qui} : {r['vieux']} {r['i']} n’est plus à sa place");continue
        n=r['neuf']
        if not(os.path.exists(ou+n+'.json') and os.path.exists(ou+n+'.bin')):absent[qui+' '+r['lieu']]+=1;continue
        if n not in genres:prend(ou+n,'plus_'+n)
        q[0]+=r.get('dx',0);q[1]+=r.get('dz',0);q[3]+=r.get('tour',0);ajout.setdefault(n,[]).append(q);ote[cle]=qui;pose[qui]+=1
ajout={}
# 1. the shops of O where boutiques.json says so
for r in BOUTIQUES.get('places',[]):change([r],P,'O boutiques')
# 2. the churches: M builds the new walls, O the old church with its furniture. A new one is taken only once it is furnished
def meublee(n):
    p=K+n+'.json'
    return os.path.exists(p) and any(a.get('garni') or a['parts'].get('meuble') for k,a in J(p)['assets'].items() if k==n)
eg=lambda r:not re.match(r'(eglise|chapelle)_val',r['neuf']) or meublee(r['neuf'])
M=[r for r in J(S+'v22/maisons/remplace.json') if(r['vieux'],r['i']) not in ote];nues=sorted({r['neuf'] for r in M if not eg(r)});change(M,K,'M maisons',eg)
for n in('eglise','eglise_creuse','chapelle','chapelle_lierre','eglise_ruine'):
    if os.path.exists(P+n+'.bin'):prend(P+n,'plus_zz_'+n)
# 3. factories, port, bases
change(J(P+'industrie/remplace.json'),P+'industrie/','U industrie')
par={}
for(k,i),q in ote.items():par.setdefault(k,set()).add(i)
# 4. D counts in the old list: his work comes before the lines go away
od=0
for o in Q['oter']:
    k,i=o['thing'],o['index'];q=I[k][i]
    if abs(q[0]-o['x'])>.05 or abs(q[1]-o['y'])>.05:mal.append(f'D : {k} {i} n’est plus à sa place');continue
    if(k,i) in ote:mal.append(f"D veut ôter {k} {i}, remplacé par {ote[(k,i)]} : "+o.get('why','')[:60])
    par.setdefault(k,set()).add(i);od+=1
# 5. small things that a new wall of M would cut
for k,i in J(S+'v22/maisons/oter.json'):par.setdefault(k,set()).add(i)
for k,s in par.items():
    I[k]=[q for i,q in enumerate(I[k]) if i not in s]
    if not I[k]:del I[k]
for n,L in ajout.items():I.setdefault(n,[]).extend(L)
pl['balancoires']=[]
for q in Q['poser']:
    e=[q['x'],q['y'],q['z'],q['turn'],1,0]
    if q.get('mobile')=='balancoire':pl['balancoires'].append(e+[q['thing']])
    else:I.setdefault(q['thing'],[]).append(e)
for r in J(P+'industrie/ajouts.json'):
    n=r['neuf']
    if n not in genres and os.path.exists(P+'industrie/'+n+'.bin'):prend(P+'industrie/'+n,'plus_'+n)
    I.setdefault(n,[]).append([r['x'],r['y'],r['z'],r['tour'],r.get('echelle',1),r.get('teinte',0)])
if os.path.exists(V+'supermarche_place.json') and 'supermarche' in genres:
    # its ground is made level in our copy of the heights, and what grew there goes away or follows
    import array
    q=J(V+'supermarche_place.json');h=array.array('H');h.frombytes(open(S+'plus21/hauteur_2.bin','rb').read());n=897;g=math.radians(q['tour']);c,s=math.cos(g),math.sin(g);bas,haut=pl['bas'],pl['haut'];mx,my=q['demi']
    m=lambda v:v/65535*(haut-bas)+bas
    def loin(x,y):
        a,b=(x-q['x'])*c+(y-q['y'])*s,-(x-q['x'])*s+(y-q['y'])*c;return math.hypot(max(0,abs(a)-mx),max(0,abs(b)-my))
    C=[(i,j) for i in range(n) for j in range(n) if abs(j-448-q['x'])<34 and abs(448-i-q['y'])<34];z0=sorted(m(h[i*n+j]) for i,j in C if loin(j-448,448-i)<=0);z0=z0[len(z0)//2]
    def niveau(x,y,z):
        t=max(0,1-loin(x,y)/q['fondu']);t=t*t*(3-2*t);return z+(z0-z)*t
    for i,j in C:h[i*n+j]=max(0,min(65535,round((niveau(j-448,448-i,m(h[i*n+j]))-bas)/(haut-bas)*65535)))
    os.remove(N+'hauteur_2.bin');open(N+'hauteur_2.bin','wb').write(h.tobytes());ot=0
    for k in list(I):
        if k.startswith(('sapin','arbre','buisson','souche','rocher','bois_mort')):a=len(I[k]);I[k]=[p for p in I[k] if loin(p[0],p[1])>1.6];ot+=a-len(I[k])
        for p in I[k]:
            if loin(p[0],p[1])<q['fondu']:p[2]=niveau(p[0],p[1],p[2])
    I['supermarche']=[[q['x'],q['y'],round(z0,3),q['tour'],1,0]];dit(f"supermarché : sol à {z0:.2f} m, {ot} arbres et buissons ôtés")
# 6. what the assembled game has shown to be inside a new wall: [thing, x, y (north)], taken away from its place
for k,x,y in J(V+'oter_assemblage.json') if os.path.exists(V+'oter_assemblage.json') else []:
    q=[p for p in I.get(k,[]) if math.hypot(p[0]-x,p[1]-y)>.3]
    if len(q)==len(I.get(k,[])):mal.append(f'assemblage : {k} vers {x}, {y} n’est plus là')
    else:I[k]=q
ecrit(pl,'placements_2.json')
if os.path.exists(P+'decors_butin.json'):
    b=J(P+'decors_butin.json');bu.update(b.get('butin',{}));po.update(b.get('portes',{}))
for f,q in(('butin',bu),('portes',po)):
    for k,v in J(S+f'v22/maisons/{f}_ajout.json').items():
        if k in genres:q[k]=v
ecrit(bu,'butin_2.json');ecrit(po,'portes_2.json')
for d,f in((P+'armes/',P+'armes/retirer.txt'),(P+'vehicules/',P+'vehicules/retirer.txt')):
    for l in open(f,encoding='utf8') if os.path.exists(f) else []:
        l=l.strip()
        if l and os.path.exists(N+l) and not os.path.exists(d+'data/'+l):os.remove(N+l)
# ---------- does everything find its files? ----------
connus=set(genres)|{'arbre_a','arbre_b','sapin'}
for f in os.listdir(BEAU):
    # what the build adds and plus21 does not hold
    if f.endswith('.json') and not os.path.exists(N+f):
        try:j=J(BEAU+f)
        except Exception:continue
        if isinstance(j,dict) and 'assets' in j:connus|=set(j['assets'])
for f in os.listdir(N):
    if not f.endswith('.json'):continue
    try:j=J(N+f)
    except Exception:continue
    if not isinstance(j,dict) or 'assets' not in j:continue
    connus|=set(j['assets'])
    if not f.startswith('plus_esc_') and not os.path.exists(N+f[:-5]+'.bin') and not os.path.exists(BEAU+f[:-5]+'.bin'):mal.append(f'{f} sans son .bin')
    if f in{n+'.json' for n in genres.values()}:
        for m,d in j['mats'].items():
            for c in('couleur','relief','rugosite_metal'):
                if d.get(c) and not os.path.exists(N+d[c]) and not os.path.exists(BEAU+d[c]):mal.append(f'image absente : {d[c]} ({m}, {f})')
# the small maps too: every name of their lists (cartes.js, decor_liste.js, liste_esc.js) must be an object, or be made of several (MADE), or by rue.js
faits=set(re.findall(r'(\w+):(?:\(|0\b)',re.search(r'const MADE=\{(.*?)\n?\};',open(O+'cartes.js',encoding='utf8').read(),re.S).group(1)))|set(re.findall(r'A\.(rue_\w+)=',open(O+'rue.js',encoding='utf8').read()))
for f in('cartes.js','carte_bus.js','carte_ville.js','decor_liste.js'):
    if not os.path.exists(O+f):continue
    c=open(O+f,encoding='utf8').read();noms=set()
    for l in re.findall(r"\b(?:o|loin):[`']([^`']+)[`']",c):noms|={x.split()[0] for x in l.replace('\n','').split(';') if x.strip()}
    noms|=set(re.findall(r"\['([a-z]\w+)',\d+\]",c))
    for n in sorted(noms-connus-faits):mal.append(f'{f} demande {n}, que personne ne livre')
for k in I:
    if k not in connus and I[k]:mal.append(f'objet posé mais inconnu : {k} x{len(I[k])}')
# ---------- two buildings in the same place? ----------
bat=[]
LEGER=re.compile(r'^(conteneur|cargo|chalutier|cour_|sacs_|gabion|herisson|barrage|tuyaux|allee_|aire_|stade_|place_|quai|voie|train_|marque|dalle|heliport|grue)|_sol$|_lignes$')
for k,L in I.items():
    a=None if LEGER.search(k) else pieds.get(k)
    for p in L if a else []:
        g=math.radians(p[3]);bat.append((k,p[0]+((a[0]+a[2])/2*math.cos(g)-(a[1]+a[3])/2*math.sin(g))*p[4],p[1]+((a[0]+a[2])/2*math.sin(g)+(a[1]+a[3])/2*math.cos(g))*p[4],(a[2]-a[0])/2*p[4],(a[3]-a[1])/2*p[4],math.cos(g),math.sin(g),p[2]))
for i,a in enumerate(bat):
    for b in bat[i+1:]:
        dx,dy=a[1]-b[1],a[2]-b[2]
        if abs(a[7]-b[7])>3:continue
        if dx*dx+dy*dy>(math.hypot(a[3],a[4])+math.hypot(b[3],b[4]))**2:continue
        o=min(sum(q[3]*abs(q[5]*x+q[6]*y)+q[4]*abs(-q[6]*x+q[5]*y) for q in(a,b))-abs(dx*x+dy*y) for x,y in((a[5],a[6]),(-a[6],a[5]),(b[5],b[6]),(-b[6],b[5])))
        if o>.9:mal.append(f'{a[0]} et {b[0]} se chevauchent de {o:.1f} m vers {a[1]:.0f}, {a[2]:.0f}')
shutil.rmtree(D,ignore_errors=True);os.rename(N[:-1],D[:-1])
dit(f"places : {dict(pose)} | D {len(Q['poser'])} posés, {od} ôtés | supermarché {'posé' if I.get('supermarche') else 'PAS ENCORE'}")
if cede:dit('laissés à D :',dict(cede))
if absent:dit('gardent l’ancienne maison en attendant :',dict(absent))
if nues:dit('églises neuves encore vides, l’église meublée de O reste :',', '.join(nues))
L=os.listdir(D);dit(f"code {len(glob.glob(O+'*.js'))} fichiers | données {len(L)} fichiers, {sum(os.path.getsize(D+f) for f in L)/1e6:.0f} Mo | {len(genres)} objets nouveaux")
dit('RIEN À REPRENDRE' if not mal else f'{len(mal)} À REPRENDRE :\n  '+'\n  '.join(sorted(set(mal))))
sys.exit(1 if mal else 0)
