"""pose_lieux.py equipe1 [equipe2 …] : repart de la map nue (avant_lieux/), pose chaque lieu fini avec le pose.py de son équipe, refait les fichiers du site et fichiers.json. Le dernier état est dans lieux_poses.txt."""
import json,shutil,subprocess,sys,os,glob,time
DOS={'vertige':'rue29','port':'port29','gare':'gare30','braise':'braise29','temoin':'temoin29','beton':'beton29','stade':'stade29','hopital':'hopital29','place_cm':'place29','fete':'fete29'}   # 28 dec. : la rue d'essai (vrais modeles gratuits) a pris la place de l'ancien centre-ville
S='/tmp/claude-0/s/676820219990/scratchpad/';Q=S+'equipes/';F=Q+'final/';D=F+'etat/data/';P=F+'etat/pret/';PYB=S+'blender/env/bin/python';T0=time.time()
lis=lambda f:json.load(open(f))
def ecris(f,o):json.dump(o,open(f,'w'),ensure_ascii=False,separators=(',',':'))
SUITE=os.environ.get('SUITE')      # SUITE=1 : les lieux sont deja poses dans etat/ ; on refait seulement donnees, portes, coffres, fichiers
if not SUITE: shutil.rmtree(F+'etat',ignore_errors=True);os.makedirs(F+'etat')
REP=os.environ.get('REPRISE') and os.path.exists(F+'etat_lieux')   # REPRISE=1 : on repart des lieux deja poses, seul « transport » est refait (1 min au lieu de 4)
for a,b in(('pret3','pret'),('data3','data')):SUITE or shutil.copytree(F+'etat_lieux/'+b if REP else F+'avant_lieux/'+a,F+'etat/'+b)
avant=lis(D+'m2_placements.json');sh=avant['shops'];et=avant['inst'].get('shop_etal')
sys.path.insert(0,F);import range_lieux as RL;REP or SUITE or ecris(P+'m2_carte.json',RL.nettoie_map(lis(P+'m2_carte.json')))
if not REP and not SUITE: r=subprocess.run([sys.executable,Q+'reduit/plan_net.py',P,D],capture_output=True,text=True);print('== carte nettoyee',r.returncode,(r.stdout[-120:]+r.stderr[-400:]).strip())
for e in sys.argv[1:]:
    if SUITE or REP and e!='transport': continue
    if e=='transport' and not REP: shutil.rmtree(F+'etat_lieux',ignore_errors=True);shutil.copytree(F+'etat',F+'etat_lieux')
    r=subprocess.run([PYB if e in('beton','port','braise','vertige','stade','centrale','place_cm','hopital','manoir','fete','aerodrome','ecole','scierie','ferme','plage','lotissement','petits1','petits2','petits3','petits4','marche','phare','carriere','geantes','lac','campagne','mobilier','routes','reperes','evasion','details','quetes','guerre','vie') else sys.executable,Q+DOS.get(e,e)+'/donnees/pose.py',P,D],capture_output=True,text=True,cwd=Q+DOS.get(e,e)+'/donnees');print('==',e,r.returncode,(r.stdout[-500:]+r.stderr[-900:]).strip(),round(time.time()-T0),'s',flush=True)
    if r.returncode:sys.exit('RATÉ '+e)
r=subprocess.run(['true'],capture_output=True,text=True) if SUITE else subprocess.run([PYB,F+'flotte.py',P,'0,0','1275'],capture_output=True,text=True,env={**os.environ,'ASSEOIR':'1','MAX':'0'});print('== rien ne flotte',r.returncode,(r.stdout[-700:]+r.stderr[-500:]).strip(),round(time.time()-T0),'s')
if r.returncode:sys.exit('RATÉ flotte')
SR=Q+'serre/'      # 29 dec., 20 h : LA MAP SERREE (serre/serre.py). Tout se pose aux anciennes places, puis le vide est coupe ; la map posee large est gardee dans serre/etat_31
if not SUITE:
    r=subprocess.run([sys.executable,F+'repare31.py','ecrit'],capture_output=True,text=True);print('== retouches',r.returncode,(r.stdout[-300:]+r.stderr[-400:]).strip())      # retouches du chef : autos tamponneuses, pas d'herbe dans les pieces
    if r.returncode:sys.exit('RATÉ retouches')
    shutil.rmtree(SR+'etat_31',ignore_errors=True);shutil.copytree(F+'etat',SR+'etat_31')
r=subprocess.run([PYB,Q+'voies/pose_neuf.py',SR+'etat_31',P,D],capture_output=True,text=True);print('== map serree, routes neuves',r.returncode,(r.stdout[-1500:]+r.stderr[-600:]).strip())      # 29 dec., 21 h : les lieux glissent, tout ce qui est route ou rail entre eux est refait (voies/NOTE.md)
if r.returncode:sys.exit('RATÉ serre')
r=subprocess.run([sys.executable,Q+'routes/pose.py',P],capture_output=True,text=True,env={**os.environ,'PLACES':Q+'voies/places.json'});print('== marquages',r.returncode,(r.stdout[-300:]+r.stderr[-600:]).strip())
if r.returncode:sys.exit('RATÉ marquages')
r=subprocess.run([PYB,Q+'voies/apres_objets.py',P,D],capture_output=True,text=True,env={**os.environ,'OUI':'1'});print('== objets hors des routes',r.returncode,(r.stdout[-1200:]+r.stderr[-600:]).strip())      # NOTE_OBJETS.md
if r.returncode:sys.exit('RATÉ objets')
if os.environ.get('REMPLIT'):      # V3.4 (map3/PLAN_REMPLISSAGE.md) : modeles neufs, puis chaque equipe
    for nom,cmd in(('gratte-ciel',[PYB,Q+'remplit/geantes/brancher.py',P,D]),('modeles neufs',[sys.executable,Q+'remplit/modeles/ajoute.py',P,D]),('modeles des reperes',[sys.executable,Q+'remplit/idees/ajoute.py',P,D]),('modeles de la nuit',[sys.executable,Q+'remplit/modeles2/ajoute.py',P,D]),('epaves et ruines',[sys.executable,Q+'remplit/chantiers/kit/ajoute.py',P,D]),('panneaux des rues',[sys.executable,Q+'remplit/rues/kit/ajoute.py',P,D]),('metro',[sys.executable,Q+'remplit/metro/kit/ajoute.py',P,D]),('kit rues3',[PYB,Q+'remplit/rues3/kit/ajoute.py',P,D]),('kit geantes3',[PYB,Q+'remplit/geantes3/kit/ajoute.py',P,D]),('kit gares4',[PYB,Q+'remplit/gares4/kit/ajoute.py',P,D]),('kit secrets4',[sys.executable,Q+'remplit/secrets4/kit/ajoute.py',P,D]),('remplissage',[PYB,Q+'remplit/pose.py',P,D]),('vehicules',[PYB,Q+'nuit/vehicules/place.py',P,D]),('collisions',[PYB,Q+'nuit/collisions/oter.py',P,D]),('images et faces',['bash',Q+'remplit/dessin4/pose_dessin.sh',P,D]),('pieces floues',['bash',Q+'remplit/flou5/pose_flou.sh',P,D]),('objets nets de pres',['bash',Q+'remplit/flou6/pose_flou6.sh',P,D]),('camions et conteneurs nets',['bash',Q+'remplit/flou7/pose_flou7.sh',P,D]),('murs fantomes',[sys.executable,Q+'remplit/chasse4/reseau.py',P]),('chemins',[PYB,Q+'nuit/chemins/chemins.py',P,D]),('bouches du metro',[PYB,Q+'remplit/metro/ouvre_bouches.py',P,D]),('chasse',[PYB,Q+'nuit/chasse/chasse.py',P,D])):
        r=subprocess.run(cmd,capture_output=True,text=True);print('==',nom,r.returncode,(r.stdout[-1500:]+r.stderr[-700:]).strip(),round(time.time()-T0),'s')
        if r.returncode:sys.exit('RATÉ '+nom)
AV=lis(D+'m2_placements.json')      # donnees3 repart de m2_jeu : fils electriques et tyroliennes des equipes seraient perdus
if os.environ.get('REMPLIT'):
    import shutil
    for n in('plan.json','masque.npz'): shutil.copy(Q+'remplit/foret/'+n,Q+'remplit/foret/bon/'+n)
V={**os.environ,'CZ_PRET':P,'CZ_DATA':D}
r=subprocess.run([sys.executable,Q+'beton/essai/donnees/donnees3.py'],capture_output=True,text=True,env=V,cwd=Q+'beton/essai/donnees');print('== données',r.returncode,(r.stdout[-400:]+r.stderr[-900:]).strip(),round(time.time()-T0),'s')
if r.returncode:sys.exit('RATÉ données')
r=subprocess.run([sys.executable,F+'repare_mat.py'],capture_output=True,text=True);print('== matieres',r.returncode,(r.stdout[-200:]+r.stderr[-400:]).strip())
if r.returncode:sys.exit('RATÉ matieres')
p=lis(D+'m2_placements.json');sh=p.get('shops') or sh;et=p['inst'].get('shop_etal',et)
subprocess.run([sys.executable,Q+'duel/donnees/applique.py',D],check=True,stdout=subprocess.DEVNULL);p=lis(D+'m2_placements.json');p['shops']=sh;p['fils']=AV.get('fils',[]);p['stations']=AV.get('stations',[]);p['tyroliennes']+=[t for t in AV['tyroliennes'] if t['n'] not in{q['n'] for q in p['tyroliennes']}];print('fils',len(p['fils']),'tyroliennes',len(p['tyroliennes']))
if et is not None:p['inst']['shop_etal']=et
ecris(D+'m2_placements.json',p)
r=subprocess.run([PYB,F+'perce_portes.py',P,'--ecrit'],capture_output=True,text=True);print('== portes',r.returncode,(r.stdout[-1500:]+r.stderr[-600:]).strip())
if r.returncode: sys.exit('RATE portes')
r=subprocess.run([sys.executable,Q+'reduit/applique.py',P,D],capture_output=True,text=True);print('== map reduite',r.returncode,(r.stdout[-900:]+r.stderr[-600:]).strip())
if r.returncode: sys.exit('RATE map reduite')
r=subprocess.run([PYB,F+'coffres_fixes.py',P,D],capture_output=True,text=True);print('== coffres a la main',r.returncode,(r.stdout[-1800:]+r.stderr[-600:]).strip())
if r.returncode:sys.exit('RATÉ coffres')
for f in glob.glob(Q+'butin3/part_*.json'): os.remove(f)
for part in [subprocess.Popen([PYB,Q+'butin3/butin3.py',P,D,'%d/3'%i]) for i in range(3)]:      # les caisses et les armes, batiment par batiment (apres celles posees a la main, qu'il compte)
    if part.wait(): sys.exit('RATÉ butin')
r=subprocess.run([PYB,Q+'butin3/butin3.py',P,D],capture_output=True,text=True);print('== butin',r.returncode,(r.stdout[-1500:]+r.stderr[-600:]).strip())
if r.returncode:sys.exit('RATÉ butin')
r=subprocess.run([PYB,Q+'nuit/chasse/butin_route.py',P,D],capture_output=True,text=True);print('== butin hors du bitume',r.returncode,(r.stdout[-600:]+r.stderr[-600:]).strip())
if r.returncode:sys.exit('RATÉ butin route')
r=subprocess.run([PYB,Q+'remplit/murs6/butin_clos.py',P,D],capture_output=True,text=True);print('== butin clos',r.returncode,(r.stdout[-600:]+r.stderr[-600:]).strip())
if r.returncode:sys.exit('RATÉ butin clos')
subprocess.run([sys.executable,Q+'remplit/secrets4/code_places.py',os.environ.get('CZ_DEPOT','/home/user/gabrielceppi1-blip.github.io')+'/jeu/battle-royale/code/quetes_places.js'],check=True)      # les places des secrets
c=lis(D+'m2_carte.json');c['horizon']=0;ecris(D+'m2_carte.json',c)
ph={n:Q+'herbe3/donnees/photos/'+n for n in('nat_sol0.webp','nat_rel0.webp','nat_sol5.webp','nat_rel5.webp')};ph.update({n.split('/')[-1]:n for n in glob.glob(Q+'arbres3/donnees/photos/arb3_*.webp')});ph['m2_monts.bin.gz']=F+'monts/m2_monts.bin.gz';ph.update({n.split('/')[-1]:n for n in glob.glob(P+'sol_bitume_*.webp')+glob.glob(P+'rt_marques_*.webp')})   # images demandees par le programme seulement (bitume30.js)
o=[[n,f,os.path.getsize(f)] for n,f,_ in lis(D+'fichiers.json') if n not in ph]+[[n,f,os.path.getsize(f)] for n,f in ph.items()]
hors=[f for _,f,_ in o if not f.startswith((D,P,Q+'herbe3/',Q+'arbres3/',F+'monts/'))];av=lis(F+'avant_lieux/fichiers.json');N={x[0] for x in o}
ecris(F+'fichiers.json',o);open(F+'lieux_poses.txt','w').write(' '.join(sys.argv[1:])+'\n')
print(len(o),'fichiers',round(sum(x[2] for x in o)/1e6,1),'Mo ; avant',len(av),'; perdus',[x[0] for x in av if x[0] not in N],'; neufs',[x[0] for x in o if x[0] not in {y[0] for y in av}][:40],'; ailleurs',hors[:6],'; shops',len(sh),'duel',p.get('duel'))
