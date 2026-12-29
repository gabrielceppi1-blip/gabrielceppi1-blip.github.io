"""data_vt.py : essai/pret + essai/data -> fichiers du lien, comme final/prend_terrain.py mais sur ma copie"""
import json,os,subprocess,sys,glob
Q='/tmp/claude-0/s/676820219990/scratchpad/equipes/';E=Q+'vertige/essai/';D=E+'data/';P=E+'pret/';lis=lambda f:json.load(open(f));ecris=lambda f,o:json.dump(o,open(f,'w'),ensure_ascii=False,separators=(',',':'))
r=subprocess.run([sys.executable,Q+'terrain3/donnees/donnees3.py'],env={**os.environ,'CZ_PRET':P,'CZ_DATA':D},capture_output=True,text=True);print(r.stdout[-300:],r.stderr[-900:]);r.check_returncode()
avant=lis(D+'m2_placements.json');sh,et=avant['shops'],avant['inst'].get('shop_etal');subprocess.run([sys.executable,Q+'duel/donnees/applique.py',D],check=True,stdout=subprocess.DEVNULL);p=lis(D+'m2_placements.json');p['shops']=sh
if et is not None:p['inst']['shop_etal']=et
ecris(D+'m2_placements.json',p);c=lis(D+'m2_carte.json');c['horizon']=0;ecris(D+'m2_carte.json',c);o=[]
ph={n:Q+'herbe3/donnees/photos/'+n for n in('nat_sol0.webp','nat_rel0.webp','nat_sol5.webp','nat_rel5.webp')};ph.update({n.split('/')[-1]:n for n in glob.glob(Q+'arbres3/donnees/photos/arb3_*.webp')});ph['m2_monts.bin.gz']=Q+'final/monts/m2_monts.bin.gz'
for n,f,_ in lis(D+'fichiers.json'):
    if n not in ph: o.append([n,f.replace(Q+'terrain3/data/',D).replace(Q+'terrain3/pret/',P),0])
o+=[[n,f,0] for n,f in ph.items()]
for e in o:e[2]=os.path.getsize(e[1])
ecris(E+'fichiers.json',o);print(len(o),'fichiers',round(sum(x[2] for x in o)/1e6,1),'Mo',[e[1] for e in o if '/essai/' not in e[1]][:3])
