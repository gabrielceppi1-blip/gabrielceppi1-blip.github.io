# My edits of the shared files, small and exact. Run by refaire.sh with the folder of the sources.
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
def lu(p): return open(p,encoding='utf8',newline='').read()
def tous(p,L):
    for a,b in L: un(p,(a,b))
def un(p,*paires):
    """The first of these edits whose old text is there exactly once: the sources of 1.5, or those of 1.6."""
    s=lu(p)
    for a,b in paires:
        if s.count(a)==1: ed(p,[(a,b)]); return True
    print('A REPRENDRE A LA MAIN',p.rsplit('/',1)[-1],repr(paires[0][0][:100])); return False
M=R+'monde.js'
# ---------- The world: one set of files or the other ----------
ed(M,[
 ("import {squeezer} from './serre.js';","import {squeezer} from './serre.js';\nimport {ILE,SOL,uMonts} from './iles.js';\nimport {lointain} from './horizon.js';\nimport {fusion,carreaux,portee} from './economie.js';\nimport {villages} from './villages.js';"),
 ("H[i]=Hq[i]/65535*54-9;","H[i]=Hq[i]/65535*(SOL.haut-SOL.bas)+SOL.bas;"),
])
# Snow and dead leaves: the shadows of the second map keep them in their green and blue.
NEIGE="""if(monts>.5){vec3 m=texture2D(ombre,(w+448.5)/897.).rgb;vec3 l=%(feuille)s;%(c)s=mix(%(c)s,l,smoothstep(.30,.80,m.g+(n-%(n0)s)*%(nk)s)*.78*(1.-smoothstep(.35,.65,k.b)));%(roche)s
     float ng=smoothstep(.34,.60,m.b+%(grain)s);%(c)s=mix(%(c)s,vec3(.345,.390,.465)*%(eclat)s,ng);%(fin)s}
    """
un(R+'nature.js',("import * as T from 'three';","import * as T from 'three';\nimport {uMonts,ILE} from './iles.js';"))
un(R+'nature.js',("{sol:uSol,ombre:uOmbre,masque:uMasque,mc:uC,mr:uR,humide});","{sol:uSol,ombre:uOmbre,masque:uMasque,mc:uC,mr:uR,humide,monts:uMonts});"))
un(R+'nature.js',("uniform float humide;float gR;","uniform float humide,monts;float gR;"))
un(R+'nature.js',("  col*=mix(.50,1.,smoothstep(-.05,.45,vW.y));","  "+NEIGE%dict(feuille="texture(mc,vec3(uv,2.)).rgb*vec3(1.75,1.10,.55)",c='col',n0='.5',nk='.7',roche='',grain='(n3-.5)*.35+(n-.5)*.25',eclat='(.74+.34*hh+.24*n2+.10*n)',fin='gP*=1.-ng;gR=mix(gR,.62,ng);gN=mix(gN,(texture(mr,vec3(w*.105,7.)).xy-.5)*1.5+(texture(mr,vec3(w*.021,7.)).xy-.5)*.9,ng);'
 # the tracks of skis, two by two, and of boots
 'if(ng>.05&&D<36.){vec2 sk=vec2(dot(w,vec2(.92,.39)),dot(w,vec2(-.39,.92)));float su=sk.x+7.*sin(sk.y*.031)+2.2*sin(sk.y*.093+1.3),tk=smoothstep(.075,.03,abs(abs(fract(su/11.)-.5)*11.-.17))*smoothstep(.47,.53,textureLod(mr,vec3(w*.0043+.21,1.),6.).z);vec2 pa=vec2(dot(w,vec2(.34,-.94)),dot(w,vec2(.94,.34)));float c2=(fract((pa.x+5.*sin(pa.y*.041+2.))/14.)-.5)*14.,k2=pa.y/.74,co=mod(floor(k2),2.)*2.-1.,fp=smoothstep(.17,.09,length(vec2(c2-.15*co,(fract(k2)-.5)*.74)*vec2(1.9,1.)))*smoothstep(.49,.55,textureLod(mr,vec3(w.yx*.0051+.7,3.),6.).z);col*=1.-.36*max(tk,fp)*ng*smoothstep(36.,11.,D);}')+"  col*=mix(.50,1.,smoothstep(-.05,.45,vW.y));"))
un(R+'nature.js',("{temps,sol:uSol,haut:uHaut,oeil:eye,","{monts:uMonts,temps,sol:uSol,haut:uHaut,oeil:eye,"))
un(R+'nature.js',("uniform vec3 oeil;uniform float temps;uniform vec4 pas[8];","uniform vec3 oeil;uniform float temps,monts;uniform vec4 pas[8];"))
un(R+'nature.js',("gy=texture2D(haut,u).r;gd=length(gw-oeil.xz);","gy=texture2D(haut,u).r;gd=length(gw-oeil.xz);if(monts>.5){vec2 pe=vec2(textureLod(haut,u+vec2(.00145,0.),0.).r,textureLod(haut,u+vec2(0.,.00145),0.).r)-gy;q*=(1.-smoothstep(.22,.42,textureLod(ombre,u,0.).b))*(1.-smoothstep(1.,1.7,length(pe)));k.r*=1.-smoothstep(.25,.45,textureLod(ombre,u,0.).b);}"))
# cliffs seen from three sides (no stretched stone), a drier ground: the sky is clear
un(R+'nature.js',("vec2 g=vec2(w.x*.8+w.y*.6,vW.y*1.25)*.17;vec3 r1=mix(texture(mc,vec3(g,6.)).rgb,texture(mc,vec3(w*.13,6.)).rgb,.35);vec3 r2=texture(mr,vec3(g,6.)).xyz;","${ILE===2?'vec3 tn=pow(abs(inverseTransformDirection(normalize(vNormal),viewMatrix)),vec3(5.));tn/=tn.x+tn.y+tn.z;vec2 g1=vec2(w.y,vW.y)*.15,g2=vec2(w.x,vW.y)*.15,g3=w*.15;vec3 r1=texture(mc,vec3(g1,6.)).rgb*tn.x+texture(mc,vec3(g2,6.)).rgb*tn.z+texture(mc,vec3(g3,6.)).rgb*tn.y;r1=mix(r1,(texture(mc,vec3(g1*.23,6.)).rgb*tn.x+texture(mc,vec3(g2*.23,6.)).rgb*tn.z+texture(mc,vec3(g3*.23,6.)).rgb*tn.y),.45);vec3 r2=texture(mr,vec3(g1,6.)).xyz*tn.x+texture(mr,vec3(g2,6.)).xyz*tn.z+texture(mr,vec3(g3,6.)).xyz*tn.y;':'vec2 g=vec2(w.x*.8+w.y*.6,vW.y*1.25)*.17;vec3 r1=mix(texture(mc,vec3(g,6.)).rgb,texture(mc,vec3(w*.13,6.)).rgb,.35);vec3 r2=texture(mr,vec3(g,6.)).xyz;'}"))
un(R+'nature.js',("*smoothstep(.55,.95,humide+wet*.6);col*=1.-.42*dw;","*smoothstep(.55,.95,humide+wet*.6)*mix(1.,smoothstep(.47,.60,n2+(n-.5)*.25),monts);col*=1.-.42*dw;"))
# no green moss on the stones of the snow
un(R+'nature.js',("smoothstep(.34,.74,up.y*.78+(n-.5)*.85+(h-.5)*.35+.06)*${k.toFixed(2)};","smoothstep(.34,.74,up.y*.78+(n-.5)*.85+(h-.5)*.35+.06)*${k.toFixed(2)}${ILE===2?'*(1.-smoothstep(.12,.40,texture2D(blanc,(vW.xz+448.5)/897.).b))':''};"))
un(R+'nature.js',("humide.value=K?.humide??(K?.zom?.62:.42);","humide.value=K?.humide??(K?.zom?.62:uMonts.value?.27:.42);"))
un(R+'nature.js',("uMasque.value=home;humide.value=.42}","uMasque.value=home;humide.value=uMonts.value?.27:.42}"))
un(R+'nature.js',("if(n==='sapin'){if(r<.045)","if(n==='sapin'&&q[5]>7&&uMonts.value)put(r<.05?'arbre_mort':h<.42?'sapin_n1':h<.74?'sapin_n2':'sapin_n3',q);else if(n==='sapin'){if(r<.045)"))
un(R+'nature.js',("if(vMapUv.x<.944)diffuseColor.rgb*=vColor;","if(vMapUv.x<.944){if(vColor.r>2.)diffuseColor.rgb=mix(diffuseColor.rgb*vec3(.72,.82,.86),vec3(.36,.405,.475)*vColor.r*.4,smoothstep(.30,.98,inverseTransformDirection(normalize(vNormal),viewMatrix).y+dot(diffuseColor.rgb,vec3(1.2))-.12)*.82);else diffuseColor.rgb*=vColor;}"))
un(R+'nature.js',("'#include <color_fragment>').replace('#include <normal_fragment_begin>','vec3 normal=normalize(normalize(vNormal)","'#ifdef USE_COLOR\\nif(vColor.r>2.)diffuseColor.rgb=mix(diffuseColor.rgb*vec3(.72,.82,.86),vec3(.36,.405,.475)*vColor.r*.4,smoothstep(.012,.105,dot(diffuseColor.rgb,vec3(.3,.6,.1)))*.80);else diffuseColor.rgb*=vColor;\\n#endif').replace('#include <normal_fragment_begin>','vec3 normal=normalize(normalize(vNormal)"))
un(M,("k.tree&&NAT.teinte(n,x,y)||c","(k.tree?t>7&&uMonts.value?[2.7+.4*Math.sin(x*3.),2.8,3.5]:NAT.teinte(n,x,y):0)||c"))
un(M,("if(top<-6)continue;","if(top<-6&&ILE<2)continue;"))
un(M,("r3=texture2D(on,w*.011+vec2(temps*.004)).xy-.5;","r3=texture2D(on,w*.011+vec2(temps*.004)).xy-.5,r4=texture2D(on,w*.37-vec2(temps*.047,-temps*.034)).xy-.5,r5=texture2D(on,w.yx*.91+vec2(temps*.071,temps*.052)).xy-.5;"))
un(M,("vec2 q=(r1*.55+r2*.75+r3*.8)*mix(","vec2 q=(monts>.5?r1*.20+r2*.13+r3*.07+(r4*.55+r5*.42)*(.65+1.5*clamp(r3.x+r2.y+.3,0.,1.)):r1*.55+r2*.75+r3*.8)*mix("))
if un(M,("{sol:uHaut,on:{value:waves},temps}","{sol:uHaut,on:{value:waves},temps,monts:uMonts}")):
    un(M,("'uniform sampler2D sol,on;uniform float temps;'","'uniform sampler2D sol,on;uniform float temps,monts;'"))
    un(M,("float bord=smoothstep(.42,.05,d","if(monts>.5){c=mix(vec3(.105,.235,.190),vec3(.020,.150,.158),smoothstep(.1,2.8,d));c=mix(c,vec3(.007,.058,.082),smoothstep(2.6,10.,d));}float bord=smoothstep(.42,.05,d"))
un(M,("HALLS={hangar:","HALLS={hall_acier:[[-19.7,-1,-11.7],[19.7,11.1,11.7],.55],poste_radar:[[-5,-.5,-5],[5,3.15,5],.5],hangar:"))
# Snow on the roofs, the rocks and the firs of the heights.
un(M,("    if(/chainlink.*wire/.test(n))ao+=","    if(ILE===2&&kind!=='in'&&kind!=='meuble'){s.uniforms.blanc=uOmbre;s.uniforms.monts=uMonts;head+='uniform sampler2D blanc;uniform float monts;';ao+=`{float q=monts*smoothstep(.40,.75,texture2D(blanc,(vW.xz+448.5)/897.).b)*smoothstep(${leaf?'.05,.75':'.42,.72'},inverseTransformDirection(normal,viewMatrix).y)*smoothstep(${kind==='hall'?hall[1][1].toFixed(1)+','+(hall[1][1]+.3).toFixed(1):/^rock/.test(n)?'-9.,-8.':leaf?'.6,2.6':'2.2,2.5'},vLoc.y);vec3 u=vec3(.37,.415,.49)/max(diffuseColor.rgb,vec3(.004));reflectedLight.directDiffuse*=mix(vec3(1.),u,q);reflectedLight.indirectDiffuse*=mix(vec3(1.),u,q);}`+(n==='Beton'?`{float q=smoothstep(-1.,-3.,vLoc.y),x=vLoc.x,y=-vLoc.y,a=sin(x*1.9+sin(x*.61)*2.6+sin(x*.23)*4.1),c=sin(x*.47+1.7+sin(x*.11)*3.),d=smoothstep(.15,1.,a)*(.45+.55*smoothstep(-.4,.8,c))*smoothstep(0.,5.,y)*(.55+.45*sin(y*.17+x*.31)),e=smoothstep(.03,.0,abs(fract(y/2.5)-.5)-.0)+smoothstep(.012,.0,abs(fract(x/7.)-.5)),w=smoothstep(22.,31.,y+1.6*sin(x*.8));vec3 u=mix(vec3(.30,.285,.255)/max(diffuseColor.rgb,vec3(.04)),vec3(1.),.42)*(1.-.46*d)*(1.-.22*min(e,1.))*mix(vec3(1.),vec3(.50,.56,.42),w)*(.90+.14*sin(x*.13)*sin(y*.21));reflectedLight.directDiffuse*=mix(vec3(1.),u,q);reflectedLight.indirectDiffuse*=mix(vec3(1.),u,q);}`:'')}\n    if(/chainlink.*wire/.test(n))ao+="))
un(M,("+(/chainlink.*wire/.test(n)?'w':'')","+(/chainlink.*wire/.test(n)?'w':'')+(ILE===2&&n==='Beton'?'D':'')"))
un(M,("HOUSE=/^(pont_rail|","HOUSE=/^(digue|viaduc|hall_acier|poste_radar|citerne|gare_[hb]|pylone|pont_rail|"))
un(M,("const c=k.tree||/buisson/.test(n)?","const c=(uMonts.value&&PL.teintes?.[n]?.[t])||(k.tree||/buisson/.test(n))?(uMonts.value&&PL.teintes?.[n]?.[t])||"))
un(M,("if(!/^Feuilles|^Loin|glass/.test(p.m)||k.tree)o.instanceColor=ic","if(ILE===2&&k.tree?/^Feuilles|^Loin/.test(p.m):!/^Feuilles|^Loin|glass/.test(p.m)||k.tree)o.instanceColor=ic"))
ed(M,[
 ("const cranes=PL.grues.map(([x,y,z,a,h])=>{","const cranes=PL.grues.map(g=>{if(g.croc){const p=([x,y,z])=>v3(x,z,-y),s=p(g.sol),n=v3(0,-999,0);return{hook:p(g.croc),stand:s,foot:n,lift:n.clone(),up:n.clone(),h:0,mid:s.clone(),yaw:g.cap*Math.PI/180+Math.PI}}const[x,y,z,a,h]=g;"),
 ("if(y>60&&d.y>=0)break;","if(y>SOL.cime&&d.y>=0)break;"),
 ("const ISLE={H,chunks,","for(const[i,d]of(PL.dalles??[]).entries()){await slab(d,fixed,i);fixed.children.at(-1).renderOrder=.5}\nif(ILE===2){await villages({A,skinOf,terrain,road,build,tex,material,extra:fixed,shot},PL,phone);fusion(fixed);C4=carreaux(chunks,fixed)}if(ILE===2)fixed.add(lointain(bytes,{uC:NAT.uC,uR:NAT.uR,sol:uSol,ombre:uOmbre,phone}));\nconst ISLE={H,chunks,"),
 ("visible(true);return null}","uMonts.value=ILE===2?1:0;visible(true);return null}"),
 ("ISLE.keep??=cranes.slice();visible(false);","ISLE.keep??=cranes.slice();visible(false);uMonts.value=0;"),
])
# Its own air: the word « ile » of the table is the map that is in place.
tous(R+'air.js',[
 ("import {bytes,picture} from './monde.js';","import {bytes,picture} from './monde.js';\nimport {ILE,AIR2} from './iles.js';"),
 ("film:{...JOUR.film,...DE[k][1].film}};","film:{...JOUR.film,...DE[k][1].film}};\nif(ILE===2)AIRS.ile={...JOUR,...AIR2};"),
])
# Fewer draws (economie.js): thin parts far away, squares of ground by four.
tous(M,[
 ("let loin=1e9;\nlet D=","let loin=1e9,C4=null;\nlet D="),
 ("o.frustumCulled=false;o.receiveShadow=l!=='in'","if(ILE===2&&/^(far|loin)$/.test(l))o.userData.vu=portee(p,a.bin);o.frustumCulled=false;o.receiveShadow=l!=='in'"),
 ("function flush(k){","function flush(k,dm=0){"),
 ("m.visible=L.n>0}if(L.n)","m.visible=L.n>0&&!(m.userData.vu<dm)}if(L.n)"),
 ("l.object.visible=i===s)}","l.object.visible=i===s)}if(!here)C4?.();"),
 ("for(const k of kinds){for(const L of k.layers)L.n=0;const near=","for(const k of kinds){let dm=1e9;for(const L of k.layers)L.n=0;const near="),
 ("else add(G&&d-r>far2?G:F,k,i);if(","else{add(G&&d-r>far2?G:F,k,i);if(d-r<dm)dm=d-r}if("),
 ("    flush(k)}}\n/** All that","    flush(k,dm/zoom)}}\n/** All that"),
])
# ---------- The game ----------
tous(R+'jeu.js',[
 ("import {world,bytes,PRUDENT,picture,v3,SUN,FOG} from './monde.js';","import {world,bytes,PRUDENT,picture,v3,SUN,FOG} from './monde.js';\nimport {ILE,ILES,SOL,fichier,oublie,retour,va,hasard,autre} from './iles.js';\nimport {flotte} from './economie.js';"),
 ("Object.assign(c,{left:-462,right:462,top:345,bottom:-345,near:60,far:1200})","Object.assign(c,{...SOL.ombre,near:60,far:1200})"),
 ("{left:-88,right:88,top:72,bottom:-72}:{left:-462,right:462,top:345,bottom:-345}","{left:-88,right:88,top:72,bottom:-72}:SOL.ombre"),
 ("const VERSION=['placements.json','butin.json','portes.json'].map(n=>bytes(n).length).join('.')+'-6';","const VERSION=[1,2].flatMap(i=>['placements.json','butin.json','portes.json'].map(n=>F[fichier(n,i)]?bytes(fichier(n,i)).length:0)).join('.')+'-6';oublie();"),
 ("sun.shadow.normalBias=phone?.22:.09}","sun.shadow.normalBias=phone?.22:SOL.biais}"),
 ("id?.035:phone?.22:.09;","id?.035:phone?.22:SOL.biais;"),
 ("-plane.d.z*o,165,-plane.d.z*520","-plane.d.z*o,SOL.ciel,-plane.d.z*520"),
 ("function land(x=30,z=-61,a=3.1)","function land(x=SOL.depart[0],z=SOL.depart[1],a=SOL.depart[2])"),
 ("if(steep>4&&!wet)","if(steep>(W.here?4:SOL.pente)&&!wet)"),
 ("CARTES.find(k=>k.id===id).t:'L’Île'","CARTES.find(k=>k.id===id).t:ILES[ILE].t"),
 ("version:VERSION,","version:VERSION,ile:ILE,va,"),
 (":'L’Île',p:[k?.s",":ILES[ILE].t,p:[k?.s"),
 ("const MENU=menus({","const MENU=menus({ile(i){const r=NET.room,s=r&&r.etat!=='rien';if(s&&!r.hote){MENU.dit?.('C’est l’hôte de ta salle qui choisit la map');return}hasard(i===0);if(!i||i===ILE){MENU.draw();return}s?NET.ile(i):va(i)},tirage(m){const r=NET.room,s=r&&r.etat!=='rien',i=s&&!r.hote?0:autre();if(i)s?NET.ile(i):va(i,{lance:m});return!!i},"),
 ("const parked=[];","const FLOTTE=flotte(scene,cars);const parked=[];"),
 ("for(const c of cars){const d=c.p.distanceTo(e);c.o.visible=d<700;","FLOTTE.debut();for(const c of cars){const d=c.p.distanceTo(e);c.o.visible=d<700;"),
 ("c.far.visible=!c.near.visible;c.blob.visible=d<160}","c.far.visible=!c.near.visible;c.blob.visible=d<160;if(c.o.visible&&c.far.visible&&FLOTTE.prend(c))c.o.visible=false}FLOTTE.fin();"),
 # Nobody leaves the second map: beyond its edge there is only a picture of mountains.
 ("const n=Math.max(1,Math.ceil(dt*(mode==='sol'?100:60)));","if(SOL.bord&&!W.here&&mode!=='avion'){const q=ride?ride.p:body.start,b=SOL.bord,X=clamp(q.x,-b,b)-q.x,Z=clamp(q.z,-b,b)-q.z;if(X||Z){if(ride){q.x+=X;q.z+=Z}else body.translate(t1.set(X,0,Z))}}const n=Math.max(1,Math.ceil(dt*(mode==='sol'?100:60)));"),
 ("  mp.translate(u(x),u(z));mp.rotate(-yaw);const a=small?","  if(!small&&big){mp.textAlign='center';mp.textBaseline='middle';mp.lineJoin='round';mp.font='700 17px Cz,Arial';for(const[n,X,Y]of W.PL.noms??[]){mp.lineWidth=4;mp.strokeStyle='rgba(6,10,12,.82)';mp.fillStyle='#f4f1e6';mp.strokeText(n,u(X),u(-Y)-15);mp.fillText(n,u(X),u(-Y)-15)}}\n  mp.translate(u(x),u(z));mp.rotate(-yaw);const a=small?"),
 ("MENU.draw();$('menu').style.display='block';cz.ready=true;requestAnimationFrame(loop);","MENU.draw();$('menu').style.display='block';cz.ready=true;requestAnimationFrame(loop);{const r=retour();if(r?.ou&&!C.isNew)MENU.go(r.ou);if(r?.lance&&!C.isNew)setTimeout(()=>{if(started||BR.G.on)return;begin(r.lance);if(!phone)resume()},Math.max(1300,4300-performance.now()));if(r?.hote)NET.rouvre(r.hote);if(r?.code)NET.patient=performance.now()+9e4}"),
])
tous(R+'regles.js',[
 ("import {EN,signe} from './atouts.js';","import {EN,signe} from './atouts.js';\nimport {ILE,SOL} from './iles.js';"),
 ("c.compte.a.zones??={}","c.compte.a[ILE===2?'zones2':'zones']??={}"),
 ("wall.scale.set(z.r,95,z.r)","wall.scale.set(z.r,SOL.mur,z.r)"),
])
# The last circle closes completely in half a minute: without it four or five bots that run from the gas stay alive in it for ever, and who watches never sees the end (seen on both maps).
if lu(R+'regles.js').count("if(G.end){outside(dt);return}")==1: ed(R+'regles.js',[("if(G.end){outside(dt);return}","if(G.end){G.zone.r=Math.max(0,G.zone.r-dt*.05);outside(dt);return}")])
# The zone never ends against the edge one cannot pass.
tous(R+'fins.js',[
 ("/** The places: dry,","import {SOL} from './iles.js';\n/** The places: dry,"),
 ("if(y<1.8)continue;","if(y<1.8||SOL.bord&&Math.max(Math.abs(X),Math.abs(Z))>SOL.bord-34)continue;"),
])
tous(R+'ia.js',[
 ("import {steps} from './pas.js';","import {steps} from './pas.js';\nimport {ILE,sentiers} from './iles.js';"),
 ("let N=448,CS=2,O=448,isle=null,main=null;","let N=448,CS=2,O=448,isle=null,main=null,whole=null,barre=null;"),
 ("if(W.terrain(x,z)<-.7&&W.floor(x,z,9)<.5)wall[i]=1}","if(W.terrain(x,z)<-.7&&W.floor(x,z,200)<.5)wall[i]=1;/* the cliffs of the second map */else if(ILE===2&&Math.hypot(W.terrain(x+1,z)-W.terrain(x-1,z),W.terrain(x,z+1)-W.terrain(x,z-1))>2.5&&W.floor(x,z,200)<W.terrain(x,z)+.3)wall[i]=1}"),
 ("/** From one place to its neighbour (o:","if(ILE===2){main=whole=sentiers(W,body,wall,bar,N,X,Z,ix);barre=bar.slice()}\n/** From one place to its neighbour (o:"),
 ("if(/^(quai|heliport|perron|","if(/^(digue|viaduc|halle_peage|grue_quai|jetee|tuyaux_haut|pylone|mat_tyro|quai|heliport|perron|"),
 ("wall.set(isle);main=null}bar.set(barIle);return}","wall.set(isle);main=whole}bar.set(barre??barIle);return}"),
])
tous(R+'vie.js',[("return{cx:[300,-150,40,-300][h],cz:[150,-290,330,-60][h],","const[X,Y]=(W.PL.mouettes??[[300,-150],[-150,290],[40,-330],[-300,60]])[h];return{cx:X,cz:-Y,")])
# ---------- The menu ----------
tous(R+'menu.js',[
 ("function royale(){","function royale(){const deux=choix(url,!!groupe());"),
 ("les bornes violettes de l’Île l’améliorent","les bornes violettes l’améliorent"),
 ("contrats:'À l’Île, au téléphone',caisses:'À l’Île',kills:'À l’Île ou en multijoueur'","contrats:'Battle Royale, au téléphone',caisses:'En Battle Royale',kills:'Battle Royale ou multijoueur'"),
 ("duel:'À l’Île, quand tu tombes',top10:'À l’Île'","duel:'Battle Royale, quand tu tombes',top10:'En Battle Royale'"),
 ("vehicule:'À l’Île'}","vehicule:'En Battle Royale'}"),
 ("<p class=\"inf\">La zone finit à <b>120 endroits</b> différents.<br><b>25 éliminations</b> sans mourir : la <b>nuke</b>.</p></div><div class=\"droit\">${bilan()}${jours()}</div><div class=\"mcs\"><button data-mode=\"solo\"","${deux?'':'<p class=\"inf\">La zone finit à <b>120 endroits</b> différents.<br><b>25 éliminations</b> sans mourir : la <b>nuke</b>.</p>'}</div><div class=\"droit\">${bilan()}${jours()}</div>${deux}<div class=\"mcs\"><button data-mode=\"solo\""),
 ("im('menu_ile.webp')||im('carte.webp')","im(ILE===2?'ile_2.webp':'menu_ile.webp')||im('carte.webp')"),
 ("'Chacun pour soi, entre vous':'L’Île · 60 joueurs'","'Chacun pour soi, entre vous':ILES[ILE].t+' · 60 joueurs'"),
 (" if(d.mode)mode=d.mode;"," if(d.ile){c.ile(+d.ile);return}if(d.mode)mode=d.mode;"),
 (" last=null;venu=tab;mine();if(r){"," last=null;venu=tab;mine();if(tab==='br'&&c.tirage(m))return;if(r){"),
 ("return{back,manette,url,pause,","return{back,manette,url,dit:say,pause,"),
])
s=open(R+'menu.js',encoding='utf8').read(); i=s.index('import '); open(R+'menu.js','w',encoding='utf8').write(s[:i]+"import {ILE,ILES,choix} from './iles.js';\n"+s[i:])
tous(R+'style.js',[("import {bytes} from './monde.js';","import {bytes} from './monde.js';\nimport {STYLE} from './iles.js';"),("export const CSS=RAW.replace(","export const CSS=(RAW+STYLE).replace(")])
# ---------- A room of friends: the map of the host counts for all ----------
tous(R+'reseau.js',[
 ("a:R.ami?1:0,j:","a:R.ami?1:0,i:g.ile??1,j:"),
 ("function told_(r){if(!r)return;","function told_(r){if(!r)return;if(/^(duo|versus)$/.test(r.m)&&r.i&&r.i!==(g.ile??1)&&r.k&&r.e!=='partie'){if(hostLink)hubb.send({k:'charge'},hostLink);g.va(r.i,{code:r.k});return}if(/^(duo|versus)$/.test(r.m)&&r.i&&r.i!==(g.ile??1)){quitterSalon('Cette salle joue sur l’autre map.');return}"),
 ("  case'oui':if(R.etat!=='partie')","  case'charge':R.absent={n:j.nom,t:performance.now()};break;\n  case'oui':if(R.etat!=='partie')"),
 (" switch(o.k){case'salle':told_(o.r);break;"," switch(o.k){case'salle':told_(o.r);break;case'ile':g.va(o.i,{code:o.c});break;"),
 ("R.message=nom+' est arrivé';","if(R.absent?.n===nom)R.absent=null;R.message=nom+' est arrivé';"),
 ("const lancer=()=>{if(R?.host&&R.mode&&R.etat!=='partie'){","/** The host goes to the other map: the guests load it too, and everybody meets again in the same room. */\nfunction ile(i){const c=R?.host&&R.prive?R.code:'';const L=c?R.J.filter(j=>j.link).map(j=>j.link):[];if(L.length)hubb.send({k:'ile',i,c},L);setTimeout(()=>g.va(i,{hote:c}),c?300:0)}\nconst rouvre=code=>creer({mode:'',ami:true,code});\nconst lancer=()=>{if(R?.host&&R.absent&&performance.now()-R.absent.t<9e4){R.message=R.absent.n+' charge ta map, encore un instant…';publish();return}if(R?.host&&R.mode&&R.etat!=='partie'){"),
 ("mode='survie',ami=false}={}){if(!prive)","mode='survie',ami=false,code=''}={}){if(!prive)"),
 ("for(let i=0;i<4;i++){const c=Array.from(crypto","for(let i=0;i<(code?12:4);i++){if(i&&code)await new Promise(r=>setTimeout(r,1500));const c=code&&i<11?code:Array.from(crypto"),
 ("creer,rejoindre,chercher,","creer,rejoindre,chercher,ile,rouvre,"),
 ("'non','salle','oui',","'non','salle','ile','charge','oui',"),
 ("come(c){e.style.display='block';rejoindre(c)}","async come(c){e.style.display='block';while(!await rejoindre(c)&&performance.now()<(N.patient??0)&&!R){say('Ton ami charge la map, on réessaie…');await new Promise(r=>setTimeout(r,3000))}}"),
])
un(R+'LISEZMOI.md',("Si les murs d'une maison changent","""La deuxième map, Montambre (choisie dans le menu, voir `iles.js`) : `plan_2.py` (dessin) ; `terrain_2.py nu`, puis `plan_2.py` encore (les maisons sur un sol connu) et `terrain_2.py` ; `objets_2.py` (barrage, viaduc, grues, voie : `formes_2.py`, `voie_2.py`) ; `placer_2.py` ; `horizon.py` (montagnes du fond, lues par `horizon.js`). Ses fichiers finissent par `_2`.

Si les murs d'une maison changent"""))
