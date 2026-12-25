"""essaie.py : writes corr_skins.json (to apply AFTER P2, on the sources of Final25) and tries it on a copy in objets/skins/Essai"""
import json,os,shutil,glob,sys
V='/tmp/claude-0/s/676820219990/scratchpad/v25/';W=V+'objets/skins/';E=[]
def e(f,a,b): E.append([f,a,b])
e('perso.js',"import {corps25,mouvements25} from './corps25.js';","import {corps25,mouvements25} from './corps25.js';\nimport {skins25,GENS25} from './skins25.js';")
e('perso.js',"Object.assign(D.gens,corps25(D,json,bytes));","Object.assign(D.gens,corps25(D,json,bytes));Object.assign(D.gens,skins25(json,bytes,D.gens));")
e('perso.js',"...Object.fromEntries(FEMMES.map(n=>[n,[6,16.5,46]])),chien:","...Object.fromEntries([...FEMMES,...GENS25].map(n=>[n,[6,16.5,46]])),chien:")
e('menu.js',"import './femmes.js';","import './femmes.js';\nimport './tenues25.js';")
e('camos.js','const made={};export const cover=','export const made={};export const cover=')
e('jeu.js','const q=TEINTES[t]?.m;etoffe(','const q=TEINTES[t]?.m??TEINTES[t]?.bras;etoffe(')
shutil.rmtree(W+'Essai',ignore_errors=True);os.makedirs(W+'Essai')
BASE=sys.argv[1] if len(sys.argv)>1 else 'Final25'
for f in glob.glob(V+BASE+'/*.js')+glob.glob(W+'neuf/*.js'): shutil.copyfile(f,W+'Essai/'+os.path.basename(f))
bad=0
for f,a,b in E:
    s=open(W+'Essai/'+f).read();n=s.count(a)
    if n!=1: print('NON',f,n,a[:80]);bad+=1;continue
    open(W+'Essai/'+f,'w').write(s.replace(a,b))
json.dump(E,open(W+'corr_skins.json','w'),indent=1,ensure_ascii=False);print(len(E),'textes,',bad,'faute(s)')
