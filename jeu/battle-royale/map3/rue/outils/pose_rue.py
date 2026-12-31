"""pose_rue.py : copie neuve de la map nue + tous les lieux (la rue d'essai a la place de vertige) -> rue/essai/{pret,data,fichiers.json}. Ne touche pas final/."""
import json,shutil,subprocess,sys,os,glob,time
S='/tmp/claude-0/s/676820219990/scratchpad/';Q=S+'equipes/';F=Q+'final/';E=Q+'rue/essai/';P=E+'pret/';D=E+'data/';PYB=S+'blender/env/bin/python';T0=time.time();lis=lambda f:json.load(open(f));ecris=lambda f,o:json.dump(o,open(f,'w'),ensure_ascii=False,separators=(',',':'))
shutil.rmtree(E,ignore_errors=True);os.makedirs(E);[shutil.copytree(F+'avant_lieux/'+a,E+b) for a,b in(('pret3','pret'),('data3','data'))]
avant=lis(D+'m2_placements.json');sh_=avant['shops'];et=avant['inst'].get('shop_etal');sys.path.insert(0,F);import range_lieux as RL;ecris(P+'m2_carte.json',RL.nettoie_map(lis(P+'m2_carte.json')));os.path.exists(Q+'rue/donnees/avant_vt.npz') and os.remove(Q+'rue/donnees/avant_vt.npz')
for e in open(F+'lieux_poses.txt').read().split():
    d='rue' if e=='vertige' else e;r=subprocess.run([PYB if e in('port','braise','vertige','stade','centrale') else sys.executable,Q+d+'/donnees/pose.py',P,D],capture_output=True,text=True,cwd=Q+d+'/donnees',env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'});print('==',d,r.returncode,(r.stdout[-420:] if d=='rue' else '')+r.stderr[-900 if r.returncode else -1:],round(time.time()-T0),'s',flush=True)
    if r.returncode and d=='rue': sys.exit('RATE')
r=subprocess.run([sys.executable,Q+'beton/essai/donnees/donnees3.py'],capture_output=True,text=True,env={**os.environ,'CZ_PRET':P,'CZ_DATA':D},cwd=Q+'beton/essai/donnees');print('== donnees',r.returncode,(r.stdout[-300:]+r.stderr[-900:]).strip())
if r.returncode: sys.exit('RATE donnees')
p=lis(D+'m2_placements.json');sh_=p.get('shops') or sh_;et=p['inst'].get('shop_etal',et);subprocess.run([sys.executable,Q+'duel/donnees/applique.py',D],check=True,stdout=subprocess.DEVNULL);p=lis(D+'m2_placements.json');p['shops']=sh_
if et is not None:p['inst']['shop_etal']=et
ecris(D+'m2_placements.json',p);c=lis(D+'m2_carte.json');c['horizon']=0;ecris(D+'m2_carte.json',c)
ph={n:Q+'herbe3/donnees/photos/'+n for n in('nat_sol0.webp','nat_rel0.webp','nat_sol5.webp','nat_rel5.webp')};ph.update({n.split('/')[-1]:n for n in glob.glob(Q+'arbres3/donnees/photos/arb3_*.webp')});ph['m2_monts.bin.gz']=F+'monts/m2_monts.bin.gz'
o=[[n,f,os.path.getsize(f)] for n,f,_ in lis(D+'fichiers.json') if n not in ph]+[[n,f,os.path.getsize(f)] for n,f in ph.items()];ecris(E+'fichiers.json',o);print(len(o),'fichiers',round(sum(x[2] for x in o)/1e6,1),'Mo ; ru :',[x[0] for x in o if 'vt_ru' in x[0] or 'entrepot_vt_r' in x[0]])
