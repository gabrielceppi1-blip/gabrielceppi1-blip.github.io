// Odd bodies must never stop a shot: no movement yet, places that are not numbers, an unknown kind, a crowd in one place.
import * as T from 'three';import{D,raw,NB,kinds,charge,acteur}from'./commun.mjs';import{charpente,cible}from'../neuf/touche.js';
for(const k in D.gens)charge(k);const C=charpente({raw,NB,kinds}),PP={corps:n=>kinds[n]??kinds.soldat,osLoin:C.os,clips:D.clips,formes:C.mesure,kinds:[]},actors=[],{hit}=cible({PP,actors,S:{},phone:false}),V=(x,y,z)=>new T.Vector3(x,y,z),ray=(o,b)=>({origin:o,direction:b.clone().sub(o).normalize()});
const bon=acteur('soldat','vise',.3,{z:-10});let ok=0,n=0;const v=(t,c)=>{n++;if(c)ok++;else console.log('RATÉ',t)};
actors.push(acteur('soldat','vise',.1,{x:NaN,z:-5}),{...acteur('soldat','vise',.1,{z:-4}),clip:'',f1:0,f2:0},acteur('inconnu','vise',.2,{x:3,z:-6}),bon);
v('PP.os existe',typeof PP.os==='function');const M=new T.Matrix4;PP.os(bon,5,M);const tete=V(0,1.70,-.03).applyMatrix4(M);actors.splice(1,1);const h=hit(ray(V(0,1.6,0),tete));v('la tête de celui qui est derrière un corps sans place',h?.a===bon&&h.head&&h.part==='tete'&&h.poids===1&&h.haut===.95);
v('distance au bord de la tête',h&&Math.abs(h.d-tete.distanceTo(V(0,1.6,0)))<.25&&h.d<tete.distanceTo(V(0,1.6,0)));v('trop loin',!hit(ray(V(0,1.6,0),tete),5));v('celui qu’on saute',!hit(ray(V(0,1.6,0),tete),900,bon));
bon.hidden=true;v('caché',!hit(ray(V(0,1.6,0),tete)));bon.hidden=false;bon.alive=false;v('mort',!hit(ray(V(0,1.6,0),tete)));bon.alive=true;bon.ally=true;v('allié',!hit(ray(V(0,1.6,0),tete)));bon.ally=false;
v('d’en haut',hit(ray(V(0,30,-10.05),V(0,0,-10.05)))?.a===bon);v('du dedans',hit({origin:V(0,1.25,-10),direction:V(0,0,-1)})?.d===0);v('par derrière',!hit({origin:V(0,1.6,0),direction:V(0,0,1)}));
const pied=hit(ray(V(0,1.6,0),V(-.17,.05,-10)));v('le pied ou rien',!pied||/pied|mollet/.test(pied.part));for(const k in D.gens){const c=/chien/.test(k)?'c_repos':k==='behemoth'?'b_repos':k==='colosse'?'m_repos':'z_repos',a=acteur(k,c,.2,{x:60,z:0,size:1.4});actors[0]=a;PP.os(a,k==='chien'?4:5,M);const f=C.mesure(k).L.find(f=>f.tete),p=V(...f.c).applyMatrix4(M);v('tête de '+k,hit(ray(V(60,p.y+.4,-8*1.4),p))?.head)}
console.log(ok+' / '+n);
