"""python3 monte.py : essai/code = Final26 + neuf + corr.json + the trial ground (corr_sol.py) ; bundles essai/jeu.dev.js ; essai/fichiers.json = the files added to the link for the trial page."""
import json,os,shutil,subprocess,hashlib,sys
S='/tmp/claude-0/s/676820219990/scratchpad/';J=S+'v27/jeu/';sys.path.insert(0,J+'essai');from corr_sol import SOL
D=J+'essai/code/';shutil.rmtree(D,ignore_errors=True);os.makedirs(D)
for f in os.listdir(S+'v26/Final26'):
    if f.endswith(('.js','.json')): shutil.copyfile(S+'v26/Final26/'+f,D+f)
for f in os.listdir(J+'neuf'): shutil.copyfile(J+'neuf/'+f,D+f)
ko=0
for f,a,b in json.load(open(J+'corr.json',encoding='utf8'))+SOL:
    t=open(D+f,encoding='utf8').read()
    if t.count(a)!=1: ko+=1;print('KO',f,t.count(a),a[:80]);continue
    open(D+f,'w',encoding='utf8').write(t.replace(a,b))
if ko: sys.exit(1)
env={**os.environ,'NODE_PATH':S+'view/node_modules:'+S+'net/node_modules'}
r=subprocess.run([S+'web/npm/node_modules/.bin/esbuild',D+'jeu.js','--bundle','--format=iife','--outfile='+J+'essai/jeu.dev.js','--log-level=warning'],env=env)
if r.returncode: sys.exit(1)
# the trial placements: boxes for the models that the link does not have
PL=json.load(open(J+'data/m2_placements.json'));L=json.load(open(S+'v27/carte/pret/m2_loin.json'));A=set()
for f in os.listdir(S+'plus26'):
    if f.endswith('.json') and not f.startswith(('placements','portes','butin')):
        try:
            d=json.load(open(S+'plus26/'+f))
            if isinstance(d,dict) and 'assets' in d: A|=set(d['assets'])
        except Exception: pass
B={};O={};sans=('gare_quais','gare_verriere','porche_village','barrage_malrive')
for n in list(PL['inst']):
    if n in A: continue
    q=L.get(n);w=PL['inst'].pop(n)
    if q and q['sz'][2]>2.2 and n not in sans: B[n]=[round(v,2) for v in q['mn']+q['sz']];O[n]=[m[:5] for m in w]
PL['boites']=B;PL['boites_ou']=O;p=J+'essai/m2_placements.json';json.dump(PL,open(p,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
F=[('m2_placements.json',p),('m2_hauteur.bin',J+'data/m2_hauteur.bin'),('m2_plan.webp',J+'data/m2_plan.webp')];o=[]
for n,p in F:
    if not os.path.exists(p): print('manque',n);p=S+'plus26/carte_2.webp'
    o.append([n,os.path.getsize(p),0,'m2'+hashlib.sha1(open(p,'rb').read()).hexdigest()[:12],0,0,1,p])
json.dump(o,open(J+'essai/fichiers.json','w'));print('ok',len(B),'boites',sum(map(len,O.values())),'poses ;',os.path.getsize(J+'essai/jeu.dev.js')//1000,'Ko')
