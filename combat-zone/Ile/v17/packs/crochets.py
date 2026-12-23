# My edits of the shared files, small and exact. Run by refaire.sh with the folder of the sources.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
ed(R+'camos.js',[
("const rnd=s=>()=>","export const rnd=s=>()=>"),
("function field(n,cells","export function field(n,cells"),
("export function pattern(id,n=512){const C=CAMOS[id],P=","/** Patterns for the cloth only. */\nexport const TISSUS={};\nexport function pattern(id,n=512){const C=CAMOS[id]??TISSUS[id];if(C.f)return C.f(n);const P="),
("if(!id||id==='usine'||","if(!id||id==='usine'||id[0]!=='*'&&!CAMOS[id]||"),
("const made={};const cover=id","const made={};export const cover=id"),
("s.uniforms.camo={value:t};","s.uniforms.camo={value:t};s.uniforms.camoG={value:+G};s.uniforms.camoM={value:+Me};"),
("uniform sampler2D camo;\\n'+s.fragmentShader","uniform sampler2D camo;uniform float camoG,camoM;\\n'+s.fragmentShader"),
("texture2D(camo,q.zy).rgb*w.x","texture2D(camo,vec2(vCn.x>0.?-q.z:q.z,q.y)).rgb*w.x"),# letters read well on both sides
("roughnessFactor=mix(roughnessFactor,${G},.72)","roughnessFactor=mix(roughnessFactor,camoG,.72)"),
("metalnessFactor=mix(metalnessFactor,${Me},.85)","metalnessFactor=mix(metalnessFactor,camoM,.85)"),
("+'camo'+G+Me;","+'camo';/* one shader for all the paintings */"),
])
ed(R+'compte.js',[
("embleme:'chevron',armes:{}","embleme:'chevron',packs:[],montres:['service'],montre:'service',fonds:['base'],fond:'base',armes:{}"),
("for(const k of['camos','tenues','emblemes'])","for(const k of['camos','tenues','emblemes','packs','montres','fonds'])"),
])
ed(R+'heros.js',[
("import {bytes,json,v3} from './monde.js';","import {bytes,json,v3} from './monde.js';\nimport {cover} from './camos.js';"),
("/** Length in seconds of what is not a loop;","""/** The cloth of an outfit can take a pattern (camos.js), the folds stay; the helmet and the straps only take the shade. For each body: how bright its cloth is, how much of its own drawing stays. */
const REF={soldat:[20,.50],soldat2:[10,.22],raid:[8,.42]},vide=(()=>{const t=new T.DataTexture(new Uint8Array([255,255,255,255]),1,1);t.needsUpdate=true;return t})(),motif=(u,w)=>{const q=w?.m,r=REF[w?.g]??REF.soldat;u.mq.value.set(q?.e?1:0,q?.e||1,r[0],q?.v??1);u.mp.value=r[1];u.ms.value=q?.s??.85;u.mot.value=q?.e?cover(q.k):vide};
/** Length in seconds of what is not a loop;"""),
("const u={ton:{value:new T.Color(1,1,1)},vif:{value:1}}","const u={ton:{value:new T.Color(1,1,1)},vif:{value:1},mot:{value:vide},mq:{value:new T.Vector4(0,1,1,1)},mp:{value:.5},ms:{value:1},ecu:{value:vide},eq:{value:new T.Vector4(0,1,1,0)}}"),
("attribute vec2 plis;varying vec2 vP;'","attribute vec2 plis;varying vec2 vP;varying vec3 vRp,vRn;'"),
("#include <uv_vertex>\\nvP=plis;'","#include <uv_vertex>\\nvP=plis;vRp=position;vRn=normal;'"),
("varying vec2 vP;uniform vec3 ton;uniform float vif;'","varying vec2 vP;varying vec3 vRp,vRn;uniform vec3 ton;uniform float vif,mp,ms;uniform sampler2D mot,ecu;uniform vec4 mq,eq;'"),
("diffuseColor.rgb,vif)*ton;","diffuseColor.rgb,vif)*ton;vec3 w=pow(abs(normalize(vRn)),vec3(4.));w/=w.x+w.y+w.z;vec3 q=vRp*mq.y;vec3 t=texture2D(mot,q.zy).rgb*w.x+texture2D(mot,q.xz).rgb*w.y+texture2D(mot,q.xy).rgb*w.z;t=mix(vec3(dot(t,vec3(.3,.59,.11))),t,ms);c=mix(c,t*mq.w*clamp(pow(max(g,0.)*mq.z,mp),.32,1.7),mq.x);"),
("diffuseColor.rgb=mix(diffuseColor.rgb,min(c,vec3(.86)),vP.y);}'","diffuseColor.rgb=mix(diffuseColor.rgb,min(c,vec3(.86)),vP.y);vec2 e=(vRp.xy-eq.xy)/eq.z*vec2(-1.,1.);vec4 b=texture2D(ecu,e*.5+.5);diffuseColor.rgb=mix(diffuseColor.rgb,b.rgb,b.a*eq.w*step(max(abs(e.x),abs(e.y)),.98)*step(vRn.z,-.2));}'"),
("S.pente=13.5;S.allure??=0;","/** The emblem of the player, sewn on the vest. */\nS.ecusson=t=>{S.ec=t;for(const m of S.m??[])ecu(m,cur)};\nS.pente=13.5;S.allure??=0;"),
("const mem={},J=n=>mem[n]??=json(n);let BG=null;","const mem={},J=n=>mem[n]??=json(n);let BG=null;/** Middle of the chest patch of each body: x, height, half width. */const POCHE={soldat:[-.060,1.307,.030],soldat2:[-.060,1.307,.030],raid:[-.072,1.285,.031]};"),
("async function make(tenue='ombre'){moves();","async function make(tenue='ombre'){moves();const ecu=(m,g)=>{const u=m.material.userData.u,t=S.ec;u.ecu.value=t??vide;u.eq.value.set(...(POCHE[g]??POCHE.soldat),t&&m===S.m[0]?1:0)};"),
("m.material.userData.u.vif.value=w.s}","m.material.userData.u.vif.value=w.s;motif(m.material.userData.u,m===S.m[0]?w:{g:w.g});ecu(m,w.g)}"),
])
ed(R+'vitrine.js',[
("near.fitOut(a,choice);dress(a.o,camo);","if(posee){posee.visible=false;posee=null}clair={crete:.42,hiver:.6}[camo]??1;near.fitOut(a,choice);dress(a.o,camo);"),
("let shown=null;const box=","/** Anything else on the stand: a watch, an emblem, a card; its front looks along x. */\nlet posee=null,clair=1;function chose(o){for(const b of show)b.o.visible=false;if(posee&&posee!==o)posee.visible=false;shown=null;posee=o;if(o.parent!==turn)turn.add(o);o.visible=true;turn.userData.k=1}\nlet shown=null;const box="),
("return{more,set side(v)","return{chose,more,set side(v)"),
("if(guns)fondArme();lights(guns);","if(guns)fondArme();lights(guns);/* a watch or a card is small and clear: softer lamps than for a weapon */if(guns){S.environmentIntensity=posee?.8:clair<1?1.0:1.5;LAMP.forEach((l,i)=>l.intensity=ETAL[i][3]*(posee?.40:clair))}"),
])
ed(R+'jeu.js',[
("import {showcase} from './vitrine.js';","import {showcase} from './vitrine.js';\nimport {TEINTES} from './heros.js';\nimport {bracelet,manche,etoffe} from './montres.js';"),
("handMaterials.push(skinM);","handMaterials.push(skinM);manche(skinM);"),
("group:hands});ready(hands);","group:hands});ready(hands);const MO=bracelet({G:GUNS.G,ready});"),
("for(const m of handMaterials)m.envMapIntensity=.95-.5*light;","for(const m of handMaterials)m.envMapIntensity=.95-.5*light;if(hands.visible)MO.tick(BR.G.on?BR.G.t:null,arm);"),
("arm:()=>arm,apply:applied,","porte:(m,t)=>{MO.met(m);const q=TEINTES[t]?.m;etoffe(q?.e?q.bras??q.k:'',{e:q?.be??(q?.e??1)*.62,v:q?.v??1,gant:q?.gant})},arm:()=>arm,apply:applied,"),
("const cz=window.cz={","const cz=window.cz={MO,"),
("triche({BR,AI,W,","triche({BR,AI,W,C,"),
])
# The test menu also gives coins for the shop: the player wants to try every pack.
ed(R+'triche.js',[(" if(!G.arene)L.push(['Argent',"," L.push(['Pièces boutique',nb(c.C.a.argent),[[10000,'+10 000'],[100000,'+100 000']].map(([n,t])=>[t,()=>{c.C.a.argent+=n;c.C.save()}])]);if(!G.arene)L.push(['Argent',")])
ed(R+'menu.js',[
("import {DUR} from './dur.js';","import {DUR} from './dur.js';\nimport {LOTS,EMBLEMES} from './packs.js';\nimport {MONTRES} from './montres.js';\nimport {etal,FONDS} from './boutique.js';"),
("const plur=n=>' éliminé'","Object.assign(EMB,EMBLEMES);const plur=n=>' éliminé'"),
("r:k=>EMP[k]>1000?2:EMP[k]>500?1:0,p:k=>EMP[k]}}","r:k=>LOTS[k]?.r??(EMP[k]>1000?2:EMP[k]>500?1:0),p:k=>EMP[k]??0},m:{all:MONTRES,own:'montres',t:k=>MONTRES[k].t,s:'Montre',r:()=>0,p:()=>0},f:{all:FONDS,own:'fonds',t:k=>FONDS[k].t,s:'Carte de joueur',r:()=>0,p:()=>0}}"),
("function boutique(){me.vu.boutique=me.jour;","function boutique(){me.vu.boutique=me.jour;if(sous!=='unite')return BQ.page(sous);"),
("+`<section class=\"vit\">${","+BQ.cachets('unite')+`<section class=\"vit vit2\">${"),
("const PCT=v=>Math.round(v*100)+' %'","const BQ=etal({me,C,V,F,c,title,pills,bas,NAV,emb,esc,fr,COIN,LOCK,EMB,TEXT,url,tile,left,say,stats,bars,draw,mine,ding:()=>c.ding(),aller(t,s){tab=t;sous=s;place=voir=essai='';win=''},fenetre(w){win=w;err=''},ARMS,essaie(i){last=null;venu='boutique';c.begin('sol',i)}});\nconst PCT=v=>Math.round(v*100)+' %'"),
("function stage(){if(c.started()){V.view='options';return}","function stage(){if(c.started()){V.view='options';return}if(BQ.scene(tab==='boutique'&&sous==='pack'))return;"),
("c.tic();if(d.zombies){","c.tic();if(BQ.clic(d,{tab,sous}))return;if(d.zombies){"),
("else win='achat:'+d.achat","else if(!BQ.vers(k,v))win='achat:'+d.achat"),
("${COIN}${fr(CAMOS[essai].c)} · Acheter","${CAMOS[essai].lot?'Voir le pack':`${COIN}${fr(CAMOS[essai].c)} · Acheter`}"),
("${COIN}${fr(o.p)} · Acheter","${o.lot?'Voir le pack':`${COIN}${fr(o.p)} · Acheter`}"),
("['tenues','Tenues'],['parties'","['tenues','Tenues'],['montres','Montres'],['fonds','Cartes'],['parties'"),
(" else if(colp==='tenues')h+="," else if(BQ.col[colp])h+=BQ.col[colp]();else if(colp==='tenues')h+="),
("<div class=\"profil\"><div class=\"qui\">","<div class=\"profil\"><div class=\"fondc\" style=\"background-image:url(${BQ.fond(me.fond)})\"></div><div class=\"qui\">"),
("if(win.startsWith('achat:')){","if(win.startsWith('lot:'))h=BQ.fen(win.slice(4));if(win.startsWith('achat:')){"),
("<div class=\"droit\">${bilan()}${jours()}</div>`+bas([['↵','Choisir'],['I'","<div class=\"droit\">${bilan()}${jours()}${BQ.affiche()}</div>`+bas([['↵','Choisir'],['I'"),
("function mine(){choisir(me.atouts);","function mine(){c.porte?.(me.montre,me.tenue);choisir(me.atouts);"),
("ok=l.n>=d.lv,on=g.set[place]===p","on=g.set[place]===p,ok=on||l.n>=d.lv"),
("<button class=\"moi\" data-tab=\"caserne\" data-col=\"carte\">","<button class=\"moi\" data-tab=\"caserne\" data-col=\"carte\" style=\"background:linear-gradient(90deg,rgba(9,12,13,.90),rgba(9,12,13,.42)),url(${BQ.fond(me.fond)}) center/cover\">"),
("return{back,manette,url,","return{BQ,back,manette,url,"),
])
