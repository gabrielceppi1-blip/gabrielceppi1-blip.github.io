// Les 45 armes, image par image à 60 i/s, sans dessin : visée, recul, retour, éclair, croix, clic trop tôt. Une ligne JSON par arme dans SORTIE.
const fs=require('fs');module.exports=async({p,say,attend,pause,E_})=>{
await p.evaluate(()=>cz.begin('mme',undefined,'quai7'));await pause(900);if(!await attend(()=>cz.BR.G.on&&document.getElementById('charge').style.display==='none',400000))return say('PAS DE PARTIE');
await p.evaluate(()=>{cz.manual=true;cz.free=true;cz.BR.G.safe=9999;for(let j=0;j<200;j++)cz.tick(1/30);cz.AI.S.fige=true;const A=cz.AI;for(let j=A.actors.length;j--;)if(A.actors[j]!==A.player)A.actors.splice(j,1);const s=cz.state;window.OU_=[s.x,s.y,s.z];
 window.IM_=(n=1,f)=>{for(let j=0;j<n;j++){cz.BR.G.hp=100;cz.BR.G.safe=9;cz.tick(1/60);cz.draw(1/60,performance.now());if(f)f(j)}};const K=cz.composer;window.REN_=K.render;K.render=()=>{cz.camera.updateMatrixWorld()}});
const N=await p.evaluate(()=>cz.arms.filter(a=>!a.none&&a.size).map(a=>a.n)),L=[];
for(const n of N){const r=await p.evaluate(n=>{try{const D=180/Math.PI,a=cz.arms.find(x=>x.n===n),k=cz.keys,cam=cz.camera,V=document.getElementById('viseur'),fl=cz.hands.children.find(o=>o.material?.uniforms?.f&&o.material.uniforms.g)||null,o={n,wait:a.wait};
 const rang=()=>{k.M0=k.M2=0;k.KeyW=k.ShiftLeft=0;cz.go(...OU_);cz.look(0,0);a.ammo=a.size};cz.take(cz.arms.indexOf(a));rang();IM_(70);a.ammo=a.size;o.fov=+cam.fov.toFixed(1);o.croix=V.style.width;
 // visée
 const f0=cam.fov;k.M2=1;let F=[];IM_(45,()=>F.push(cam.fov));const f1=F[F.length-1];o.zoom=+(Math.tan(f0/2/D)/Math.tan(f1/2/D)).toFixed(2);if(o.zoom>1.02)o.entre=Math.round((F.findIndex(f=>(f0-f)/(f0-f1)>.97)+1)*16.7);
 // rafale en visée : 10 coups, ou jusqu'au bout du chargeur
 cz.look(0,0);IM_(20);a.ammo=a.size;const but=Math.min(10,a.size),P=[],R=[],am=[],E=[];let clic=0;const y0=cam.rotation.x;let j=0,tirs=0;for(;j<600&&tirs<but;j++){k.M0=a.auto?1:(clic=!clic,clic?1:0);const m=a.ammo;IM_(1);P.push((cam.rotation.x-y0)*D);R.push(cam.rotation.z*D);if(a.ammo<m){tirs++;am.push(j)}if(fl)E.push(fl.visible?+fl.material.uniforms.f.value.toFixed(2):0)}k.M0=0;const fin=P[P.length-1];let haut=fin;const Q=[];IM_(50,()=>{Q.push((cam.rotation.x-y0)*D);R.push(cam.rotation.z*D);if(fl)E.push(fl.visible?+fl.material.uniforms.f.value.toFixed(2):0)});haut=Math.max(fin,...Q);
 o.pas=am.length>1?Math.round((am[am.length-1]-am[0])/(am.length-1)*16.7):0;o.saut=+Math.max(...P.map((v,i)=>i?v-P[i-1]:v)).toFixed(3);o.avant=am.length>2?+(am.slice(1).reduce((s,i)=>s+(P[i-1]??0),0)/(am.length-1)).toFixed(3):0;/* hauteur moyenne de l'oeil au moment où part chaque balle, à partir de la 2e */o.haut=+haut.toFixed(2);o.apres250=+Q[15].toFixed(2);o.apres800=+Q[49].toFixed(2);o.eclair=[Math.max(0,...E.slice(am[0],am[0]+1)),E.slice(am[0],am[0]+Math.max(2,(am[1]??am[0]+12)-am[0])).filter(v=>v>0).length];
 // sortie de visée
 F=[];k.M2=0;IM_(40,()=>F.push(cam.fov));if(o.zoom>1.02)o.sort=Math.round((F.findIndex(f=>(f-f1)/(f0-f1)>.97)+1)*16.7);
 // tir sans viser, croix
 rang();IM_(60);a.ammo=a.size;k.M0=1;let c=0,s=0;IM_(20,()=>{c=Math.max(c,parseFloat(V.style.width)||0)});k.M0=0;o.croixtir=c;rang();IM_(60);
 // clic 100 ms trop tôt (armes au coup par coup)
 if(!a.auto&&a.size>1&&a.wait>.11){a.ammo=a.size;k.M0=1;IM_(2);k.M0=0;const b=a.ammo,t=Math.max(1,Math.round((a.wait-.10)*60)-2);IM_(t);k.M0=1;IM_(3);k.M0=0;IM_(20);o.tot=b-a.ammo}
 rang();IM_(5);if(![cam.rotation.x,cam.fov,cz.hands.position.x].every(Number.isFinite))o.err='pas un nombre';return o}catch(e){return{n,err:e.message+' '+(e.stack||'').split('\n')[1]}}},n);L.push(r);if(r.err)say(n,r.err)}
// marche et course : roulis, croix
const M=await p.evaluate(()=>{const D=180/Math.PI,k=cz.keys,a=cz.arms.find(x=>x.n==='M4A1'),o={};cz.take(cz.arms.indexOf(a));for(const[t,q]of[['marche',{KeyW:1}],['course',{KeyW:1,ShiftLeft:1}]]){cz.go(...OU_);cz.look(0,0);IM_(30);Object.assign(k,q);let R=[],v=0,c=0;IM_(110,j=>{if(j>25){R.push(cz.camera.rotation.z*D);v=Math.max(v,Math.hypot(cz.speed.x,cz.speed.z));c=Math.max(c,parseFloat(document.getElementById('viseur').style.width)||0)}});k.KeyW=k.ShiftLeft=0;const m=R.reduce((a,b)=>a+b)/R.length;o[t]={vitesse:+v.toFixed(1),roulis:+Math.sqrt(R.reduce((s,x)=>s+(x-m)**2,0)/R.length).toFixed(3),croix:c}}return o});
say('déplacement',JSON.stringify(M));fs.writeFileSync(E_.SORTIE,JSON.stringify({armes:L,M},null,0));say('armes',L.length,'ratées',L.filter(o=>o.err).length);
await p.evaluate(()=>{cz.composer.render=REN_;cz.AI.S.fige=false;cz.manual=false;cz.free=false;cz.quit()});await pause(2500);await p.evaluate(()=>{if(cz.mode!=='menu')cz.quit()});await pause(2500)};
