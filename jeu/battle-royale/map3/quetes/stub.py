"""stub.py : pour les essais seulement, un monde.js vide (le vrai lit les gros fichiers de la map) avec les memes noms exportes"""
import re,glob,shutil,os
D=os.path.dirname(os.path.abspath(__file__))+'/essai/';A=D+'jeu/sortie/code/';B=D+'code_essai/';shutil.rmtree(B,ignore_errors=True);shutil.copytree(A,B);N=set()
for f in glob.glob(B+'*.js'):
    for m in re.findall(r"import ?\{([^}]*)\} ?from ?'\./monde\.js'",open(f,encoding='utf8').read()): N|={q.split(' as ')[0].strip() for q in m.split(',') if q.strip()}
N-={'v3','json'};open(B+'monde.js','w').write("import * as T from 'three';export const v3=(x=0,y=0,z=0)=>new T.Vector3(x,y,z);const vide=()=>new Proxy(function(){},{get:(t,k)=>k===Symbol.iterator?[][Symbol.iterator].bind([]):k===Symbol.toPrimitive?()=>0:k==='length'?0:vide(),apply:()=>vide(),construct:()=>({})});export const json=()=>vide();"+''.join('export const %s=vide();'%n for n in sorted(N)))
