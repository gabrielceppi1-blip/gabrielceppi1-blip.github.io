"""python3 fais_corr.py : writes ../corr.json and says whether each text is found once in Final26, and again after the corrections of the engine (v27/moteur) are in."""
import json,os,re
S='/tmp/claude-0/s/676820219990/scratchpad/';J=S+'v27/jeu/'
R=[
# ---- which map
['iles.js',"const F=window.FICHIERS,SET=[","import {M2,CHOIX,ICI,SOL2,prend} from './m2j_base.js';import {STYLE2} from './m2j_choix.js';\nconst F=window.FICHIERS,SET=["],
['iles.js',"[F[n],F[two(n)]]=[F[two(n)],F[n]];","[F[n],F[two(n)]]=[F[two(n)],F[n]];prend();"],
['iles.js',"export const SOL=ILE===2?{","export const SOL=M2?SOL2:ILE===2?{"],
['iles.js',"if(!DEUX)return;mem('cz_ile',String(i));","if(!DEUX&&!CHOIX&&i!==3)return;mem('cz_ile',String(i));if(i===3)try{sessionStorage.cz_m2='1'}catch{}"],
['iles.js',"2:{t:'Montambre',","3:{t:'Montambre 2',s:'Quinze quartiers, un train, des tyroliennes',im:'m2_plan.webp'},2:{t:'Montambre',"],
['iles.js',"export const STYLE=`","export const STYLE=STYLE2+`"],
['liste.js',"import {lien,ligne,ombre,fond,montre} from './affiche.js';","import {lien,ligne,ombre,fond,montre} from './affiche.js';import {cartes2} from './m2j_choix.js';"],
['liste.js',"const panneau=k=>`<div class=\"jl-p\">${","const panneau=k=>`<div class=\"jl-p\">${k==='br'?cartes2(ligne,!X.salle?.()||X.salle().hote!==false):''}${"],
['jeu.js',"import {railway} from './train.js';","import {railway} from './train.js';import {M2,ICI,PX,DEMI,VOL} from './m2j_base.js';import {pose as poseM2,vol,decolle,limite} from './m2j_zone.js';import {boucle} from './m2j_train.js';import {tyro} from './m2j_tyro.js';import {noms as noms2,trace as trace2,annonce,viseur,S as MQ} from './m2j_carte.js';"],
['jeu.js',"ile:ILE,va,finir","ile:ICI,va,finir"],
['jeu.js',"ile:ILE,lieu:ILES[ILE],phone","ile:ICI,lieu:ILES[ICI],phone"],
['jeu.js',"if(!i||i===ILE){MENU.draw()","if(!i||i===ICI){MENU.draw()"],
['jeu.js',"[ILES[ILE].t,'BATTLE","[ILES[ICI].t,'BATTLE"],
['jeu.js',"'La nuit des morts':ILES[ILE].t","'La nuit des morts':ILES[ICI].t"],
['jeu.js',".t:ILES[ILE].t;",".t:ILES[ICI].t;"],
['jeu.js',"phone,lieu:ILES[ILE],travelTo","phone,lieu:ILES[ICI],travelTo"],
# ---- plane, edge
['jeu.js',"-plane.d.z*520+plane.d.x*o);plane.o.visible=true;","-plane.d.z*520+plane.d.x*o);if(M2)decolle(plane);plane.o.visible=true;"],
['jeu.js',"plane.p.addScaledVector(plane.d,48*dt);if(plane.p.dot(plane.d)>330&&mode==='avion')leap();if(plane.p.dot(plane.d)>620)","plane.p.addScaledVector(plane.d,VOL*dt);if(plane.p.dot(plane.d)>vol(plane).saut&&mode==='avion')leap();if(plane.p.dot(plane.d)>vol(plane).loin)"],
['jeu.js',"plane.p.addScaledVector(plane.d,48*dt);if(plane.p.dot(plane.d)>620)plane.o.visible=false;AI.plane","plane.p.addScaledVector(plane.d,VOL*dt);if(plane.p.dot(plane.d)>vol(plane).loin)plane.o.visible=false;AI.plane"],
['jeu.js',"b=SOL.bord,X=clamp(q.x,-b,b)-q.x,Z=clamp(q.z,-b,b)-q.z;","b=SOL.bord,l2=M2?limite(q):0,X=l2?l2[0]:clamp(q.x,-b,b)-q.x,Z=l2?l2[1]:clamp(q.z,-b,b)-q.z;"],
# ---- train, flying lines
['jeu.js',"const TR=railway({","const TR=(M2?boucle:railway)({"],
['jeu.js',"TR.start=c=>BR.trainLoot(c);","TR.start=c=>BR.trainLoot(c);poseM2(W.PL,W);const TY=tyro({W,scene,play:(...a)=>play(...a),tone:(...a)=>tone(...a)});"],
['jeu.js',"const p=body.start;for(let i=0;i<W.cranes.length;i++)","const p=body.start;if(M2){const q=TY.offre({x:p.x,y:p.y-R,z:p.z});if(q)return{t:q.t,f:()=>{zip=q.z;stand=null;mode='tyro';play('recharge0',.5)}}}for(let i=0;i<W.cranes.length;i++)"],
['jeu.js',"function slide(dt){","function slide(dt){if(zip.m2){const r=TY.glisse(zip,dt);tall=TALL;setBody(r.x,r.y,r.z);speed.copy(r.v);if(r.fin){mode='sol';zip=null;play('pas1',.5)}return}"],
['jeu.js',"{const a=arm,go=mode==='sol'&&","{const a=arm,go=(mode==='sol'||!!zip?.m2)&&"],
['jeu.js',"armed=mode==='sol'&&!arm.none&&!down_","armed=(mode==='sol'||!!zip?.m2)&&!arm.none&&!down_"],
['jeu.js',"if(!away)TR.draw(dt,e);","if(!away)TR.draw(dt,e);if(M2){TY.draw(dt,e);annonce(W.PL,mode==='avion'?plane.p:body.start,!away&&BR.G.on&&!BR.G.survie&&!BR.G.arene&&!BR.G.dead&&/sol|voile|chute|avion|tyro/.test(mode),mode==='avion'?plane:null,W)}"],
['jeu.js',"V,C,opt,TR,wreck","V,C,opt,TR,TY,wreck"],
['jeu.js',"if(away)BR.BU.move(d);else TR.move(d);","if(away)BR.BU.move(d);else{TR.move(d);if(M2&&mode==='sol'){const p=body.start,q=TR.chasse({x:p.x,y:p.y-R,z:p.z});if(q){stand=null;body.translate(t1.set(q[0],.05,q[1]));if(crushed<=0&&TR.vite()>2){crushed=1;speed.set(q[0]*4,4,q[1]*4);shake=.2;play('pas1',.9,.5);BR.hurt(65,'Renversé par le train')}}}}"],
# ---- drawn map
['jeu.js',"u=p=>(p+448.5)*1024/897;","kx=small?1024/897:PX,k0=small?448.5:DEMI+.5,u=p=>(p+k0)*kx;"],
['jeu.js',"const f=small?W.here?.K.zom?2.3:3.600:1;","const f=small?W.here?.K.zom?2.3:3.600:M2?1.7135:1;"],
['jeu.js',"mp.drawImage(map,0,0)}","M2?mp.drawImage(map,0,0,1024,1024):mp.drawImage(map,0,0)}"],
['jeu.js',"if(!small&&big){mp.textAlign='center'","if(!small&&M2&&BR.G.on&&!BR.G.survie)trace2(mp,u,big,plane,W.PL,MQ.but);if(!small&&big&&M2)noms2(mp,u,W.PL);else if(!small&&big){mp.textAlign='center'"],
['jeu.js',"function grabMouse(){","if(M2)viseur({mc:$('carte'),on:()=>big&&BR.G.on&&!W.here&&!BR.G.dead});\nfunction grabMouse(){"],
['contrats.js',"function chart(mp,u,big,yaw){const k=1024/897;","function chart(mp,u,big,yaw){const k=PX;"],
['contrats.js',"const CSS=`#contrat{","import {PX} from './m2j_base.js';\nconst CSS=`#contrat{"],
# ---- zone
['regles.js',"import {lieux,tire,cercle} from './fins.js';","import {lieux,tire,cercle} from './fins.js';import {M2,PX,PHASES2,DEPART} from './m2j_base.js';import {TERRE} from './m2j_zone.js';"],
['regles.js',"const PHASES=[[120,","const PHASES=M2?PHASES2:[[120,"],
['regles.js',"zone:{x:0,z:0,r:530},next:null","zone:{...DEPART},next:null"],
['regles.js',"zone:{x:0,z:0,r:530},open:new Set,paid:new Set,dead:0","zone:{...DEPART},open:new Set,paid:new Set,dead:0"],
['regles.js',"[ILE===2?'zones2':'zones']","[M2?'zones3':ILE===2?'zones2':'zones']"],
['regles.js',"G.next=cercle(z,r,G.fin,G.phase>3,","G.next=M2&&TERRE?TERRE.cercle(z,r,G.fin,G.phase>3):cercle(z,r,G.fin,G.phase>3,"],
['regles.js',"if(!G.on)return;const k=1024/897,z=G.zone;","if(!G.on)return;const k=W.here?1024/897:PX,z=G.zone;"],
['fins.js',"import {SOL} from './iles.js';","import {SOL} from './iles.js';import {M2} from './m2j_base.js';import {TERRE,fins2} from './m2j_zone.js';"],
['fins.js',"n=COMBIEN,step=17){","n=COMBIEN,step=17){if(M2&&TERRE)return fins2(W,AI);"],
['largages.js',"VITE=48,LOIN=430,","VITE=48,LOIN=LARGAGE,"],
['largages.js',"import {SOL} from './iles.js';","import {SOL} from './iles.js';import {LARGAGE} from './m2j_base.js';"],
# ---- bots
['ia.js',"import {ILE,sentiers} from './iles.js';","import {ILE,sentiers} from './iles.js';import {M2,DEMI} from './m2j_base.js';import {guide} from './m2j_chemins.js';"],
['ia.js',"N=448,CS=2,O=448,isle=null","N=DEMI,CS=2,O=DEMI,isle=null"],
['ia.js',"ETG=null;N=448;CS=2;O=448;isle=null;","ETG=null;N=DEMI;CS=2;O=DEMI;isle=null;"],
['ia.js',"if(isle){N=448;CS=2;O=448;","if(isle){N=DEMI;CS=2;O=DEMI;"],
['ia.js',"eau[j]=2;M.push(j)}}L=M}}}}","eau[j]=2;M.push(j)}}L=M}}}await G2?.ile()}"],
['ia.js',":way(a.x,a.z,...a.want,main&&N>200?40000:14000,a)",":(G2&&main&&main===whole?G2.loin(a,...a.want):null)??way(a.x,a.z,...a.want,main&&N>200?40000:14000,a)"],
['ia.js',"function place(a,dt,near){","function place(a,dt,near){if(a.tyro)return;"],
['ia.js',"function live(a,dt){","function live(a,dt){if(G2&&c.mode==='br'){if(G2.tient(a,dt,()=>{const z=c.zone();return z.next??z.zone}))return;if(a.m2prend){a.m2prend=0;if(!a.arm)arm(a,C.arme(a))}}"],
['ia.js',"function legs(a){","function legs(a){if(a.tyro){PP.play(a,'voile');return}"],
['ia.js',"return{get ETG(){return ETG},C,vol:","return{G2,get ETG(){return ETG},C,vol:"],
['ia.js',"const DOORS=json('portes.json'),","const DOORS={...json('portes.json'),...(M2?PL.portes_m:null)},"],
['ia.js',"const C=cerveaux({S,","const G2=guide({W,PL,ix,X,Z,free,linked,line,way,nearFree,actors});\nconst C=cerveaux({S,"],
['cerveaux.js',"export function cerveaux(o){","import {M2} from './m2j_base.js';import {vol as vol2} from './m2j_zone.js';import {BOTS} from './m2j_chemins.js';\nexport function cerveaux(o){"],
['cerveaux.js',"lieux();const off=","lieux();const VA=M2?vol2({p,d}):{a:-392,b:388};const off="],
['cerveaux.js',"const s=clamp(s0(h),-392,388);","const s=clamp(s0(h),VA.a,VA.b);"],
['cerveaux.js',"a.jump=clamp(s-av,-400,390)","a.jump=clamp(s-av,VA.a-8,VA.b+2)"],
['cerveaux.js',"a.jump=395;","a.jump=VA.b+7;"],
['cerveaux.js',"if(C.length<6&&C.every(","if(C.length<(M2?9:6)&&C.every("],
['cerveaux.js',"a.h0=pick(L.length?L:HOMES);a.c_ou=devant(a,a.h0)}))}","a.h0=pick(L.length?L:HOMES);a.c_ou=devant(a,a.h0)}));if(M2&&BOTS)BOTS.saute(U,{loin,por,relief:s=>{const[x,z]=pied(s);return relief(x,z,p.y-3,s.x,s.z,s.y)},saut:s=>{const e=loin(s),m=Math.sqrt(Math.max(0,(por(s)*.9)**2-e*e));return clamp(s0(s)-Math.min(130,m*.6),VA.a-8,VA.b+2)}})}"],
['cerveaux.js'," if(k.poste>0&&!seul)vote("," if(M2&&BOTS&&k.poste>0&&!seul&&a.arm&&P<4){const s=BOTS.poste(a,t);if(s)vote(k.poste+34-n*.85+(k.k==='tireur'?30:0),()=>BOTS.but(a,s,va))}\n if(k.poste>0&&!seul)vote("],
['nage.js',"Math.abs(x)<440&&Math.abs(z)<440","Math.abs(x)<DEMI-8&&Math.abs(z)<DEMI-8"],
['nage.js',None,None],
# ---- loot
['coffres.js',"emplacements(W.PL.inst,W.A)","emplacements(W.PL.inst,W.A,W.PL.coffres_m)"],
['coffres_places.js',"export function emplacements(inst,A){","export function emplacements(inst,A,plus){"],
['coffres_places.js',"P=M[k];if(!P)continue;","P=M[k]??plus?.[n];if(!P)continue;"],
['regles.js',"dores(CH.all,W.PL.noms??W.PL.shops.map(s=>['',s[0],s[1]]))","dores(CH.all,W.PL.or27??W.PL.noms??W.PL.shops.map(s=>['',s[0],s[1]]),W.PL.or27?170:95)"],
# ---- far shots
['monde.js',"x>520&&d.x>0||x<-520&&d.x<0||z>520&&d.z>0||z<-520&&d.z<0","x>LTIR&&d.x>0||x<-LTIR&&d.x<0||z>LTIR&&d.z>0||z<-LTIR&&d.z<0"],
['monde.js',"import {ILE,SOL,uMonts} from './iles.js';","import {ILE,SOL,uMonts} from './iles.js';import {DEMI,COTE} from './m2j_base.js';const LTIR=DEMI+72;"],
# ---- everybody together: the seed of the hour and of the weather goes with the train
['reseau.js',"tr:[f2(g.TR.s),f2(g.TR.wait)]","tr:[f2(g.TR.s),f2(g.TR.wait),...(g.TR.ciel?.()??[])]"],
['reseau.js',"const[s0,w]=o.tr,","const[s0,w,...ci]=o.tr;if(ci.length)g.TR.ciel?.(ci);const "],
]
IMP={'contrats.js':"import {PX} from './m2j_base.js';",'nage.js':"import {DEMI} from './m2j_base.js';"}
def entete(f):
    for l in open(S+'v26/Final26/'+f,encoding='utf8'):
        m=re.match(r"import [^;]*';",l)
        if m: return m.group(0)
out=[]
for f,a,b in R:
    if a is None: a=entete(f);b=a+IMP[f]
    out.append([f,a,b])
def essaie(base,avant=()):
    T={};ko=0
    lit=lambda f:T.setdefault(f,open(base+f,encoding='utf8').read())
    for f,a,b in avant:
        if lit(f).count(a)==1: T[f]=T[f].replace(a,b)
    for f,a,b in out:
        n=lit(f).count(a)
        if n!=1: ko+=1;print('KO',base[-18:],f,n,a[:110]);continue
        T[f]=T[f].replace(a,b)
    return ko
k=essaie(S+'v26/Final26/');m=json.load(open(S+'v27/moteur/corr.json'));k2=essaie(S+'v26/Final26/',m);k3=essaie(S+'v26/lancement/Code/')
json.dump(out,open(J+'corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(out),'textes ; ratés Final26',k,', avec moteur',k2,', avec lancement',k3)
