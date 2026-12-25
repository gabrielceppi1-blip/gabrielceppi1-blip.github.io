# Writes corr.json and checks that every old text is found exactly once in the base.
import json,sys
B='/tmp/claude-0/s/676820219990/scratchpad/v25/Final25/';ICI='/tmp/claude-0/s/676820219990/scratchpad/v26/valbrune/'
C=[
['cartes.js',"const K=CARTES.find(k=>k.id===id);DOORS","const K=refait(CARTES.find(k=>k.id===id));DOORS"],
['cartes.js',"read(PLUS[id].o.replace(/\\n/g,''))","read(decorRefait(id,PLUS[id].o.replace(/\\n/g,'')))"],
['cartes.js',"import VILLE from './carte_ville.js';","import VILLE from './carte_ville.js';import {refait,decorRefait} from './ville25.js';"],
['monde.js',"import {rue,accroche,objetsDeRue} from './rue.js';","import {rue,accroche,objetsDeRue} from './rue.js';import {rue as rues} from './sols2.js';import {images as peaux2} from './murs2.js';import {planches,alleesV,lueursV,fenetres,murettes} from './ville25.js';"],
['monde.js',"m.K.zom&&!m.K.esc&&m.edge;await build(I)","m.K.zom&&!m.K.esc&&m.edge;if(m.K.sols)accroche(m,A,terrain,1e9);await build(I)"],
['monde.js',"if(!m.K.rue){await tarmac(m.routes,m.routes.map(()=>[]),extra);","if(m.K.sols){/* true streets: cobbles, asphalt, kerbs and pavements */const R=await rues({terrain,tex,images:peaux2,phone:false},{voies:m.K.sols.voies,places:m.K.sols.places,sol:'sol_asphalte',solPlace:'sol_paves_place',eau:0,boue:.25,mousse:.45,feuilles:.45,herbe:.3,grilles:22});extra.add(R.groupe);A.rue_sol??={name:'rue_sol',vue:null,parts:{near:[]},col:{n:0}};R.solide.n='rue_sol';nail(R.solide,true);for(const[i,d]of m.dalles.entries())await slab(d,extra,i);planches(m,A,extra,base.kit_planches);await alleesV(m,extra,tex,terrain);lueursV(m,extra,terrain,R.hauteur);fenetres(m,A,extra)}else if(!m.K.rue){await tarmac(m.routes,m.routes.map(()=>[]),extra);"],
['monde.js',"fiche(id,json);objetsDeRue(A,base);","fiche(id,json);objetsDeRue(A,base);murettes(A,base);"],
['vitres.js',"lc=vec3(1.,.60,.27)*mix(.95,1.15,nuit);","lc=vec3(1.,.60,.27)*mix(.95,1.15,nuit)*(1.+1.6*max(0.,nuit-1.));"],
['survie.js',"a.y+h));if(e&&Math.abs(e.y-a.y)<.75&&(!e.w||voisin(a,e)))return e}for(const[p,q]of VOIS)for(const h of[0,.5,-.5]){const e=F.m.get(key(i+p,j+q,a.y+h));if(e&&Math.abs(e.y-a.y)<.75&&voisin(a,e))return e}return null};","a.y+h));if(e&&e.y-a.y<.5&&a.y-e.y<.75&&(!e.w||voisin(a,e)))return e}/* a step more than half a metre above its feet is the side of a staircase, not its way */for(const[p,q]of VOIS)for(const h of[0,.5,-.5]){const e=F.m.get(key(i+p,j+q,a.y+h));if(e&&e.y-a.y<.5&&a.y-e.y<.75&&voisin(a,e))return e}return null};"],
['survie.js',"a.up=t.y>a.y+1.25&&(cell?","/* Valbrune, houses with a floor above: eight seconds under the feet of its prey without finding the stairs, it climbs too */a.dessous=W.here?.K?.etats&&t.y>a.y+1.8&&d<12?(a.dessous??0)+dt:Math.max(0,(a.dessous??0)-dt);a.up=t.y>a.y+1.25&&(a.dessous>8?d<9:cell?"],
['rue.js',"const maisons=(m,A,R=52)=>","export const maisons=(m,A,R=52)=>"],
['air.js',"soleil:[1,.52,.27],force:4.2,lum:2.2,brume:[.100,.113,.155],chaud:[.36,.165,.065],dens:.0098,","soleil:[1,.68,.40],force:6.2,lum:3.5,vitres:1.7,brume:[.33,.265,.235],chaud:[.50,.27,.12],dens:.0058,"],
['air.js',"teinte:[.40,.385,.48],ciel:.5,mouille:.9,flaques:-.45,rais:.8,plancher:[.060,.062,.085],film:{expo:1.4,froid:[-.006,.001,.018],chaud:[1.07,1,.89],ct:.26,pied:.24,sat:1.08}}","teinte:[.88,.69,.59],ciel:.6,mouille:.45,flaques:-.6,rais:.8,plancher:[.145,.126,.112],film:{expo:1.55,froid:[.010,.007,.010],chaud:[1.08,1,.88],ct:.22,pied:.42,sat:1.10}}"],
['nuit.js',"VIE.lampes.value=VU.nuit.value}}","if(p.vitres&&!on)VU.nuit.value=p.vitres;VIE.lampes.value=VU.nuit.value}}"],
['peaux25.js',"n!=='kit_enseigne'&&","!n.startsWith('kit_enseigne')&&"],
]
for f,a,b in C:
    n=open(B+f,encoding='utf8').read().count(a)
    if n!=1: sys.exit(f'{f}: trouve {n} fois: {a[:60]}')
json.dump(C,open(ICI+'corr.json','w'),ensure_ascii=False,indent=0)
# a copy of the game to look at: code of the base plus ours, data linked
import os,shutil
E=ICI+'essai'
B2=os.environ.get('BASE_ESSAI','/tmp/claude-0/s/676820219990/scratchpad/v26/Final26/')
shutil.rmtree(E,ignore_errors=True);shutil.copytree(B2,E,symlinks=True)
for f,a,b in C:
    s=open(E+'/'+f,encoding='utf8').read();k=s.count(a);assert k==1 or b in s,(f,k,a[:50]);s=s.replace(a,b) if k==1 else s;os.remove(E+'/'+f);open(E+'/'+f,'w',encoding='utf8').write(s)
for f in os.listdir(ICI+'neuf'): shutil.copy(ICI+'neuf/'+f,E+'/'+f)
print('ok',len(C))
