"""python3 corr_fait.py [base] : writes corr.json and checks every old text: once in the base (the assembled V2.6 by default), and against the texts of the other teams."""
import json,os,sys
S='/tmp/claude-0/s/676820219990/scratchpad/';F=(sys.argv[1].rstrip('/')+'/') if len(sys.argv)>1 else S+'v26/Final26/';C=[];add=lambda f,a,b:C.append([f,a,b])
# ===== C. the rooms tidied: trunks and crates against the walls, one metre to walk (rangement.js)
f='monde.js'
add(f,"import {garnir,soupe} from './dedans.js';","import {garnir,soupe} from './dedans.js';import {meubler,ranger} from './rangement.js';")
add(f,"D:json(n+'.json'),/* read when it is first needed, given back when nobody reads it any more (reserve.js) */get bin(){return brut(n,bytes)}","D:meubler(json(n+'.json')),/* read when it is first needed, given back when nobody reads it any more (reserve.js) */get bin(){return ranger(this.D,brut(n,bytes))}")
add(f,"const m=plan(id,A,json('portes.json'));","const m=rangees(plan(id,A,json('portes.json')));")
add(f,"import {plan} from './cartes.js';","import {plan} from './cartes.js';import {rangees} from './caisses_dehors.js';")
# the places of the chests in the tidied rooms take the place of those of « butin »
add('coffres.js',"from './coffres_places.js';","from './coffres_places2.js';")
add('regles.js',"import {dores} from './coffres_places.js';","import {dores} from './coffres_places2.js';")
json.dump(C,open(S+'v26/caisses/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);mal=0;T={}
for f,a,b in json.load(open(S+'v26/butin/corr.json')):
    t=T.setdefault(f,open(F+f,encoding='utf8').read());T[f]=t if b in t and a not in t else t.replace(a,b,1)
for f,a,b in C:
    t=T.setdefault(f,open(F+f,encoding='utf8').read());k=t.count(a)
    if k!=1:mal+=1;print('TROUVE',k,'FOIS',f,a[:110])
    else:T[f]=t.replace(a,b)
for o in('pose','collisions','beaute','deux_maps','valbrune','armes','ligne13','petites_maps','reseau','fluide','fondu','routes','poignees'):
    if not os.path.exists(S+f'v26/{o}/corr.json'):continue
    for x in json.load(open(S+f'v26/{o}/corr.json',encoding='utf8')):
        for f,a,b in C:
            if f==x[0]:
                t=open(F+f,encoding='utf8').read();p,q=t.find(a),t.find(x[1])
                if p>=0 and q>=0 and p<q+len(x[1]) and q<p+len(a):print('MEME TEXTE',o,f,'|',a[:60],'|',x[1][:60])
os.makedirs(S+'v26/caisses/tmp/js',exist_ok=True)
import subprocess
for f in T:
    r=subprocess.run(['node','--input-type=module','--check'],input=T[f],capture_output=True,text=True)
    if r.returncode:print('SYNTAXE',f,r.stderr[:400])
print(len(C),'corrections,',mal,'mauvaises')
import re
for f,t in T.items():
    for m in re.finditer(r"gilet|'sac'|G\.sac|wear\(|contient\(",t):print('RESTE',f,t[max(0,m.start()-40):m.start()+50].replace('\n',' '))
