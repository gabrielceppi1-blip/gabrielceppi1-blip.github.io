"""suite_pose.py LIEUX… : reprend pose_lieux.py au butin, quand tout est pose et que seul le butin avait plante."""

import json,shutil,subprocess,sys,os,glob,time
DOS={'vertige':'rue29','port':'port29','gare':'gare30','braise':'braise29','temoin':'temoin29','beton':'beton29','stade':'stade29','hopital':'hopital29','place_cm':'place29','fete':'fete29'}   # 28 dec. : la rue d'essai (vrais modeles gratuits) a pris la place de l'ancien centre-ville
S='/tmp/claude-0/s/676820219990/scratchpad/';Q=S+'equipes/';F=Q+'final/';D=F+'etat/data/';P=F+'etat/pret/';PYB=S+'blender/env/bin/python';T0=time.time()
lis=lambda f:json.load(open(f))
def ecris(f,o):json.dump(o,open(f,'w'),ensure_ascii=False,separators=(',',':'))
p=lis(D+'m2_placements.json');sh=p.get('shops') or []
r=subprocess.run([PYB,F+'perce_portes.py',P,'--ecrit'],capture_output=True,text=True);print('== portes',r.returncode,(r.stdout[-1500:]+r.stderr[-600:]).strip())
if r.returncode: sys.exit('RATE portes')
r=subprocess.run([sys.executable,Q+'reduit/applique.py',P,D],capture_output=True,text=True);print('== map reduite',r.returncode,(r.stdout[-900:]+r.stderr[-600:]).strip())
if r.returncode: sys.exit('RATE map reduite')
r=subprocess.run([PYB,F+'butin_lieux.py',P,D],capture_output=True,text=True);print('== butin',r.returncode,(r.stdout[-900:]+r.stderr[-600:]).strip())
if r.returncode:sys.exit('RATÉ butin')
c=lis(D+'m2_carte.json');c['horizon']=0;ecris(D+'m2_carte.json',c)
ph={n:Q+'herbe3/donnees/photos/'+n for n in('nat_sol0.webp','nat_rel0.webp','nat_sol5.webp','nat_rel5.webp')};ph.update({n.split('/')[-1]:n for n in glob.glob(Q+'arbres3/donnees/photos/arb3_*.webp')});ph['m2_monts.bin.gz']=F+'monts/m2_monts.bin.gz'
o=[[n,f,os.path.getsize(f)] for n,f,_ in lis(D+'fichiers.json') if n not in ph]+[[n,f,os.path.getsize(f)] for n,f in ph.items()]
hors=[f for _,f,_ in o if not f.startswith((D,P,Q+'herbe3/',Q+'arbres3/',F+'monts/'))];av=lis(F+'avant_lieux/fichiers.json');N={x[0] for x in o}
ecris(F+'fichiers.json',o);open(F+'lieux_poses.txt','w').write(' '.join(sys.argv[1:])+'\n')
print(len(o),'fichiers',round(sum(x[2] for x in o)/1e6,1),'Mo ; avant',len(av),'; perdus',[x[0] for x in av if x[0] not in N],'; neufs',[x[0] for x in o if x[0] not in {y[0] for y in av}][:40],'; ailleurs',hors[:6],'; shops',len(sh),'duel',p.get('duel'))
