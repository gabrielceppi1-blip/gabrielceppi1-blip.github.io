"""prend_terrain.py : copie les donnees du terrain (terrain3), pose le duel au large sans toucher aux 9 shops, enleve les montagnes provisoires de l'equipe partie (celles de l'equipe ciel suffisent), et ecrit fichiers.json pour publier.py."""
import json,shutil,subprocess,sys,os
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';F=Q+'final/';D=F+'data3/';P=F+'pret3/'
for a,b in((Q+'terrain3/data',D),(Q+'terrain3/pret',P)):
    if os.path.isdir(b):shutil.rmtree(b)
    shutil.copytree(a,b)
lis=lambda f:json.load(open(f))
def ecris(f,o):json.dump(o,open(f,'w'),ensure_ascii=False,separators=(',',':'))
avant=lis(D+'m2_placements.json');sh,et=avant['shops'],avant['inst'].get('shop_etal')
subprocess.run([sys.executable,Q+'duel/donnees/applique.py',D],check=True)
p=lis(D+'m2_placements.json');p['shops']=sh
if et is not None:p['inst']['shop_etal']=et
ecris(D+'m2_placements.json',p)
c=lis(D+'m2_carte.json');c['horizon']=0;ecris(D+'m2_carte.json',c)
L=lis(D+'fichiers.json');o=[];ph={n:Q+'herbe3/donnees/photos/'+n for n in('nat_sol0.webp','nat_rel0.webp','nat_sol5.webp','nat_rel5.webp')}
import glob;ph.update({n.split('/')[-1]:n for n in glob.glob(Q+'arbres3/donnees/photos/arb3_*.webp')})
for n,f,_ in L:
    f=f.replace(Q+'terrain3/data/',D).replace(Q+'terrain3/pret/',P)
    if n not in ph:o.append([n,f,os.path.getsize(f)])
for n,f in ph.items():o.append([n,f,os.path.getsize(f)])
f=F+'monts/m2_monts.bin.gz';subprocess.run(['node',F+'jeu/outils/cuit_monts.cjs',P,F+'jeu/graphismes/code/monts3.js',f],check=True,env={**os.environ,'NODE_PATH':'/opt/node-tools/node_modules'},stdout=subprocess.DEVNULL);o.append(['m2_monts.bin.gz',f,os.path.getsize(f)])
ecris(F+'fichiers.json',o);print(len(o),'fichiers',round(sum(x[2] for x in o)/1e6,1),'Mo ; shops',sh[:2],'duel',p['duel'])
