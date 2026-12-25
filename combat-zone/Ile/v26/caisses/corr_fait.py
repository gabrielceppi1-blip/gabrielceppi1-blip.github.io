"""python3 corr_fait.py [base] : writes corr.json and checks every old text: once in the base (the assembled V2.6 by default), and against the texts of the other teams."""
import json,os,sys
S='/tmp/claude-0/s/676820219990/scratchpad/';F=(sys.argv[1].rstrip('/')+'/') if len(sys.argv)>1 else S+'v26/Final26/';C=[];add=lambda f,a,b:C.append([f,a,b])
# ===== A. no more vests, no more bag levels: everybody carries the most from the first second
f='regles.js'
add(f,"dead:0,sac:1,mines:0,tourelles:0,tag:null,duel:null","dead:0,mines:0,tourelles:0,tag:null,duel:null")
add(f,"capP=()=>free()?5:[0,3,5,8][G.sac],capK=()=>free()?3:[0,2,3,5][G.sac],capB=k=>free()?Math.round(CAP[k]*(1+.3*lvl('z_poches'))):Math.round(CAP[k]*[0,.6,1,1.5][G.sac]);","capP=()=>free()?5:8,capK=()=>free()?3:5,capB=k=>free()?Math.round(CAP[k]*(1+.3*lvl('z_poches'))):Math.round(CAP[k]*1.5);")
add(f,"const contient=()=>{const k=ARMS[held()?.a??0].cal;return`${capP()} plaques, ${capK()} soins, ${capB(k)} ${k==='12'?'cartouches':'balles'}`};\n","")
add(f,"speciality({...c,sac:()=>contient(),G,","speciality({...c,G,")
add(f,"const wear=(k,b=.28)=>({k,lv:Math.random()<b?3:2,n:1}),plus=()=>{","const plus=()=>{")
add(f,"if(r<.74)return plus();if(r<.77)return wear('sac');","if(r<.74)return plus();if(r<.77)return{k:'plaque',n:1};")
add(f,"else if(i.k==='sac'){const o=G.sac;if(i.lv<=o)continue;G.sac=i.lv;say('SAC NIVEAU '+i.lv+' : place pour '+contient(),3.2);if(o>1)drop({k:i.k,lv:o,n:1},i.x,i.y,i.z)}else if(i.k==='plaque')","else if(i.k==='plaque')")
add(f,"...free()?[{k:'plaque',n:1}]:[{k:'sac',lv:3,n:1},{k:'plaque',n:1},{k:'plaque',n:1}],","{k:'plaque',n:1},{k:'plaque',n:1},{k:'plaque',n:1},")
add(f,"gilet:['Protection complète','Tes 3 plaques mises d’un coup, et ton sac rempli de plaques de rechange.'","pleines:['Plaques pleines','Tes 3 plaques mises d’un coup, et toutes tes plaques de rechange.'")
add(f,"if(k==='gilet'&&G.armor>=150&&G.plates>=capP())return'Ta protection est déjà complète.';","if(k==='pleines'&&G.armor>=150&&G.plates>=capP())return'Tes plaques sont déjà pleines.';")
add(f,"const EQ=['munitions','plaque','gilet',","const EQ=['munitions','plaque','pleines',")
add(f,"else if(k==='gilet'){G.armor=150;","else if(k==='pleines'){G.armor=150;")
add(f,"G.dead=0;G.hp=100;G.sac=1;G.armor=50;","G.dead=0;G.hp=100;G.armor=50;")
add(f,"{on:true,pied:0,degats:0,fin:null,sac:1,mines:0,","{on:true,pied:0,degats:0,fin:null,mines:0,")
add('defis.js',"largage:3,gilet:3,relever:3,","largage:3,pleines:3,relever:3,")
add('specialites.js',"\n const v=[c.sac(),G.sac,on].join();if(v!==lvl){lvl=v;const C=['','#8d989e','#3f86d8','#e2a53a'];$('niveaux').className=on?'on':'';$('niveaux').innerHTML=`<span style=\"--r:${C[G.sac]}\">SAC ${G.sac}${phone?'':' : place pour '+c.sac()}</span>`}}","}")
add('boutique.js',"Brodé sur le gilet de ton soldat, et affiché","Brodé sur la tenue de ton soldat, et affiché")
add('pages.js',"p('Brodé sur ton gilet, et à côté de ton nom')","p('Brodé sur ta tenue, et à côté de ton nom')")
f='loot.js'
add(f,"import {gear} from './equipement.js';\n","")
add(f,"{const q=gear();for(const k in q){FAR[k]=q[k].map(({g,m})=>{const o=new T.InstancedMesh(g,m,MAX);o.count=0;o.frustumCulled=false;scene.add(o);return{o}})}}\n","")
add(f,"soin:.42,argent:.42,sac:.62},","soin:.42,argent:.42},")
add(f,"soin:1.15,argent:1.9,sac:1.05},","soin:1.15,argent:1.9},")
add(f,"i.k==='arme'?TINT[i.lv]:i.k==='sac'?[0xd8d4c6,0xd8d4c6,0x4f8fd6,0xe2a53a][i.lv]:HUE[i.k]","i.k==='arme'?TINT[i.lv]:HUE[i.k]")
add(f,"else if(!w&&i.k!=='plaque'&&i.k!=='sac')","else if(!w&&i.k!=='plaque')")
# ===== B. the chests: always at the same places, against the walls; what they hold is drawn anew each time
f='coffres.js'
add(f,"import {v3} from './monde.js';","import {v3} from './monde.js';import {emplacements,absent} from './coffres_places.js';")
add(f,"MAX=20,SIZE=.78;","MAX=20,SIZE=.70;/* a tenth smaller than before: it fits between two pieces of furniture */")
add(f,"""const probe={start:v3(),end:v3(),radius:.40};const fitsHere=(cap,x,y,z)=>{cap.radius=.40;cap.start.set(x,y+.47,z);cap.end.set(x,y+.95,z);return!W.touch(cap)};
/** New places for each match. L: [x, y, z, better]. */
function fill(S,n,cap){all.length=0;for(const L of S){const o=L.slice();while(all.length<n&&o.length){const[x,y,z,b]=o.splice(Math.random()*o.length|0,1)[0],g=W.under(x,y+.6,z,1.6);if(g<y-.5||g<-.5||all.some(c=>(c.x-x)**2+(c.z-z)**2<64&&Math.abs(c.y-g)<5)||!fitsHere(cap,x,g+.02,z))continue;all.push({x,y:g,z,b,r:Math.round(Math.random()*4)*Math.PI/2+(Math.random()-.5)*.5,o:0,open:false})}}}
const near=(p,y)=>{let b=null,d=1.75;for(const c of all)if(!c.open&&Math.abs(c.y-y)<(c.y<-1.2?2.2:1.2)){const e=Math.hypot(c.x-p.x,c.z-p.z);if(e<d){d=e;b=c}}""",
"""const fitsHere=(cap,x,y,z)=>{cap.radius=.26;cap.start.set(x,y+.30,z);cap.end.set(x,y+.62,z);return!W.touch(cap)};
/** The same places at each match, their back against a wall (coffres_places.js); in some houses one of them is missing this time. */
let lieux=null,pour=null;function fill(cap){if(pour!==W.PL.inst){pour=W.PL.inst;lieux=[];for(const g of emplacements(W.PL.inst,W.A)){const P=[];for(const[x,y,z,r,b]of g.L){if(P.length>=g.n)break;if(P.some(c=>Math.hypot(c.x-x,c.z-z)<3&&Math.abs(c.y-y)<2))continue;const h=W.under(x,y+.6,z,1.6);if(h<y-.25||h>y+.3||h<-.5||!fitsHere(cap,x,h,z))continue;P.push({x,y:Math.round(h*100)/100,z,b,r})}if(P.length)lieux.push(P)}}
 all.length=0;for(const P of lieux){const k=absent(P.length);P.forEach((c,i)=>{if(i!==k)all.push({...c,o:0,open:false})})}}
/** Only from the side of the room: never through the wall it leans on. */
const A0=v3(),A1=v3(),devant=(c,p,y)=>{if(c.y<-1.2)return true;const u=Math.sin(c.r),w=Math.cos(c.r);if((p.x-c.x)*u+(p.z-c.z)*w<-.15)return false;return W.sight(A0.set(c.x+u*.2,c.y+.9,c.z+w*.2),A1.set(p.x,y+1.2,p.z))};
const near=(p,y)=>{let b=null,d=1.75;for(const c of all)if(!c.open&&Math.abs(c.y-y)<(c.y<-1.2?2.2:1.2)){const e=Math.hypot(c.x-p.x,c.z-p.z);if(e<d&&devant(c,p,y)){d=e;b=c}}""")
# what is golden is not told from outside: one opens to know
add(f,"floor=Math.abs(c.y-e.y+1.5)>2.1,or=golden?.(c);","floor=Math.abs(c.y-e.y+1.5)>2.1,or=false;")
add(f,"function draw(dt,golden=()=>false){","function draw(dt){")
add(f,"makeScale(fade*(golden(c)?1.35:1),golden(c)?1.7:1,fade*(golden(c)?1.35:1))","makeScale(fade,1,fade)")
# the lid stands up on the back edge of the box instead of going into the wall behind
add(f,"X.makeRotationX(-1.92*t).setPosition(0,.665,-.44);","X.makeRotationX(-1.5*t).setPosition(0,.665,-.44+.225*Math.sin(1.5*t));")
f='regles.js'
add(f,"import {presents} from './butinz.js';","import {presents} from './butinz.js';import {dores} from './coffres_places.js';")
t=open(F+f,encoding='utf8').read();i=t.index("function scatter(){G.items.length=0;const BEST=[],HIGH=[];");j=t.index("const TOWN=95,dice=q=>");k=t.index("/** Good things on the flat cars")
vieux=t[i:j];a=vieux.index("const a=m[3]*Math.PI/180,co=Math.cos(a),s=Math.sin(a);for(const q of L)if(!top&&!q[3])BEST");b=vieux.index("for(let n=0;n<HOW[k]&&L.length;n++)");c=vieux.index("CH.start();")
neuf=vieux[:a].replace("const BEST=[],HIGH=[];","")+"const a=m[3]*Math.PI/180,co=Math.cos(a),s=Math.sin(a);"+vieux[b:c]+"CH.start();CH.fill(c.body.clone());if(!W.here)coffresDuFond(CH,W)}\n"
add(f,vieux[:a+len("const a=m[3]*Math.PI/180,co=Math.cos(a),s=Math.sin(a);")],neuf[:neuf.index("const a=m[3]*Math.PI/180")+len("const a=m[3]*Math.PI/180,co=Math.cos(a),s=Math.sin(a);")])
add(f,vieux[a+len("const a=m[3]*Math.PI/180,co=Math.cos(a),s=Math.sin(a);"):b]+"for(let n=0;n<HOW[k]&&L.length;n++)","for(let n=0;n<HOW[k]&&L.length;n++)")
add(f,vieux[c:]+t[j:k],"CH.start();CH.fill(c.body.clone());if(!W.here)coffresDuFond(CH,W)}\n/** Two or three chests of each town or great place hold a golden weapon, others at each match, nothing tells which (coffres_places.js: every computer finds the same). */\nfunction gilt(q){if(q.or===undefined){const S=dores(CH.all,W.PL.noms??W.PL.shops.map(s=>['',s[0],s[1]]));for(const o of CH.all)o.or=S.has(o)}return q.or}\n")
add(f,"const pay=(n,t)=>{","/** A golden weapon is far better than the others: it hits half as hard again and fires faster (Battle Royale only). */\nconst vite=a=>G.on&&!G.survie&&!G.arene&&(a.lv??0)>=4?1.18:1;\nconst pay=(n,t)=>{")
add(f,"[1,1.08,1.16,1.26,1.38][Math.min(4,lv??0)]","[1,1.08,1.16,1.26,1.5][Math.min(4,lv??0)]")
add(f,"releve,power2,mine,","releve,power2,vite,mine,")
add('jeu.js',"*(BR.wp('w_cadence')?1.15:1);wait-=dt*qk;","*(BR.wp('w_cadence')?1.15:1)*BR.vite(arm);wait-=dt*qk;")
# what is inside: a weapon and its bullets, always; the rest by chance. One chest out of sixty-six is golden by itself
add(f,"const g=gilt(q)?gun(2,.3,4):gun(q.b>1?2:1,q.b>1?.75:q.b?.3:.14);const n=50+50*(Math.random()*3|0),L=[{k:'argent',n},{k:'munitions',cal:ARMS[g.a].cal},g,{k:'plaque',n:1},{k:'argent',n:n+50}];if(Math.random()<.45)L.splice(1,0,{k:'soin',n:1});if(!G.arene){const r=Math.random();if(r<.24)L.push(plus());else if(r<.48)L.push(wear('sac'))}if(Math.random()<.25)L.push(gun(0));",
"const g=arme(q),m=()=>({k:'argent',n:50+50*(Math.random()*4|0)}),L=[m(),{k:'munitions',cal:ARMS[g.a].cal},g];if(Math.random()<.45)L.splice(1,0,{k:'soin',n:1});for(const s of[.75,.35])if(Math.random()<s)L.push({k:'plaque',n:1});if(Math.random()<.6)L.push(m());if(Math.random()<.24)L.push(plus());if(Math.random()<.25)L.push(gun(0));")
add(f,"function inChest(q,p){q.open=true;q.h=Math.round((Math.atan2(p.x-q.x,p.z-q.z)-q.r)/(Math.PI/2))*Math.PI/2;","const LEG=.015,arme=q=>gun(q.b>1?2:1,q.b>1?.75:q.b?.3:.14,gilt(q)||Math.random()<LEG?4:undefined);\nfunction inChest(q){q.open=true;q.h=0;")
add(f,"/** The lid turns towards the one who opens; one weapon with its attachments, its bullets, plates and three packs of notes. */","/** What one finds inside. */")
add(f,"/** Far from the player nobody sees it: the chest is simply emptied. */\n far(h,a){const q=h&&CH.all.find(q=>!q.open&&h.in?.(q.x,q.z));if(!q)return false;q.open=true;q.o=1;q.g=9;c.net?.chest(q,true);const g=gun(1);","/** Far from the player nobody sees it: the chest is simply emptied. */\n far(h,a){const q=h&&CH.all.find(q=>!q.open&&h.in?.(q.x,q.z));if(!q||(a.fouilles=(a.fouilles??0)+1)>3)return false;/* three each at the most: some are left for the player */q.open=true;q.o=1;q.g=9;c.net?.chest(q,true);const g=arme(q);")
# what flies out never lands behind a wall
add(f,"X=x+dx/l*q-dz/l*s,Z=z+dz/l*q+dx/l*s;drop(o,X,","X0=x+dx/l*q-dz/l*s,Z0=z+dz/l*q+dx/l*s;let k=1;while(k>.3&&!W.sight(from,v3(x+(X0-x)*k,y+.5,z+(Z0-z)*k)))k-=.2;const X=x+(X0-x)*k,Z=z+(Z0-z)*k;drop(o,X,")
# the bots stand in front of it, on the side of the room
add('ia.js',"for(const[u,v]of[[0,1],[1,0],[0,-1],[-1,0],[.7,.7],[-.7,.7],[.7,-.7],[-.7,-.7]]){const i=ST.near(A,best.x+u*1.05,best.y,best.z+v*1.05,.55);","for(const g of[0,.6,-.6,1.2,-1.2]){const i=ST.near(A,best.x+Math.sin(best.r+g)*1.0,best.y,best.z+Math.cos(best.r+g)*1.0,.5);")
json.dump(C,open(S+'v26/caisses/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);mal=0;T={}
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
