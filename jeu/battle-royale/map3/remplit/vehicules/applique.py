"""applique.py <dossier jeu/> [--sec] : pose les retouches de l'équipe véhicules sur le code (chaque texte doit être trouvé une seule fois, sinon rien n'est écrit)."""
import sys,shutil,os
B=sys.argv[1].rstrip('/')+'/';D=os.path.dirname(os.path.abspath(__file__))+'/code/';sec='--sec' in sys.argv
R={
'moteur/code/jeu.js':[
("import {construis,parcAuto,modele,peinsQuad} from './conduite2.js'","import {force as elan_,chute as chuteAuto,atelier} from './vie_auto.js';import {fils} from './ferraille.js';import {construis,parcAuto,modele,peinsQuad} from './conduite2.js'"),
("const FULL={quad:VIE_QUAD,pickup:650,helico:900};","const FULL={quad:VIE_QUAD,pickup:650,helico:900},/* what a damaged engine still gives (vie_auto.js) */nerf=c=>elan_(c.hp/FULL[c.kind],performance.now()/1000);"),
("max=r?25:17;let a=0;if(c.air)a=0;else if(go.f>0)a=c.v<0?16:9*(1-Math.max(0,c.v)/max);","nf=nerf(c),max=(r?25:17)*nf;let a=0;if(c.air)a=0;else if(go.f>0)a=c.v<0?16:9*nf*(1-Math.max(0,c.v)/max);"),
("||!c.air&&c.vy<=0){if(c.vy<-5&&c===ride){","||!c.air&&c.vy<=0){if(c.vy<-10){const q=chuteAuto(-c.vy);wreck(c,q.auto);if(c===ride&&q.corps)BR.hurt(q.corps,'Accident de la route',true)}if(c.vy<-5&&c===ride){"),
("const ax=-s*go.f*13+k*go.s*9,az=-k*go.f*13-s*go.s*9;","const nf=nerf(c),ax=(-s*go.f*13+k*go.s*9)*nf,az=(-k*go.f*13-s*go.s*9)*nf;"),
("up*(up>0?9:8)","up*(up>0?9*nf:8)"),
("+(k<.2?' · EN FEU, SORS !':'')","+(k<.2?' · EN FEU, SORS !':k<.4?' · MOTEUR TOUCHÉ':'')+AT.mot(ride)"),
("return b&&{t:b.kind==='quad'?QUAD.mot(b):b.kind==='pickup'?'Conduire '+(b.auto?.M.t??'le pick-up'):'Piloter l’hélicoptère',f:","return b&&{t:(b.kind==='quad'?QUAD.mot(b):b.kind==='pickup'?'Conduire '+(b.auto?.M.t??'le pick-up'):'Piloter l’hélicoptère')+AT.aide(b,phone?'PLAQUE':MENU.keyName('Digit3')),f:"),
("const MV=mouvement({W,body,","/** Repairs: a plate held beside the vehicle, or a stop at a petrol station (PL.stations). */\nconst AT=atelier({cars,FULL,stations:W.PL.stations??[],get ride(){return ride},get pied(){return mode==='sol'&&!ride&&!W.here?{x:body.start.x,y:body.start.y-R,z:body.start.z}:null},get tient(){return!!(keys.Digit3||keys.Numpad3||pad.plaque)&&!BR.G.busy},get plates(){return BR.G.plates},prend(){BR.G.plates--},dit:t=>BR.log(t),son:f=>play(f?'recharge':'pas1',f?.6:.25,f?.8:2.2)});\nconst MV=mouvement({W,body,"),
("  QUAD.tick(dt);NAGE.tick(dt);","  QUAD.tick(dt);AT.tick(dt);NAGE.tick(dt);"),
# suspentes : de vrais fils fins, pour les autres puis pour soi
("for(const i of[0,3,7,10])for(const j of[0,m]){const k=(i*(m+1)+j)*3,q=P.length/3,s=i<5?-.25:.25;P.push(s,1.5,0,s+.02,1.5,0,P[k],P[k+1],P[k+2]);C.push(...Array(9).fill(.05));X.push(q,q+1,q+2)}","fils(P,C,X,[0,3,7,10].flatMap(i=>[0,m].map(j=>{const k=(i*(m+1)+j)*3;return[P.slice(k,k+3),[i<5?-.25:.25,1.5,0],.016]})),[.05,.05,.045]);"),
("X.push(k,k+1,k+m+1,k+1,k+m+2,k+m+1)}g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.setIndex(X);g.computeVertexNormals();cloth.add(","X.push(k,k+1,k+m+1,k+1,k+m+2,k+m+1)}/* the lines: eight pairs from the ribs, each pair joined on its way down to the shoulders */{const l=[];for(let i=0;i<=n;i+=4){const h=[1,m-1].map(j=>{const k=(i*(m+1)+j)*3;return P.slice(k,k+3)}),b=[i<n/2?-.27:.27,1.90-PY,-.02],q=b.map((v,a)=>v+((h[0][a]+h[1][a])/2-v)*.46);for(const o of h)l.push([o,q,.010]);l.push([q,b,.014])}fils(P,C,X,l,[.085,.09,.065])}g.setAttribute('position',new T.Float32BufferAttribute(P,3));g.setAttribute('color',new T.Float32BufferAttribute(C,3));g.setIndex(X);g.computeVertexNormals();cloth.add("),
(" const l=[];for(let i=0;i<=n;i+=4)for(const j of[0,3,m]){const k=(i*(m+1)+j)*3;l.push(P[k],P[k+1],P[k+2],i<n/2?-.27:.27,1.92-PY,j?.02:-.12)}const h=new T.BufferGeometry;h.setAttribute('position',new T.Float32BufferAttribute(l,3));cloth.add(new T.LineSegments(h,new T.LineBasicMaterial({color:0x2e3026})));veil.add(cloth);"," veil.add(cloth);"),
("for(const o of straps)o.visible=seen&&t<OUT+.12;","for(const o of straps)o.visible=seen&&(t<OUT+.12||V3.on);/* it swings a little, hung at the shoulders */cloth.rotation.set(Math.sin(now*.93)*.045*w,0,Math.sin(now*.61+.7)*.055*w);"),
("(mode==='voile'?-axis().s*.06:0)","(mode==='voile'?-axis().s*.06+Math.sin(now/1640)*.010:0)"),
("TY.glisse(zip,dt)","TY.glisse(zip,dt,yaw)"),
("corde:!!zip?.lift,","corde:!!zip?.lift,filin:!!zip?.m2,"),
# l'image du lieu reste tant que la première vue n'est pas entière
("const ENT=entree({","let vuTout=false;/* the last picture was whole: no program was missing (carte3d.js) */const ENT=entree({vue:()=>vuTout,"),
("soigne();image(real,now)};","soigne();{const s=gl.file?.saute;image(real,now);vuTout=s===gl.file?.saute}};"),
],
'vehicules/code/quad.js':[
("import {v3} from './monde.js';","import {v3} from './monde.js';\nimport {force} from './vie_auto.js';"),
("max=route?25:20.5;","nf=force(q.hp/VIE_QUAD,performance.now()/1000),max=(route?25:20.5)*nf;"),
("a=v<0?19:13*(1-Math.max(0,v)/max)","a=v<0?19:13*nf*(1-Math.max(0,v)/max)"),
("function choque(q,b,on){if(b>7.5)c.wreck(q,(b-6.5)*12);","function choque(q,b,on){if(b>7.5)c.wreck(q,(b-6.5)*12);if(b>13)for(const a of[q.bot,q.ami])if(a?.alive)AI.damage(a,(b-12)*6);"),
],
'menus/code/entree.js':[
("if(I.t0&&lu>min&&t-I.pret>900||t-I.pret>6000){","if(I.t0&&lu>min&&t-I.pret>900&&(!c.vue||c.vue())||t-I.pret>6000){"),
],
'personnages/code/vue3.js':[
("poignee.visible=etat==='tyro'&&!s.corde&&!s.echelle;","poignee.visible=etat==='tyro'&&!s.corde&&!s.echelle&&!s.filin/* the trolley of the line has its own */;"),
]}
S={}
for f,L in R.items():
    s=open(B+f,encoding='utf8').read()
    for a,b in L:
        if s.count(a)!=1: sys.exit(f'{f} : trouvé {s.count(a)} fois : {a[:80]}')
        s=s.replace(a,b)
    S[f]=s
if sec: print('tout se pose');sys.exit()
for f,s in S.items(): open(B+f,'w',encoding='utf8').write(s)
for a,b in(('vie_auto.js','vehicules'),('ferraille.js','battle-royale'),('m2j_tyro.js','battle-royale')): shutil.copy(D+a,B+b+'/code/'+a)
print('posé')
