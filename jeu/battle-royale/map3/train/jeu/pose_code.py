"""pose_code.py : va-et-vient. Repart des deux fichiers du depot (lecture seule) et ecrit les copies modifiees ici. Sans rail.boucle===false, rien ne change."""
import os
J='/home/user/gabrielceppi1-blip.github.io/jeu/battle-royale/code/';I=os.path.dirname(os.path.abspath(__file__))+'/'
def remplace(f,L):
    t=open(J+f,encoding='utf8').read()
    for a,b in L: assert t.count(a)==1,(f,t.count(a),a[:70]);t=t.replace(a,b)
    open(I+f,'w',encoding='utf8').write(t)
remplace('m2j_horaire.js',[
 ("milieu=48}={}){const N=L.length-1,G=[...gares].map(g=>(g+milieu)%N).sort((a,b)=>a-b),","milieu=48,navette=false,bout=25}={}){if(navette)return aller_retour(L.length-1,gares,V,{frein,elan,tient,milieu,bout});const N=L.length-1,G=[...gares].map(g=>(g+milieu)%N).sort((a,b)=>a-b),"),
 ("d=((G[(i+1)%G.length]-a)%N+N)%N||N;S.push({t,a,k:'arret',T:tient,i});t+=tient;","d=((G[(i+1)%G.length]-a)%N+N)%N||N,h=typeof tient==='function'?tient(i):tient;S.push({t,a,k:'arret',T:h,i});t+=h;"),
])
open(I+'m2j_horaire.js','a',encoding='utf8').write("""
/** A line with two ends: the way there and back is one turn twice as long, folded in two. Same answers as above, in metres of the line; sens: 1 there, -1 back (at a station: the way it will leave). */
function aller_retour(N,gares,V,{frein,elan,tient,milieu,bout}){const F=[...gares].map(g=>g+milieu).sort((a,b)=>a-b),n=F.length,A=F[0],D=F[n-1]-A,plie=m=>A+(m<=D?m:2*D-m),
 H=horaire({length:2*D+1},[...F.map(g=>g-A),...F.slice(1,-1).reverse().map(g=>2*D-g+A)],V,{frein,elan,milieu:0,tient:i=>i%(n-1)?tient:bout}),gare=i=>i<n?i:2*n-2-i;
 return{...H,N,G:F,ou:u=>plie(H.ou(u)),sens:u=>{const m=H.ou(u);return m<D?1:-1},prochaine:u=>{const p=H.prochaine(u);return{...p,i:gare(p.i)}}}}
""")
remplace('m2j_train.js',[
 ("H=horaire(L,W.PL.rail.gares.map(g=>near(g.x,g.y)),SPEED);","NAV=W.PL.rail.boucle===false,H=horaire(L,W.PL.rail.gares.map(g=>near(g.x,g.y)),SPEED,NAV?{navette:true,tient:12}:{}),recule=()=>NAV&&H.sens(u0)<0;") if False else
 ("const H=horaire(L,W.PL.rail.gares.map(g=>near(g.x,g.y)),SPEED);","/* a line with two ends (rail.boucle false): there, then back with the engine pushing */const NAV=W.PL.rail.boucle===false,H=horaire(L,W.PL.rail.gares.map(g=>near(g.x,g.y)),SPEED,NAV?{navette:true,tient:12}:{}),recule=()=>NAV&&H.sens(u0)<0;"),
 ("const at=(s,o)=>{s=((s%N)+N)%N;","const at=(s,o)=>{s=NAV?clamp(s,0,N-.001):((s%N)+N)%N;"),
 ("feu(cars[0].o,x,2.02,-6.52,new T.Color(1.6,1.35,.95),1.1);feu(cars.at(-1).o,x*1.35,1.75,cars.at(-1).h-.02,new T.Color(1.5,.12,.06),.34)}","FEUX.push([feu(cars[0].o,x,2.02,-6.52,BLANC.clone(),1.1),feu(cars.at(-1).o,x*1.35,1.75,cars.at(-1).h-.02,ROUGE.clone(),.34)])}\n/* going back, the white lamps are at the other end */let feux=false;const phares=r=>{if(r===feux)return;feux=r;for(const[a,b]of FEUX){a.material.color.copy(r?ROUGE:BLANC);a.scale.setScalar(r?.34:1.1);b.material.color.copy(r?BLANC:ROUGE);b.scale.setScalar(r?1.1:.34)}};"),
 ("for(const x of[-.92,.92]){","const FEUX=[],BLANC=new T.Color(1.6,1.35,.95),ROUGE=new T.Color(1.5,.12,.06);for(const x of[-.92,.92]){"),
 ("const devant=q=>{const d=((q-s)%N+N)%N;return d<110?d:N-d<LONG+6?0:9999}","/* metres from the leading end to q, below 0 once it is reached */const av=q=>NAV?recule()?s-LONG-q:q-s:((q-s)%N+N)%N,devant=q=>{const d=av(q);return d>=0&&d<110?d:(NAV?d<0?-d:1e9:N-d)<LONG+6?0:9999}"),
 ("const i=CRI.findIndex(q=>{const d=((q-s)%N+N)%N;return d>88&&d<104})","const i=CRI.findIndex(q=>{const d=av(q);return d>88&&d<104})"),
 ("d=((e-s)%N+N)%N;if(d>4&&d<95","d=av(e);if(d>4&&d<95"),
 ("  roule(eye);\n","  roule(eye);phares(recule());\n"),
 ("const c=cars[0],x=a.x-c.p.x,z=a.z-c.p.z,f=-Math.sin(c.yaw)*x-Math.cos(c.yaw)*z,","const v=recule(),c=v?cars.at(-1):cars[0],x=a.x-c.p.x,z=a.z-c.p.z,f=(v?-1:1)*(-Math.sin(c.yaw)*x-Math.cos(c.yaw)*z),"),
])
print('code pose')
