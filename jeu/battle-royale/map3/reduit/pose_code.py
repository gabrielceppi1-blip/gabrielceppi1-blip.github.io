"""pose_code.py <dossier jeu> [sortie] : change le programme pour la map reduite. Chaque remplacement doit tomber juste UNE fois, sinon rien n'est ecrit. Deja pose : dit et ne fait rien.
Sans [sortie] : ecrit dans <jeu> meme ; avec : copie des fichiers changes dans ce dossier."""
import sys,os
J=sys.argv[1].rstrip('/')+'/';O=sys.argv[2].rstrip('/')+'/' if len(sys.argv)>2 else None
B='battle-royale/code/';R={
B+'m2j_base.js':[
("/** The first zone holds the whole island. */\nexport const DEPART=GRANDE?{x:0,z:0,r:1040}:",
"""/** THE GROUND OF THE MATCH (order of the player, 29 Dec: a smaller map), the only place where it is written (applique.py reads it here): middle and radius of the circle in metres (z goes south), side of the square the maps show, how far one may go past the edge during a visit without a zone, and for how many seconds. Beyond it the land stays, to be looked at. */
export const JEU={x:120,z:-50,r:1000,cadre:2100,marge:40,delai:12};
/** The great map shows the square round that circle: points of the drawing for a metre, and the metre of its left and top sides. */
export const KG=GRANDE?1024/JEU.cadre:PX,GX=GRANDE?JEU.x-JEU.cadre/2:-DEMI-.5,GZ=GRANDE?JEU.z-JEU.cadre/2:-DEMI-.5;
/** Is this place farther than m metres inside the edge? */
export const loinDuJeu=(x,z,m=0)=>GRANDE&&Math.hypot(x-JEU.x,z-JEU.z)>JEU.r-m;
/** The first zone is the ground of the match. */
export const DEPART=GRANDE?{x:JEU.x,z:JEU.z,r:JEU.r}:"""),
("let x=0,z=0,r=1e9;const bb=[0,1].map(k=>B.map(p=>p[k])),X=(Math.min(...bb[0])+Math.max(...bb[0]))/2,Z=(Math.min(...bb[1])+Math.max(...bb[1]))/2;/* the smallest circle, by steps */for(let s=160,a=X,b=Z;s>2;s/=2)for(let t=0;t<12;t++){let ok=0;for(const[u,v]of[[0,0],[s,0],[-s,0],[0,s],[0,-s]]){const d=Math.max(...B.map(p=>Math.hypot(p[0]-a-u,p[1]-b-v)));if(d<r-.01){r=d;x=a+u;z=b+v;ok=1}}if(!ok)break;a=x;b=z}Object.assign(DEPART,{x:Math.round(x),z:Math.round(z),r:Math.ceil(r)+6});",
"Object.assign(DEPART,{x:JEU.x,z:JEU.z,r:JEU.r});"),
("the first circle holds its edge B ([[x,z]…]), the first two closings follow.","the first circle is the ground of the match (JEU), the first two closings follow.")],
B+'m2j_zone.js':[
("import {M2,DEPART,ECH,GRANDE,DEMI,regle} from","import {M2,DEPART,ECH,GRANDE,DEMI,JEU,regle} from"),
(" /** The nearest point of the edge. */"," /** Inside the edge and on the ground of the match. */const joue=(x,z)=>dans(x,z)&&(!GRANDE||hyp(x-JEU.x,z-JEU.z)<JEU.r);\n /** The nearest point of the edge. */"),
("const fin=(x,z)=>{if(!dans(x,z)||","const fin=(x,z)=>{if(!joue(x,z)||"),
("if(dans(bx+d.x*s,bz+d.z*s)){a=min(a,s)","if(joue(bx+d.x*s,bz+d.z*s)){a=min(a,s)"),
("if(c.m>=(GRANDE?1150:900)*ECH)break}","if(c.m>=(GRANDE?JEU.r*1.5:900*ECH))break}"),
("return{bord:B,dans,pres,","return{bord:B,dans,joue,pres,"),
("/** Nobody swims past the edge:","""/** A visit without a zone: past the edge of the ground of the match by more than JEU.marge metres, 'dit' (say it) at once and every four seconds, then after JEU.delai seconds the place on the edge where one is put back, {x,z}; null: nothing to do. libre(x,z): may one stand there? on: false when it does not count (flying, in the air, dead). */
let hors=0;export function rappel(p,dt,on=true,libre=()=>true){const dx=p.x-DEPART.x,dz=p.z-DEPART.z,d=hyp(dx,dz);if(!on||d<=DEPART.r+JEU.marge){hors=0;return null}const a=hors;hors+=dt;if(hors<JEU.delai)return a===0||(a/4|0)!==(hors/4|0)?'dit':null;hors=0;const u=dx/d,v=dz/d;/* towards the middle, a little to each side, until a place is good */for(let r=DEPART.r-8;r>DEPART.r*.5;r-=6)for(const c of[0,8,-8,18,-18,32,-32]){const x=DEPART.x+u*r-v*c,z=DEPART.z+v*r+u*c;if((!TERRE||TERRE.joue(x,z))&&libre(x,z))return{x,z}}return{x:DEPART.x+u*(DEPART.r-8),z:DEPART.z+v*(DEPART.r-8)}}
/** Nobody swims past the edge:""")],
B+'m2j_carte.js':[
("import {M2,PX,DEMI,VOL} from","import {M2,DEMI,VOL,GRANDE,JEU,KG,GX,GZ} from"),
("return{n:q.nom,x,z,g:1,","return{n:q.nom,x,z,g:1,t:q.petit?0:1/* written large */,"),
("Q.push({n,x,z:-y,g:0,","Q.push({n,x,z:-y,g:0,t:0,"),
("const L_=lieux(PL).filter(q=>q.g).length;for(const q of lieux(PL)){const s=(q.g?21:14.5)*(L_>17?.86:1);mp.font=`${q.g?800:600} ${s}px Affiche,Cz,Arial`;mp.lineWidth=s*.26;mp.strokeStyle='rgba(16,30,46,.92)';mp.fillStyle=q.g?'#fff':'#fff3c4';const dy=q.g?0:-13;mp.strokeText(q.n,u(q.x),u(q.z)+dy);mp.fillText(q.n,u(q.x),u(q.z)+dy)}}",
"const L_=lieux(PL).filter(q=>q.t).length,P=[];for(const q of lieux(PL).slice().sort((a,b)=>b.t-a.t)){const s=(q.t?21:14.5)*(L_>17?.86:1);mp.font=`${q.t?800:600} ${s}px Affiche,Cz,Arial`;mp.lineWidth=s*.26;mp.strokeStyle='rgba(16,30,46,.92)';mp.fillStyle=q.t?'#fff':'#fff3c4';const x=u(q.x),y0=u(q.z)+(q.g?0:-13),w=mp.measureText(q.n).width/2+3,h=s*.6,/* a small name makes way for the others: a little higher or lower */libre=y=>P.every(p=>Math.abs(p.x-x)>p.w+w||Math.abs(p.y-y)>p.h+h),d=q.t?0:[0,-18,20,-32,34].find(e=>libre(y0+e))??0,y=y0+d;P.push({x,y,w,h});mp.strokeText(q.n,x,y);mp.fillText(q.n,x,y)}}"),
("/** The way of the plane on the great map,","""/** The edge of the ground of the match on both maps: a light veil past it, a clear line on it. */
export function bordure(mp,u,big){if(!GRANDE)return;const k=u(1)-u(0),x=u(JEU.x),z=u(JEU.z),r=JEU.r*k;mp.save();mp.fillStyle='rgba(22,40,58,.40)';mp.beginPath();mp.rect(u(-DEMI-.5),u(-DEMI-.5),(2*DEMI+1)*k,(2*DEMI+1)*k);mp.moveTo(x+r,z);mp.arc(x,z,r,0,6.2832);mp.fill('evenodd');mp.beginPath();mp.arc(x,z,r,0,6.2832);mp.lineWidth=big?6:5;mp.strokeStyle='rgba(16,30,46,.55)';mp.stroke();mp.lineWidth=big?3:2.5;mp.strokeStyle='#fff8ee';mp.stroke();mp.restore()}
/** The way of the plane on the great map,"""),
("X=((e.clientX-r.left)/r.width*1024)/PX-DEMI-.5,Z=((e.clientY-r.top)/r.height*1024)/PX-DEMI-.5;","X=(e.clientX-r.left)/r.width*1024/KG+GX,Z=(e.clientY-r.top)/r.height*1024/KG+GZ;")],
B+'regles.js':[
("import {M2,PX,PHASES2,DEPART,GRANDE,ECH} from './m2j_base.js';import {TERRE} from './m2j_zone.js';","import {M2,PX,PHASES2,DEPART,GRANDE,ECH,loinDuJeu} from './m2j_base.js';import {TERRE,rappel} from './m2j_zone.js';"),
("t=W.terrain(X,Z),Y=W.under(X,t+1.6,Z,3);if(t<1.2||","t=W.terrain(X,Z),Y=W.under(X,t+1.6,Z,3);if(loinDuJeu(X,Z,8)||t<1.2||"),
("of tire(B.butin,72))drop(","of tire(B.butin,72))if(!loinDuJeu(x,-y))drop("),
("if(GRANDE&&!W.here)semis()}","if(GRANDE&&!W.here){semis();for(let i=CH.all.length;i--;)if(loinDuJeu(CH.all[i].x,CH.all[i].z))CH.all.splice(i,1)/* nothing to find past the edge */}}"),
("// ---------- Match ----------\n","""/** Without a zone nothing stops whoever walks or drives away: past the edge he is told, then put back on it (m2j_zone.js, rappel). Never in the flying mode, nor in the air. */
function bord(dt){const p=c.where(),r=c.ride,w=r?2.6:.7,q=rappel(p,dt,G.sansZone&&M2&&!W.here&&!G.vole&&!G.dead&&!G.duel&&!G.spec&&(!!r||c.mode==='sol'),(x,z)=>{const y=W.terrain(x,z);if(y<1.2||y<W.niveau(x,z)+.4)return false;for(const[a,b]of[[0,0],[w,0],[-w,0],[0,w],[0,-w]]){const t=W.terrain(x+a,z+b);if(Math.abs(t-y)>w*.45||W.under(x+a,120+y,z+b,240)>t+.4)return false}return true});if(!q)return;if(q==='dit'){say('Fin de la zone de jeu, fais demi-tour',4);tone(330,.14,.25);return}const y=W.terrain(q.x,q.z),a=Math.atan2(q.x-DEPART.x,q.z-DEPART.z);if(r){r.p.set(q.x,r.kind==='helico'?Math.max(r.p.y,y+20):y+.3,q.z);r.v=0;r.vel?.set(0,0,0);r.yaw=a}else c.stand(q.x,y,q.z,a)}
// ---------- Match ----------
"""),
("  if(c.mode==='sol'){auto();if(G.shop&&","  if(G.sansZone)bord(dt);\n  if(c.mode==='sol'){auto();if(G.shop&&")],
B+'contrats.js':[("const s=c.clearing(x0,z0,45,i<7?130:220);if(!s)continue;","const s=c.clearing(x0,z0,45,i<7?130:220);if(!s||loinDuJeu(s[0],s[1],20))continue;")],
'robots/code/ia.js':[
("import {M2,DEMI,GRANDE} from './m2j_base.js'","import {M2,DEMI,GRANDE,loinDuJeu} from './m2j_base.js'"),
("if(L.length)HOMES.push({k,x:m[0],z:-m[1],y:m[2],doors:L})","if(L.length&&!loinDuJeu(m[0],-m[1],12))HOMES.push({k,x:m[0],z:-m[1],y:m[2],doors:L})"),
("y=W.terrain(x,z);if(y<1.5||y<W.niveau(x,z)+.3||","y=W.terrain(x,z);if(loinDuJeu(x,z,12)||y<1.5||y<W.niveau(x,z)+.3||")],
'en-attente/code/jeu.js':[
("import {M2,ICI,PX,DEMI,COTE,VOL} from './m2j_base.js'","import {M2,ICI,DEMI,COTE,VOL,KG,GX,GZ} from './m2j_base.js'"),
("import {noms as noms2,","import {bordure,noms as noms2,"),
("kx=small?1024/897:big||!M2?PX:1024/1537","kx=small?1024/897:big||!M2?KG:1024/1537"),
("mp.save();if(big)mp.scale(k,k);else{","mp.save();if(big){mp.scale(k,k);if(!small&&M2)mp.translate(-u(GX),-u(GZ))/* the square round the ground of the match */}else{"),
(":mp.drawImage(map,0,0)}BR.chart(mp,u,big)",":mp.drawImage(map,0,0)}if(!small&&M2&&!BR.G.duel)bordure(mp,u,big);BR.chart(mp,u,big)"),
("mp.translate(u(x),u(z));mp.rotate(-yaw);const a=small?","{/* past the frame of the great map the arrow stays on its side */const f=big&&!small&&M2&&!BR.G.duel,m=14/KG,l=1024/KG-m;mp.translate(u(f?clamp(x,GX+m,GX+l):x),u(f?clamp(z,GZ+m,GZ+l):z))}mp.rotate(-yaw);const a=small?")]}
T={};mal=[];deja=0
for f,L in R.items():
    t=open(J+f,encoding='utf8').read()
    for a,b in L:
        if b in t and (a not in b or t.count(a)==b.count(a)): deja+=1;continue
        if t.count(a)!=1: mal.append((f,t.count(a),a[:70]));continue
        t=t.replace(a,b)
    T[f]=t
if mal:
    for m in mal: print('MANQUE',*m)
    sys.exit('RIEN ECRIT')
c=B+'contrats.js'
if 'loinDuJeu} from' not in T[c]:
    i=T[c].index('import ');T[c]=T[c][:i]+"import {loinDuJeu} from './m2j_base.js';"+T[c][i:]
for f,t in T.items():
    d=O+f.split('/')[-1] if O else J+f;os.makedirs(os.path.dirname(d),exist_ok=True);open(d,'w',encoding='utf8').write(t)
print(len(T),'fichiers ecrits dans',O or J,'; changements',sum(map(len,R.values()))+1,'; deja poses',deja)
