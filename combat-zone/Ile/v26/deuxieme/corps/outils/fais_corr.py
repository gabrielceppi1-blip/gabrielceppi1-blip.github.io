"""fais_corr.py : writes corr.json (the edits on the sources of the game) and tries them on a fresh copy in Essai/. python3 fais_corr.py [folder of the sources; by itself: Base25 = v21/Final + the weapons of W]"""
import json,os,shutil,glob,sys
S='/tmp/claude-0/s/676820219990/scratchpad/';C=S+'v25/corps/';F=(sys.argv[1] if len(sys.argv)>1 else C+'Base25').rstrip('/')+'/'
E=[]
def e(f,a,b): E.append([f,a,b])
# ---- perso.js : the bodies, their pictures, the magazine in the hand
e("perso.js","import {FEMMES,corpsFemmes} from './femme.js';","import {FEMMES,corpsFemmes} from './femme.js';\nimport {corps25,mouvements25} from './corps25.js';")
e("perso.js","return bouts(fin2(r,D),D,","return bouts(mouvements25(fin2(r,D),D,json,bytes),D,")
e("perso.js","Object.assign(D.gens,corpsFemmes(json,bytes));","Object.assign(D.gens,corpsFemmes(json,bytes));Object.assign(D.gens,corps25(D,json,bytes));")
e("perso.js","W.tex(`p_${n}.webp`,true,{full:1})","W.tex(`p_${G.img??n}.webp`,true,{full:1})")
e("perso.js","W.tex(`p_${G.relief??n}_n.webp`,0,{full:1})","W.tex(`p_${G.relief??G.img??n}_n.webp`,0,{full:1})")
e("perso.js","function gun(name,parts,grip){const L=[];for(const[p,x=0,y=0,z=0]of parts)","function gun(name,parts,grip){const L=[],mag=ARMS.find(a=>a.n===name)?.mag;for(const[p,x=0,y=0,z=0]of parts)")
e("perso.js","metalnessMap:s.metalnessMap})),at),n:0})}guns[name]=L}","metalnessMap:s.metalnessMap})),at),n:0,mag:!!mag&&p===mag})}guns[name]=L}\n/** The magazine alone, in the left hand of somebody near who reloads: the same shape, held by the bone of the hand. */\nconst mainsG={};function chargeur(name){return mainsG[name]??=(()=>{const P=SQ.prise(name),L=(guns[name]??[]).filter(l=>l.mag);if(!P?.m||!L.length)return[];const q=P.m.q.clone().invert(),M=new T.Matrix4().makeRotationFromQuaternion(q).multiply(new T.Matrix4().makeTranslation(P.decale.x-P.m.w.x,P.decale.y-P.m.w.y,P.decale.z-P.m.w.z)).premultiply(new T.Matrix4().makeTranslation(...SQ.H[9].toArray()));return L.map(l=>{const g=new T.BufferGeometry;for(const k in l.o.geometry.attributes)if(!/^i[A-E]$/.test(k))g.setAttribute(k,l.o.geometry.attributes[k].clone());g.setIndex(l.o.geometry.index);g.applyMatrix4(M);const o=g.attributes.os.array;for(let i=0;i<o.length;i++)if(o[i]===GUN)o[i]=9;const at=inst();return{at,o:mesh(g,l.o.material,at),n:0}})})()}")
e("perso.js","for(const l of a.peau&&!phone?vive(a):guns[a.gun])push(l,a,W1);","{const tenu=!phone&&a.sqS>=0&&a.sqM===1&&a.sq?.mag;for(const l of a.peau&&!phone?vive(a):guns[a.gun])if(!(tenu&&l.mag))push(l,a,W1);if(tenu===1)for(const l of chargeur(a.gun))push(l,a,W1)}")
e("perso.js","for(const n in guns)for(const l of guns[n])l.n=0;","for(const n in guns)for(const l of guns[n])l.n=0;for(const n in mainsG)for(const l of mainsG[n])l.n=0;")
e("perso.js","for(const n in guns)guns[n].forEach(end);","for(const n in guns)guns[n].forEach(end);for(const n in mainsG)mainsG[n].forEach(end);")
# ---- corps.js : 69 columns
D_="...['L','R'].flatMap(s=>['Pouce','Index','Majeur','Annulaire','Auriculaire'].flatMap(n=>[1,2,3].map(i=>`${s} ${n}${i}`))),'L Epaule','R Epaule','L Hanche','R Hanche','L Cuisse','R Cuisse'"
e("corps.js","'L Genou','R Genou'],PARENT=","'L Genou','R Genou',"+D_+"],PARENT=")
e("corps.js",",8,8,16,16,7,15,8,16,11,19],NOS=OS.length;",",8,8,16,16,7,15,8,16,11,19,...Array(15).fill(9),...Array(15).fill(17),7,15,10,18,10,18],NOS=OS.length;")
e("corps.js","export const VERS=[8,8,16,16,7,15,8,16,11,19];","export const VERS=[8,8,16,16,7,15,8,16,11,19,...Array(15).fill(9),...Array(15).fill(17),7,15,10,18,10,18];\n/** The closed hand of the far ones: for each finger bone, the matrix (12 numbers) that comes after the one of its hand. */\nlet FERMEE=null;export function ferme(C,J){if(!C||!J)return;FERMEE=[];const X=[];for(let i=0;i<30;i++){const m=C[i],j=J[i];let p=j;if(i%3){const a=C[i-1],b=J[i-1],d=[0,1,2].map(k=>j[k]-b[k]);p=[0,1,2].map(k=>X[i-1][k]+a[k][0]*d[0]+a[k][1]*d[1]+a[k][2]*d[2])}X[i]=p;FERMEE.push([0,1,2].flatMap(k=>[m[k][0],m[k][1],m[k][2],p[k]-m[k][0]*j[0]-m[k][1]*j[1]-m[k][2]*j[2]]))}}\nexport const fermee=()=>FERMEE;")
e("corps.js","[28,15,14,15,-.5]].map(","[28,15,14,15,-.5],[67,10,0,10,-.5],[68,18,0,18,-.5]].map(")
e("corps.js","PLIS=[[29,7,8],[30,15,16],[31,10,11],[32,18,19]]","PLIS=[[29,7,8],[30,15,16],[31,10,11],[32,18,19],[63,6,7],[64,14,15],[65,0,10],[66,0,18]]")
e("corps.js","m[c+3]=m[e+3]+(m[e]-u)*h[0]+(m[e+1]-v)*h[1]+(m[e+2]-f)*h[2]}}return m}","m[c+3]=m[e+3]+(m[e]-u)*h[0]+(m[e+1]-v)*h[1]+(m[e+2]-f)*h[2]}}\n for(let i=0;i<30;i++){const h=o+(i<15?9:17)*12,I=o+(33+i)*12,C=FERMEE?.[i];for(let r=0;r<3;r++){const a=m[h+r*4],b=m[h+r*4+1],c=m[h+r*4+2],d=m[h+r*4+3],l=I+r*4;if(C){m[l]=a*C[0]+b*C[4]+c*C[8];m[l+1]=a*C[1]+b*C[5]+c*C[9];m[l+2]=a*C[2]+b*C[6]+c*C[10];m[l+3]=a*C[3]+b*C[7]+c*C[11]+d}else{m[l]=a;m[l+1]=b;m[l+2]=c;m[l+3]=d}}}return m}")
e("corps.js","os[i].position.copy(X[b]);os[i].quaternion.copy(R[a]).slerp(R[b],.5)}}","os[i].position.copy(X[b]);os[i].quaternion.copy(R[a]).slerp(R[b],.5)}\n if(os.length>62)for(let i=0;i<30;i++){const h=i<15?9:17,C=FERMEE?.[i],o=os[33+i];if(!C){o.position.copy(X[h]);o.quaternion.copy(R[h]);continue}const j=REPOS[h];vf.set(C[0]*j[0]+C[1]*j[1]+C[2]*j[2]+C[3]-j[0],C[4]*j[0]+C[5]*j[1]+C[6]*j[2]+C[7]-j[1],C[8]*j[0]+C[9]*j[1]+C[10]*j[2]+C[11]-j[2]).applyQuaternion(R[h]).add(X[h]);o.position.copy(vf);mf.set(C[0],C[1],C[2],0,C[4],C[5],C[6],0,C[8],C[9],C[10],0,0,0,0,1);o.quaternion.copy(R[h]).multiply(qb.setFromRotationMatrix(mf))}}")
e("corps.js","const qa=new T.Quaternion,qb=new T.Quaternion,ax=","const vf=new T.Vector3,mf=new T.Matrix4,qa=new T.Quaternion,qb=new T.Quaternion,ax=")
# ---- squelette.js : the same columns, the fingers
e("squelette.js","import {ARMS} from './fusils.js';","import {ARMS} from './fusils.js';\nimport {mains as doigts25,gauche} from './mains25.js';")
e("squelette.js","GUN=22,TOUT=33;","GUN=22,TOUT=69;")
e("squelette.js","export const VERS=[8,8,16,16,7,15,8,16,11,19];","export const VERS=[8,8,16,16,7,15,8,16,11,19,...Array(15).fill(9),...Array(15).fill(17),7,15,10,18,10,18];")
e("squelette.js","R6=RN.slice(23),W={o:V(),q:Q()}","R6=RN.slice(23),RD=RN.slice(33,63),XD=Array.from({length:30},()=>V()),HD=Array.from({length:30},()=>V()),MN=doigts25({K,H,D}),W={o:V(),q:Q()}")
e("squelette.js","torsions(R,R6);ecris(ligne);return mode}","torsions(R,R6);moities();{const P=mode===1&&a.gun?prise(a.gun):null;st.ix=(st.ix??0)+((a.recul>.04||a.target&&st.vis>.35?1:0)-(st.ix??0))*(1-Math.exp(-dt*14));avecD=MN.pose(a.kind,P,st,R,X,RD,XD,HD,(a.sqd??0)<S.pres,W,S.n)}ecris(ligne);return mode}\n/** Metres (a.sqd: 0.8 of the true ones, one does not change back and forth), longer through a scope. Beyond DOIGTS the fingers keep the ready shape of the weapon; beyond LOIN the skeleton moves every second picture. */\nconst LOIN=12,DOIGTS=5;S.pres=DOIGTS;S.moins=LOIN;let avecD=false;const moitie=(o,a,b)=>{const s=a.dot(b)<0?-1:1;o.set(a.x+b.x*s,a.y+b.y*s,a.z+b.z*s,a.w+b.w*s).normalize()};const cuisse=(i,L)=>{const u=a2.copy(L.td).applyQuaternion(R[L.T]);q3.copy(R[0]).invert().premultiply(R[L.T]);RN[i].copy(R[L.T]).premultiply(tour(u,-clamp(autour(q3,u),-1.2,1.2)*.5,q4))};\n/** Half of the turn of a shoulder and of a hip, and the top of the thigh, which hardly turns. */\nfunction moities(){moitie(RN[63],R[6],R[7]);moitie(RN[64],R[14],R[15]);moitie(RN[65],R[0],R[10]);moitie(RN[66],R[0],R[18]);cuisse(67,K.L);cuisse(68,K.R)}")
e("squelette.js","h=b<NB?H[b]:b===GUN?V0:H[VERS[b-23]],p=b<NB?X[b]:b===GUN?W.o:X[VERS[b-23]]","h=b<NB?H[b]:b===GUN?V0:b>32&&b<63?HD[b-33]:H[VERS[b-23]],p=b<NB?X[b]:b===GUN?W.o:b>32&&b<63?XD[b-33]:X[VERS[b-23]]")
e("squelette.js","const S_=P.arm.shell,Kf=S_?COUPS:CHARGE,u=S_?(st.rt*3)%1:clamp(st.rt);","const S_=P.arm.shell,Kf=S_?COUPS:CHARGE,u=S_?(st.rt*3)%1:clamp(st.rt);st.mg_=gauche(Kf,u,ease(rl),st.mg_??[]);/* the magazine: 1 in the hand, 2 let go in the pouch */st.mag=!S_&&P.arm.mag&&rl>.5&&u>.17&&u<.72?u>.41&&u<.46?2:1:0;")
e("squelette.js","ql.slerp(qb,1-ease(rl))}}else surArme(P.l,tl,ql);","ql.slerp(qb,1-ease(rl))}}else{surArme(P.l,tl,ql);st.mg_=null;st.mag=0}")
e("squelette.js","return a?prises(a,guns[n]):null})()","return a?MN.regle(prises(a,guns[n])):null})()")
e("squelette.js","function mains(a,st,P,dt){surArme(P.r,tr,qr);","function mains(a,st,P,dt){surArme(P.r,tr,qr);if(st.dr)tr.add(a1.copy(st.dr).applyQuaternion(W.q));")
e("squelette.js","tient(K.R,tr,qr,pole,st,dt,st.sr,P.small?.30:.46,.20);","tient(K.R,tr,qr,pole,st,dt,st.sr,P.small?.30:.46,.20);if((a.sqd??0)<S.moins)MN.suit(a.kind,P,st,R,X,W);")
# ---- movements : a crouched walk, hits from every side, falls laid on the ground
e("squelette.js","'recharge','saut','glisse']),BASSE=","'recharge','saut','glisse','accmarche','accrecule','accgauche','accdroite']),ACC=/^acc/,BASSE=")
e("squelette.js","st.low+=((a.low||a.clip==='accroupi'?1:0)-st.low)*e(9);","st.low+=((a.low||ACC.test(a.clip)?1:0)-st.low)*e(9);choc(a,st,dt,cy,sy);")
e("squelette.js","low:a.low||a.clip==='accroupi'?1:0,","low:a.low||ACC.test(a.clip)?1:0,")
e("squelette.js","d=(v1*mv(n1).n/30*(1-w2)+v2*mv(n2).n/30*w2)*(a.size??1);","d=mix(v1*mv(n1).n/30*(1-w2)+v2*mv(n2).n/30*w2,D.clips.accmarche?1.1*mv('accmarche').n/30:.9,D.clips.accmarche?low:0)*(a.size??1);")
e("squelette.js","ajoute(n1,st.phase,1-w2,BAS);ajoute(n2,st.phase,w2,BAS);","const lw=D.clips.accmarche?low:0;ajoute(n1,st.phase,(1-w2)*(1-lw),BAS);ajoute(n2,st.phase,w2*(1-lw),BAS);if(lw)ajoute('accmarche',st.phase,lw,BAS);")
e("squelette.js","J.y=ap[1]-low*.27;","J.y=ap[1]-(low-lw)*.27;")
e("squelette.js","sol(a,st,dt,v,cy,sy,film);if(st.gl<.02)assied(FF);","secoue(st);sol(a,st,dt,v,cy,sy,film);if(st.gl<.02)assied(FF);")
e("squelette.js","/** Each foot on its own ground:","""/** A bullet that touches him: a.cx, a.cz2 is the push (ia.js). */
function choc(a,st,dt,cy,sy){const x=a.cx??0,z=a.cz2??0,h=Math.hypot(x,z);if(h>(st.hc??0)+.018&&!st.neuf){const l=h||1;st.hx=(x*cy-z*sy)/l;st.hz=(x*sy+z*cy)/l;st.ht=0;st.hf=clamp(h/.17,.45,1);st.hs=((st.hs??0)+1)&1}st.hc=h;if(st.ht!==undefined){st.ht+=dt;if(st.ht>.8)st.ht=undefined}}
const onde=(t,m,d)=>t<m?ease(t/m):Math.exp(-(t-m)*d),SH=V();
/** The blow goes through the body: the chest first, the head after it, one shoulder more than the other, the hips give way; then he takes his stance again. */
function secoue(st){if(st.ht===undefined)return;const t=st.ht,k=onde(t,.055,7.5)*st.hf,q=onde(Math.max(0,t-.05),.07,6)*st.hf,x=st.hx,z=st.hz;SH.set(z,0,-x);for(const b of HAUT){const p=b===1?.22:b===2?.62:1;R[b].premultiply(tour(SH,.40*k*p,q2)).premultiply(tour(AY,(st.hs?.22:-.22)*k*p+x*.16*k*p,q2))}R[4].premultiply(tour(SH,-.16*k+.14*q,q2));R[5].premultiply(tour(SH,-.34*k+.40*q,q2));X[0].x+=x*.060*k;X[0].z+=z*.060*k;X[0].y-=.045*k}
/** Each foot on its own ground:""")
e("perso.js","function own(a,clip){","/** Low and moving: the crouched walk that goes his way. */\nconst BAS={marche:'accmarche',recule:'accrecule',gauche:'accgauche',droite:'accdroite',court:'accmarche',courtg:'accgauche',courtd:'accdroite'};function own(a,clip){if(a.low&&BAS[clip]&&!a.puppet&&D.clips.accmarche)return BAS[clip];")
e("ia.js","const SENS={recule:Math.PI,","const SENS={accrecule:Math.PI,accgauche:Math.PI/2,accdroite:-Math.PI/2,recule:Math.PI,")
e("perso.js","if(/^([zcbm]_)?mort/.test(a.clip)){a.pas=0;a.penX*=.8;a.penZ*=.8}}","if(/^([zcbm]_)?mort/.test(a.clip)){a.pas=0;if(!a.clip.startsWith('mort')||!W.under||a.sol===undefined||a.puppet){a.penX*=.8;a.penZ*=.8}else couche(a,dt)}else if(a.pente){a.pente=null;if(a.pitch>5)a.pitch=0}}\n/** Somebody who has fallen lies on the ground as it is: a slope, stairs. The ground is felt four times around him, once; the whole body turns onto it while he falls. */\nfunction couche(a,dt){if(!a.pente){const c=Math.cos(a.yaw),s=Math.sin(a.yaw),z=a.size||1,h=(x,y)=>{const g=W.under(a.x+(x*c+y*s)*z,a.y+.9,a.z+(-x*s+y*c)*z,2.1),d=(g??a.y)-a.y;return d>-.85&&d<.80?d:0},r=.72,f=(h(0,-r)+h(0,-r*.5)*2-h(0,r)-h(0,r*.5)*2)/(r*4),l=(h(r*.55,0)-h(-r*.55,0))/(r*1.1);a.pente=[-Math.atan(l),Math.atan(f)]}const k=Math.min(1,dt*(a.t>.35?7:2.5));a.pitch=6;a.penX+=(a.pente[0]-a.penX)*k;a.penZ+=(a.pente[1]-a.penZ)*k}")
# ---- the round shadow is flat: not under somebody who lies on a slope
e("perso.js","blob.count<160)blob.setMatrixAt(","blob.count<160&&!(a.pente&&Math.abs(a.pente[0])+Math.abs(a.pente[1])>.12))blob.setMatrixAt(")
# ---- the handle of the AK-47 follows its new shape
e("squelette.js","a.n==='AK-47'?[.13,.10]:","a.n==='AK-47'?a.port:")
# ---- the launcher lies further forward on the shoulder: an arm cannot fold as much as its grip asked
e("squelette.js","wp.set(s.x+.01,s.y+.095,s.z-.10)","wp.set(s.x+.01,s.y+.095,s.z-.34)")
# ---- the columns of the fingers: the matrix of the hand times the ready shape, or the hand itself
e("squelette.js","function ecris(l){let o=l*LARG*4;for(let b=0;b<TOUT;b++){const q=","function ecris(l){const o0=l*LARG*4;let o=o0;for(let b=0;b<TOUT;b++){if(b>32&&b<63){const c=b<48?0:1,M=avecD?MN.L[c]:0;if(M!==null){const h=o0+(c?17:9)*12;if(!M)data.copyWithin(o,h,h+12);else{const m=(b-33-c*15)*12;for(let r=0;r<12;r+=4){const u=data[h+r],v=data[h+r+1],w=data[h+r+2];data[o+r]=u*M[m]+v*M[m+4]+w*M[m+8];data[o+r+1]=u*M[m+1]+v*M[m+5]+w*M[m+9];data[o+r+2]=u*M[m+2]+v*M[m+6]+w*M[m+10];data[o+r+3]=u*M[m+3]+v*M[m+7]+w*M[m+11]+data[h+r+3]}}o+=12;continue}}const q=")
e("squelette.js","function choisit(list,cam,f,zoom=1){S.n++;","function choisit(list,cam,f,zoom=1){S.n++;S.pres=DOIGTS*zoom;S.moins=LOIN*zoom;")
# ---- the far ones less often: everybody keeps his row, beyond LOIN it is written every second picture
e("squelette.js","const L0=[],sp=","const RANG=Array(MAX).fill(null),L0=[],sp=")
e("squelette.js","for(let i=0;i<n;i++){const a=L0[i];try{a.sqM=pose(a,i);a.sqS=i;a.sqN=S.n}catch(x){S.rate=x;a.sq=null;a.sqS=-1}}","for(let i=0;i<n;i++)L0[i].sqV=S.n;for(let r=0;r<MAX;r++)if(RANG[r]&&RANG[r].sqV!==S.n)RANG[r]=null;for(let i=0;i<n;i++){const a=L0[i],garde=RANG[a.sqR]===a,r=garde?a.sqR:RANG.indexOf(null);try{if(!garde||a.sqd<S.moins||a.sqM===2||(S.n+r&1)){a.sqM=pose(a,r);RANG[r]=a;a.sqR=r}a.sqS=r;a.sqN=S.n}catch(x){S.rate=x;a.sq=null;a.sqS=-1;if(garde)RANG[r]=null}}")
# ---- the menus wear the same people
e("heros.js","import {auBras} from './montre3.js';","import {auBras} from './montre3.js';\nimport {REMPLACE} from './corps25.js';")
e("heros.js","const open=n=>(async()=>{","const open=n0=>(async()=>{const n=window.FICHIERS?.[`heros_${REMPLACE[n0]}.json`]?REMPLACE[n0]:n0;")
e("heros.js","u.eq.value.set(...(POCHE[g]??POCHE.soldat),t&&m===S.m[B?.d.base==='femme'?1:0]?1:0)}","u.eq.value.set(...(B?.d.poche??POCHE[g]??POCHE.soldat),t&&m===S.m[B?.d.base==='femme'&&!B.d.poche?1:0]?1:0)}")
# ---- the light of the hall was set for darker pictures: how much of theirs the new bodies show (heros_<n>.json, eclat: cloth, equipment and skin)
e("heros.js","m.frustumCulled=false;m.castShadow=m.receiveShadow=true;/* the woman: nothing","m.frustumCulled=false;m.castShadow=m.receiveShadow=true;if(b.d.eclat)m.material.color.setScalar(b.d.eclat[i]);/* the woman: nothing")
# ---- the hall looks through a long lens: the people behind are as near as they look
e("vitrine.js","PP.draw(guns?[]:gens,cam,phone?2:1)","PP.draw(guns?[]:gens,cam,2.2)")
# ---- the credits of the game
e("credits.js","export const CREDITS=`","export const CREDITS=`<b>Mouvements des personnages</b><br>« 100STYLE » : Ian Mason, licence Creative Commons Attribution 4.0 (creativecommons.org/licenses/by/4.0, ianxmason.github.io/100style), modifiés pour ce jeu<br><br>")
if __name__=='__main__':
    shutil.rmtree(C+'Essai',ignore_errors=True);os.makedirs(C+'Essai');[shutil.copyfile(f,C+'Essai/'+os.path.basename(f)) for f in glob.glob(F+'*.js')];[shutil.copyfile(f,C+'Essai/'+os.path.basename(f)) for f in glob.glob(C+'neuf/*.js')];bad=0
    for f,a,b in E:
        t=open(C+'Essai/'+f,encoding='utf8').read();n=t.count(a)
        if n!=1: print('PAS UNE FOIS',n,f,a[:90]);bad+=1;continue
        open(C+'Essai/'+f,'w',encoding='utf8').write(t.replace(a,b))
    if bad: sys.exit(1)
    json.dump(E,open(C+'corr.json','w',encoding='utf8'),indent=1,ensure_ascii=False);t=open(C+'Essai/perso.js').read();a="if(!only)for(const a of ARMS)gun(a.n,pieces(a),a.grip);";assert t.count(a)==1;open(C+'Essai/perso.js','w').write(t.replace(a,"for(const a of ARMS)gun(a.n,pieces(a),a.grip);"));print(len(E),'remplacements, chacun une fois')
