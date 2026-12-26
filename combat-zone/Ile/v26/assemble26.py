"""python3 v26/assemble26.py [sans=a,b] [avec=a,b] [out=Final26] [data=plus26] [essai=1] : V2.6 = the assembled V2.5 of this moment (v25/Final25, plus25) + the parts of S/v26 that are ready.
Never writes in v25, plus25 or web/lien25. Code: S/v26/<out>/. Data: S/<data>/, hard links on plus25, never written in place. essai=1: says what would happen, leaves nothing.
pret26.json says which parts are ready ({"part": true|"why not"}); sans= leaves one out, avec= takes one that is not marked. liaisons26.json: {"laisse":[[part,file,start of its text,why,[only if these parts are in]]],"corr":[[file,old,new,[parts it needs]]]}.
Each correction is « once », « already there », « not found », « found n times » or « clash with <part> » (found in V2.5, changed since by that part). Report: v26/rapport26.txt. Exit 1 when something does not fit."""
import json,os,re,sys,glob,shutil,subprocess,fcntl,time
S='/tmp/claude-0/s/676820219990/scratchpad/';V=S+'v26/';A=dict(x.split('=',1) for x in sys.argv[1:] if '=' in x);J=lambda p:json.load(open(p,encoding='utf8'));mal=[];note=[];L_=[]
def dit(*a):s=' '.join(map(str,a));print(s);L_.append(s)
O=V+A.get('out','Final26')+'/';D=S+A.get('data','plus26')+'/';V25=S+'v25/Final25/';D25=S+'plus25/';BEAU=S+'v15/donnees/beau/'
VERROU=open(V+'assemble26.lock','w');fcntl.flock(VERROU,fcntl.LOCK_EX)
V5=open(S+'v25/assemble.lock');fcntl.flock(V5,fcntl.LOCK_SH)  # V2.5 is not built anew while it is read here
# ---------- the parts, in their order ----------
# name: corrections, new code, data folders (packages without « plus_ » take their name in the game), ready-made step on the data
P=lambda d,**k:{'corr':[V+d+'/corr.json'],'neuf':[V+d+'/neuf'],'data':[V+d+'/data'],**k}
def OUT(d):
    """A part whose data are made by a program of its own: <part>/<part>.py seulement=data data=<folder> (as pose.py)."""
    p=V+d+'/'+d+'.py';return{'outil':['python3',p,'seulement=data']} if os.path.exists(p) else {}
PARTS={
 'charge':{'corr':[S+'v25/charge_corr.json']},'amis':{'corr':[S+'v25/amis_corr.json']},  # still to come from V2.5: « already there » once dernier.json holds them
 'industrie':{'data':[V+'lieux/industrie_v25/pret']},
 'lieux':P('pose',data=[],outil=['python3',V+'pose/pose.py','seulement=data']),
 # routes: after the big places, before the farms (its step on the data, if it has one: outil.py code=/data=, same rules as pose.py)
 'routes':P('routes',**OUT('routes')),'caisses':P('caisses',**OUT('caisses')),'fermes':P('fermes',**OUT('fermes')),
 'maisons':{'textes':[['peaux25.js',"n!=='kit_enseigne'&&","!n.startsWith('kit_enseigne')&&"]],'data':[V+'maisons/pret']},
 'ligne13':P('ligne13'),'valbrune':P('valbrune'),'petites_maps':P('petites_maps',data=[V+'petites_maps/pret',V+'images/petites']),'deux_maps':P('deux_maps'),
 'armes':P('armes'),'poignees':P('poignees',**OUT('poignees')),'fondu':P('fondu',**OUT('fondu')),'fluide':P('fluide',corr=[V+'fluide/corr_nets.json']),'reseau':P('reseau'),'skins':P('skins'),'beaute':P('beaute'),'collisions':P('collisions'),'lancement':P('lancement'),'butin':P('butin'),'elimine':P('elimine'),
}
PRET=J(V+'pret26.json') if os.path.exists(V+'pret26.json') else {};sans=set(filter(None,A.get('sans','').split(',')));avec=set(filter(None,A.get('avec','').split(',')))
for x in sans|avec:
    if x not in PARTS and x!='liaisons':sys.exit('partie inconnue : '+x+' ; il y a '+' '.join(PARTS))
LA=[n for n in PARTS if n not in sans and(PRET.get(n) is True or n in avec)]
DANS=set(LA)|{n for n in PARTS if n not in sans and PRET.get(n)=='dans la V2.5'}  # for the joints: what V2.5 holds by itself counts too
for n in PARTS:
    if n not in LA:dit(f"{n:13} laissée de côté : {'sans=' if n in sans else PRET.get(n,'pas encore prête')}")
LI=J(V+'liaisons26.json') if os.path.exists(V+'liaisons26.json') and 'liaisons' not in sans else {'laisse':[],'corr':[]}
# ---------- code ----------
T0={os.path.relpath(p,V25):open(p,encoding='utf8').read() for p in glob.glob(V25+'**/*',recursive=True) if p.endswith(('.js','.html','.css'))};T=dict(T0);HIST=[('V2.5',{})];NEUFS={};bilan={}
def qui(f,a):
    """Who changed this text since V2.5: the first part after which it is no longer there."""
    if T0.get(f,'').count(a)!=1:return None
    for n,ch in HIST[1:]:
        if f in ch and ch[f].count(a)!=1:return n
def corrige(nom,L,ou=''):
    c={'une fois':0,'déjà':0,'laissée':0};
    for f,a,b,*x in L:
        if any(q[0]==nom and f==q[1] and a.startswith(q[2]) and set(q[4] if len(q)>4 else[])<=DANS for q in LI['laisse']):c['laissée']+=1;continue
        if f not in T:mal.append(f'{nom} : {f} n’existe pas');continue
        k=T[f].count(a)
        if b and b in T[f] and(k==0 or a in b):c['déjà']+=1
        elif k==1:T[f]=T[f].replace(a,b);c['une fois']+=1
        else:
            w=qui(f,a);mal.append(f"{nom} : {f}, "+(f'CHOC avec {w}' if w else f'trouvé {k} fois' if k else 'PAS TROUVÉ')+' : '+a[:110].replace('\n','⏎'))
    r=', '.join(f'{v} {k}' for k,v in c.items() if v);dit(f'{nom:13} {sum(c.values())}/{len(L)} corrections ({r})');bilan[nom]=c
for n in LA:
    q=PARTS[n];avant=dict(T);L=[*q.get('textes',[])];vus=set()
    for p in q.get('corr',[]):
        if os.path.exists(p):L+=J(p)
        elif q.get('neuf'):note.append(f'{n} : pas de {p[len(S):]}')
    for f in[f for d in q.get('neuf',[]) for f in sorted(glob.glob(d+'/*.js'))]:
        b=os.path.basename(f);t=open(f,encoding='utf8').read()
        if any(b==x[0] for x in L) and b in T:continue  # the whole file beside its corrections: the corrections are taken
        if b in NEUFS and T.get(b)!=t:mal.append(f'{n} : {b} déjà livré par {NEUFS[b]}, différent')
        elif b in T0 and T[b]!=T0[b] and t!=T[b]:mal.append(f'{n} : {b} remplace un fichier déjà corrigé')
        T[b]=t;NEUFS[b]=n;vus.add(b)
    if L or q.get('corr'):corrige(n,L)
    if vus:dit(f"{'':13} + {' '.join(sorted(vus))}")
    HIST.append((n,{f:t for f,t in T.items() if avant.get(f)!=t}))
corrige('liaisons26',[c[:3] for c in LI['corr'] if len(c)<4 or set(c[3])<=DANS])
# the names of the version, and nobody plays with somebody who has another one
for f in T:
    if f=='page.html' or f.endswith('.js'):T[f]=re.sub(r'\bv2\.5\b','v2.6',T[f])
m=re.findall(r"\.join\('\.'\)\+'-(\d+)'",T['jeu.js']);
if len(m)!=1:mal.append('VERSION du réseau introuvable dans jeu.js')
else:T['jeu.js']=T['jeu.js'].replace(f".join('.')+'-{m[0]}'",f".join('.')+'-{int(m[0])+3}'");dit(f'version v2.6, réseau -{m[0]} → -{int(m[0])+3}')  # +3 (-15): « lancement » changes what the host of the warm-up says; +2 before: what is online already carries +1 (Valbrune), and the chests are no longer drawn the same way
# ---------- data ----------
N=D[:-1]+'.n/';shutil.rmtree(N,ignore_errors=True);os.makedirs(N)
for f in os.listdir(D25):os.link(D25+f,N+f)
poids=0;neufs=set()
def met(a,n):
    global poids
    if os.path.exists(N+n):
        if os.path.samefile(a,N+n) or os.path.getsize(a)==os.path.getsize(N+n) and open(a,'rb').read()==open(N+n,'rb').read():return False
        os.remove(N+n)
    os.link(a,N+n);poids+=os.path.getsize(a);neufs.add(n);return True
def ecrit(o,n):
    t=json.dumps(o,ensure_ascii=False,separators=(',',':'))
    if os.path.exists(N+n):
        if open(N+n,encoding='utf8').read()==t:return False
        os.remove(N+n)
    open(N+n,'w',encoding='utf8').write(t);neufs.add(n);return True
bu,po=J(D25+'butin_2.json'),J(D25+'portes_2.json');DE={};sorte={}
def paquet(src,nom,part):
    """One package under the name the engine reads; the pictures of the shared materials get their settled names."""
    j=J(src+'.json')
    for k,d in j['mats'].items():
        if k.startswith('kit_') and k!='kit_vitre':d.update(couleur=k+'_col.webp',relief=k+'_nor.webp',rugosite_metal=k+'_arm.webp')
    for k in j['assets']:
        if DE.get(k,nom)!=nom:mal.append(f'{part} : {k} est dans {DE[k]} et dans {nom}')
        DE[k]=nom
    bu.update(j.get('butin') or {});po.update(j.get('portes') or {});a=ecrit(j,nom+'.json');b=met(src+'.bin',nom+'.bin');sorte[nom]=(part,set(j['assets']));return a or b
for n in LA:
    a0,q0=poids,0
    for d in PARTS[n].get('data',[]):
        if not os.path.isdir(d):continue
        F=sorted(os.listdir(d));PK={f[:-5] for f in F if f.endswith('.json') and f[:-5]+'.bin' in F and b'"assets"' in open(d+'/'+f,'rb').read(20)}
        for b in sorted(PK):
            nom=b if b.startswith('plus_') else 'plus_'+b
            if n=='industrie' and not os.path.exists(N+nom+'.json'):note.append(f'industrie : {nom} pas dans la V2.5');continue
            if nom in sorte and sorte[nom][0]!=n:
                if open(d+'/'+b+'.bin','rb').read()!=open(N+nom+'.bin','rb').read():note.append(f'{n} : {nom} n’est pas le même que celui de {sorte[nom][0]} (celui-ci gardé)')
                continue
            q0+=bool(paquet(d+'/'+b,nom,n))
        for f in F:
            if f.rsplit('.',1)[0] in PK:continue
            if f.endswith(('.webp','.webm','.mp3','.glb')) or f.startswith('plus_'):q0+=bool(met(d+'/'+f,f))
    if PARTS[n].get('outil'):
        ecrit(bu,'butin_2.json');ecrit(po,'portes_2.json');av={f:os.stat(N+f).st_ino for f in os.listdir(N)}
        r=subprocess.run([*PARTS[n]['outil'],'data='+N],capture_output=True,text=True);dit(f'{n:13} données :',(r.stdout.strip().split('\n') or[''])[-1][:200])
        if r.returncode:mal.append(f'{n} : {(r.stdout+r.stderr).strip()[-600:]}')
        bu,po=J(N+'butin_2.json'),J(N+'portes_2.json')
        for f in sorted(os.listdir(N)):  # what the step itself has put down
            if av.get(f)==os.stat(N+f).st_ino:continue
            neufs.add(f);q0+=1;poids+=os.path.getsize(N+f) if f not in av else 0
            if f.startswith('plus_') and f.endswith('.json') and f not in av and os.path.exists(N+f[:-5]+'.bin'):
                K=set(J(N+f)['assets']);sorte[f[:-5]]=(n,K)
                for k in K:DE[k]=f[:-5]
    if q0:dit(f'{n:13} données : {q0} fichiers neufs, {(poids-a0)/1e6:.1f} Mo')
ecrit(bu,'butin_2.json');ecrit(po,'portes_2.json')
# what the lists of the maps ask for: a finished model of V2.2 or V2.5 that the valley does not use is taken from its workshop
faits=set(re.findall(r'(\w+):(?:\(|0\b)',(re.search(r'const MADE=\{(.*?)\n?\};',T['cartes.js'],re.S) or [0,''])[1]))|set(re.findall(r'A\.(rue_\w+)=',T['rue.js']))
DEM=set()
for f in('cartes.js','carte_bus.js','carte_ville.js','decor_liste.js','petites26.js','pose_data.js','deux_data.js'):
    for l in re.findall(r"\b(?:o|loin):[`']([^`']+)[`']",T.get(f,'')):DEM|={(f,x.split()[0]) for x in l.replace('\n','').split(';') if x.strip() and re.match(r'[a-z]\w*$',x.split()[0])}
DEM={(f,k) for f,k in DEM if k not in faits};ONT={k for d in(N,BEAU) for f in os.listdir(d) if f.endswith('.json') and open(d+f,'rb').read(10)==b'{"assets":' for k in J(d+f)['assets']}
for k in sorted({k for f,k in DEM}-ONT-{'arbre_a','arbre_b','sapin'}):
    for d in(S+'v22/pret/',S+'v25/pret/',S+'v25/pret/industrie/',V+'maisons/pret/'):
        if os.path.exists(d+k+'.bin'):
            paquet(d+k,'plus_'+k,'atelier');note.append(f'{k} pris dans {d[len(S):]}, la V2.5 ne le livrait pas')
            if os.path.exists(d+f'lum_{k}.webp'):met(d+f'lum_{k}.webp',f'lum_{k}.webp')
            break
# a new house that no map asks for is not sent
code='\n'.join(t for f,t in T.items() if f.endswith('.js') and f not in('charge_liste.js','butin.js','credits.js'));pose=set(J(N+'placements_2.json')['inst']);mots=set(re.findall(r'[a-z]\w+',code))
otes=[]
for nom,(part,K) in list(sorte.items()):
    if part=='maisons' and not any(k in mots or k in pose for k in K if not k.startswith('porte_')):
        for e in('.json','.bin'):poids-=os.path.getsize(N+nom+e) if e=='.bin' else 0;os.remove(N+nom+e);neufs.discard(nom+e)
        for k in K:
            DE.pop(k,None);bu.pop(k,None);po.pop(k,None);l=f'lum_{k}.webp'
            if l in neufs:poids-=os.path.getsize(N+l);os.remove(N+l);neufs.discard(l)
        otes.append(nom[5:]);del sorte[nom]
if otes:dit(f'maisons que personne ne demande encore, laissées ({len(otes)}) :',' '.join(otes));ecrit(bu,'butin_2.json');ecrit(po,'portes_2.json')
# ---------- what is only ever put down on a map: read when one goes there (charge_liste.js, same rule as v25/charge_outils/lots.py) ----------
ex=re.compile(r'^(cartes.*|carte_.*|decor_liste|liste_esc|monde|autos_lieux|sols_monts|villages|rue|decor|dedans|cartes_esc|lieux_esc|sol_rue|credits|serre_esc|iles|defile|arrivee|charge_.*|pose_data|petites26|deux_.*|ville25|butin|collision_formes)\.js$')
lire=lambda t:'\n'.join(l for l in t.split('\n') if 'chantier:10' not in l and "k==='caserne'||k==='hangar'" not in l);s2='\n'.join(lire(t) for f,t in T.items() if f.endswith('.js') and not ex.match(f))
lit=set(re.findall(r"""['"`]([A-Za-z_][A-Za-z0-9_]*)['"`]""",s2))|set(re.findall(r"[{,\s]([A-Za-z_][A-Za-z0-9_]*):",s2))|set(re.findall(r"W\.A\.([a-z_0-9]+)",s2))
if 'charge_liste.js' in T:
    c=T['charge_liste.js'];M=set(re.search(r"new Set\('([^']*)'",c).group(1).split());veut={k for nom,(part,K) in sorte.items() if part in('maisons','ligne13','valbrune','lieux','petites_maps','deux_maps','atelier') for k in K}
    if 'ligne13' in LA:veut|=set(J(V+'ligne13/data/paquets.json')['pas_dans_charge_liste'])
    veut-=M;non={k for k in veut if k in lit};T['charge_liste.js']=re.sub(r"new Set\('[^']*'",lambda m:"new Set('"+' '.join(sorted(M|veut-non))+"'",c);dit(f'charge_liste : {len(M)} + {len(veut-non)} noms'+(f' (nommés dans le programme, lus au début : {" ".join(sorted(non))})' if non else ''))
# files of the new places: asked for when one goes there, never before the first match (lien26.py)
PL={DE[k] for k in pose if k in DE};json.dump({'demande':sorted(n for n in neufs if n.endswith('.bin') and n[:-4] in sorte and n[:-4] not in PL and sorte[n[:-4]][0] not in('industrie','armes','poignees','skins') or n.startswith('lum_') and n[4:-5] not in pose or n.startswith('kit_enseigne26')),'vallee':sorted(n for n in neufs if n.endswith('.bin') and n[:-4] in PL and sorte[n[:-4]][0]!='industrie' or n.startswith('lum_') and n[4:-5] in pose)},open(os.devnull if A.get('essai') else V+'lots26.json','w'),indent=0)
# ---------- code goes to its place ----------
Q=O[:-1]+'.n/';shutil.rmtree(Q,ignore_errors=True);shutil.copytree(V25,Q)
for f,t in T.items():
    if T0.get(f)!=t:open(Q+f,'w',encoding='utf8').write(t)
for f in sorted(T):
    if f.endswith('.js') and '/' not in f and T0.get(f)!=T[f]:
        r=subprocess.run(['node','--input-type=module','--check'],input=T[f],capture_output=True,text=True)
        if r.returncode:mal.append(f'SYNTAXE {f} : '+r.stderr.strip().split('\n')[0][:160])
# ---------- does everything find its files? ----------
connus=set(DE)|{'arbre_a','arbre_b','sapin'};la=set(os.listdir(N))|set(os.listdir(BEAU));NB=len(os.listdir(N))
for f in la:
    if f.endswith('.json'):
        try:j=J((N if os.path.exists(N+f) else BEAU)+f)
        except Exception:continue
        if isinstance(j,dict) and 'assets' in j:
            connus|=set(j['assets'])
            if f in neufs:
                if f[:-5]+'.bin' not in la:mal.append(f+' sans son .bin')
                for m_,d in j['mats'].items():
                    for c in('couleur','relief','rugosite_metal'):
                        if d.get(c) and d[c] not in la:mal.append(f'image absente : {d[c]} ({m_}, {f})')
for f,k in sorted(DEM-{(f,k) for f,k in DEM if k in connus}):mal.append(f'{f} demande {k}, que personne ne livre')
for k in sorted(pose-connus):mal.append('objet posé mais inconnu : '+k)
if A.get('essai'):shutil.rmtree(N);shutil.rmtree(Q)
else:
    for a,b in((Q,O),(N,D)):shutil.rmtree(b,ignore_errors=True);os.rename(a[:-1],b[:-1])
dit(f'parties : {" ".join(LA)} | {NB} fichiers de données dont {len(neufs)} neufs, {poids/1e6:.0f} Mo de plus que la V2.5 | {len(sorte)} paquets')
for x in note:dit('  note :',x)
dit('RIEN À REPRENDRE' if not mal else f'{len(mal)} À REPRENDRE :\n  '+'\n  '.join(dict.fromkeys(mal)))
if not A.get('essai'):open(V+'rapport26.txt','w',encoding='utf8').write(time.strftime('%H:%M:%S ',time.gmtime())+'\n'+'\n'.join(L_)+'\n')
sys.exit(1 if mal else 0)
