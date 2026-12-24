"""python3 fais_corr.py : builds corr.json, checked against Base, alone, before and after what corps hands in."""
import json,os
D=os.path.dirname(os.path.abspath(__file__)); V=D+'/../'; B=V+'Base/'
L=[
# ---------- perso.js: her body, in a pair of files of its own ----------
('perso.js',"import {vif,atelier} from './eclats.js';","import {vif,atelier} from './eclats.js';\nimport {FEMMES,corpsFemmes} from './femme.js';"),
('perso.js',"chien:[15],colosse:","...Object.fromEntries(FEMMES.map(n=>[n,[6,16.5,46]])),chien:[15],colosse:"),
('perso.js',"const D=json('perso.json'),bin=bytes('perso.bin'),","const D=json('perso.json'),bin0=bytes('perso.bin'),"),
('perso.js',"function body(r){const g=new T.BufferGeometry,","function body(r){const bin=r.bin??bin0,g=new T.BufferGeometry,"),
('perso.js',"for(const n in D.gens)if(!only||","Object.assign(D.gens,corpsFemmes(json,bytes));\nfor(const n in D.gens)if(!only||"),
# ---------- heros.js: the woman of the menus ----------
('heros.js',"const POCHE={soldat:","const POCHE={...Object.fromEntries(['femme','banquise','eclipse'].map(n=>[n,[-.060,1.262,.026]])),soldat:"),
('heros.js',"t&&m===S.m[0]?1:0","t&&m===S.m[B?.d.base==='femme'?1:0]?1:0"),
('heros.js',"m.bind(new T.Skeleton(bones,inv),new T.Matrix4);o.add(m);return m})","/* the woman: nothing of metal on her, holes in the picture of her hair */if(b.d.base==='femme'){m.material.metalness=0;if(i)m.material.alphaTest=.4}m.bind(new T.Skeleton(bones,inv),new T.Matrix4);o.add(m);return m})"),
('heros.js',"if(old)drop(cur);cur=w.g;B=b}","if(old)drop(cur);cur=w.g;B=b;/* her sleeve is thinner: so is the strap of the watch (corps: BM) */if(typeof BM!=='undefined'&&b.d.base==='femme')BM.nid.matrix.scale(new T.Vector3(.79,.79,.79))}"),
# ---------- vue3.js: the player seen from behind ----------
('vue3.js',"function repos(k,A,h){","for(const n of FEMMES)CHEZ[n]=[0,1.136];\nfunction repos(k,A,h){"),
('vue3.js',"import {TEINTES,motif,vide as blanc} from './heros.js';","import {TEINTES,motif,vide as blanc} from './heros.js';\nimport {FEMMES} from './femme.js';"),
# ---------- the outfits ----------
('menu.js',"import {persos,euro,EUROS,nomBeau,champClan} from './persos.js';","import {persos,euro,EUROS,nomBeau,champClan} from './persos.js';\nimport './femmes.js';"),
('vitrine.js',"people(S,phone,W,['soldat2','raid'])","people(S,phone,W,['soldat2','raid','femme'])"),
('vitrine.js',"[5.7,-18.5,1.2,'repos','soldat2']","[5.7,-18.5,1.2,'repos','femme']"),
('compte.js',"tenues:['ombre','sable','raid']","tenues:['ombre','sable','raid','louve']"),
# ---------- the bots: about one out of three; on small maps the women of our side are in black (Éclipse) as our men are, the enemies in green (Louve) as theirs ----------
('ia.js',"add(pick(['soldat','soldat2','raid','soldat','soldat2']),","add(pick(['soldat','soldat2','raid','soldat','femme','femme']),"),
('modes.js',"kind:mode==='melee'?pick(['soldat','soldat2','raid']):t?'raid':","kind:i%3===1?t?'femme':'eclipse':mode==='melee'?pick(['soldat','soldat2','raid']):t?'raid':"),
('modes.js',"kind:p?.kind??(r.team?'raid':pick(['soldat','soldat2']))","kind:p?.kind??(Math.random()<.33?r.team?'femme':'eclipse':r.team?'raid':pick(['soldat','soldat2']))"),
('modes_plus.js',"kind:t?'raid':pick(['soldat','soldat2'])","kind:Math.random()<.33?t?'femme':'eclipse':t?'raid':pick(['soldat','soldat2'])"),
('modes_plus.js',"kind:pick(['soldat','soldat2','raid']),tint:[s,s*.98","kind:i%3===1?'femme':pick(['soldat','soldat2','raid']),tint:[s,s*.98"),
# ---------- thanks ----------
('credits.js',"« Laz 695 » : Alt<br>","« Laz 695 » : Alt<br>« Angelica » : DarkNik (NikZava284)<br>« Military Character Kit Textured » : britdawgmasterfunk<br>« Ponytail Hair for Character » : Marc Sawyer<br>"),
]
def essaie(*L_):
    T={}
    lis=lambda f:T.setdefault(f,open(B+f,encoding='utf8').read() if os.path.exists(B+f) else open(V+'corps/neuf/'+f,encoding='utf8').read())
    for M in L_:
        for f,o,n in M: t=lis(f); k=t.count(o); assert k==1,(f,k,o[:100]); T[f]=t.replace(o,n)
C=json.load(open(V+'corps/corr.json')); essaie(L); essaie(C,L); essaie(L,C)
json.dump([list(x) for x in L],open(D+'/corr.json.x','w',encoding='utf8'),ensure_ascii=False,indent=0); os.replace(D+'/corr.json.x',D+'/corr.json'); print(len(L),'corrections')
