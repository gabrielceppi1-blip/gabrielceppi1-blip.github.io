# Writes corr.json and checks that every old text is found exactly once in the base.
import json,sys
B='/tmp/claude-0/s/676820219990/scratchpad/v25/Final25/';ICI='/tmp/claude-0/s/676820219990/scratchpad/v26/valbrune/'
C=[
['cartes.js',"const K=CARTES.find(k=>k.id===id);DOORS","const K=refait(CARTES.find(k=>k.id===id));DOORS"],
['cartes.js',"read(PLUS[id].o.replace(/\\n/g,''))","read(decorRefait(id,PLUS[id].o.replace(/\\n/g,'')))"],
['cartes.js',"import VILLE from './carte_ville.js';","import VILLE from './carte_ville.js';import {refait,decorRefait} from './ville25.js';"],
['monde.js',"import {rue,accroche,objetsDeRue} from './rue.js';","import {rue,accroche,objetsDeRue} from './rue.js';import {rue as rues} from './sols2.js';import {images as peaux2} from './murs2.js';import {planches} from './ville25.js';"],
['monde.js',"m.K.zom&&!m.K.esc&&m.edge;await build(I)","m.K.zom&&!m.K.esc&&m.edge;if(m.K.sols)accroche(m,A,terrain,1e9);await build(I)"],
['monde.js',"if(!m.K.rue){await tarmac(m.routes,m.routes.map(()=>[]),extra);","if(m.K.sols){/* true streets: cobbles, asphalt, kerbs and pavements */const R=await rues({terrain,tex,images:peaux2,phone:false},{voies:m.K.sols.voies,places:m.K.sols.places,sol:'sol_asphalte',solPlace:'sol_paves_place',eau:0,boue:.25,mousse:.45,feuilles:.45,herbe:.3,grilles:22});extra.add(R.groupe);A.rue_sol??={name:'rue_sol',vue:null,parts:{near:[]},col:{n:0}};R.solide.n='rue_sol';nail(R.solide,true);for(const[i,d]of m.dalles.entries())await slab(d,extra,i);planches(m,A,extra,base.kit_planches)}else if(!m.K.rue){await tarmac(m.routes,m.routes.map(()=>[]),extra);"],
['rue.js',"const maisons=(m,A,R=52)=>","export const maisons=(m,A,R=52)=>"],
['air.js',"soleil:[1,.52,.27],force:4.2,lum:2.2,brume:[.100,.113,.155],chaud:[.36,.165,.065],dens:.0098,","soleil:[1,.66,.40],force:4.9,lum:3.2,brume:[.24,.21,.22],chaud:[.42,.22,.10],dens:.0066,"],
['air.js',"teinte:[.40,.385,.48],ciel:.5,mouille:.9,flaques:-.45,rais:.8,plancher:[.060,.062,.085],film:{expo:1.4,","teinte:[.56,.52,.60],ciel:.6,mouille:.6,flaques:-.55,rais:.8,plancher:[.105,.100,.120],film:{expo:1.6,"],
['peaux25.js',"n!=='kit_enseigne'&&","!n.startsWith('kit_enseigne')&&"],
]
for f,a,b in C:
    n=open(B+f,encoding='utf8').read().count(a)
    if n!=1: sys.exit(f'{f}: trouve {n} fois: {a[:60]}')
json.dump(C,open(ICI+'corr.json','w'),ensure_ascii=False,indent=0)
# a copy of the game to look at: code of the base plus ours, data linked
import os,shutil
E=ICI+'essai'
shutil.rmtree(E,ignore_errors=True);shutil.copytree(B,E,symlinks=True)
for f,a,b in C:
    s=open(E+'/'+f,encoding='utf8').read().replace(a,b);os.remove(E+'/'+f);open(E+'/'+f,'w',encoding='utf8').write(s)
for f in os.listdir(ICI+'neuf'): shutil.copy(ICI+'neuf/'+f,E+'/'+f)
print('ok',len(C))
