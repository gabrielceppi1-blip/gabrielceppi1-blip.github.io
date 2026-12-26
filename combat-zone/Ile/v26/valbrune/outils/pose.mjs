// pose.mjs TABLE... : places new houses on maps from a short table; checks by program; writes neuf/pose_data.js.
// Read only on the code base and data. Table syntax: see PASSAGE.md.
import fs from 'fs';import path from 'path';import os from 'os';
const S='/tmp/claude-0/s/676820219990/scratchpad',ICI=S+'/v26/valbrune',BASE=process.env.BASE??S+'/v25/Final25',DATA=S+'/plus25';
// ---------- inventory: every object of the data, with what placing needs ----------
const A={};for(const D of[DATA,ICI+'/data'])for(const f of fs.readdirSync(D).filter(f=>f.endsWith('.json')).sort()){let d;try{d=JSON.parse(fs.readFileSync(D+'/'+f))}catch{continue}for(const[n,a]of Object.entries(d?.assets??{}))if(!A[n]||f.startsWith('plus_'))A[n]={...a,f:f.slice(0,-5),dir:D}}
// walls drawn by ville25.js
A.murette_v={parts:{near:[{mn:[-1.5,-.23,-.7],sz:[3,.46,1.78],i:300}]},f:'ville25'};
const bin=f=>{for(const D of[ICI+'/data',DATA])if(fs.existsSync(D+'/'+f+'.bin'))return D+'/'+f+'.bin'};
const boite=k=>{const a=A[k];if(!a?.parts)return null;const N=a.parts.near??a.parts.far??[];if(!N.length)return a.pied?[...a.pied,0,3]:null;const mn=[0,1,2].map(i=>Math.min(...N.map(p=>p.mn[i]))),mx=[0,1,2].map(i=>Math.max(...N.map(p=>p.mn[i]+p.sz[i])));return a.pied?[...a.pied,mn[2],mx[2]]:[mn[0],mn[1],mx[0],mx[1],mn[2],mx[2]]};
const tmp=fs.mkdtempSync(os.tmpdir()+'/pose-');
async function carte(file,id){const t=path.join(tmp,id+'.mjs');fs.writeFileSync(t,fs.readFileSync(BASE+'/'+file,'utf8'));const M=await import(t);return M.default?.id===id?M.default:(M.default??M.CARTES).find(k=>k.id===id)}
// ---------- geometry ----------
const R=Math.PI/180,rot=(x,y,d)=>[x*Math.cos(d*R)-y*Math.sin(d*R),x*Math.sin(d*R)+y*Math.cos(d*R)];
const monde=(o,x,y)=>{const[u,v]=rot(x*(o.s??1),y*(o.s??1),o.d);return[o.x+u,o.y+v]};
const rect=(o,b,g=0)=>[[b[0]-g,b[1]-g],[b[2]+g,b[1]-g],[b[2]+g,b[3]+g],[b[0]-g,b[3]+g]].map(p=>monde(o,...p));
const sat=(P,Q)=>{for(const L of[P,Q])for(let i=0;i<L.length;i++){const a=L[i],b=L[(i+1)%L.length],n=[a[1]-b[1],b[0]-a[0]],p=P.map(q=>q[0]*n[0]+q[1]*n[1]),r=Q.map(q=>q[0]*n[0]+q[1]*n[1]);if(Math.max(...p)<=Math.min(...r)||Math.max(...r)<=Math.min(...p))return false}return true};
const dedans=(P,x,y)=>{let s=false;for(let i=0,j=P.length-1;i<P.length;j=i++){const[a,b]=P[j],[c,e]=P[i];if((b>y)!==(e>y)&&x<(a-c)*(y-e)/(b-e)+c)s=!s}return s};
const dseg=(p,a,b)=>{const dx=b[0]-a[0],dy=b[1]-a[1],t=Math.max(0,Math.min(1,((p[0]-a[0])*dx+(p[1]-a[1])*dy)/(dx*dx+dy*dy||1)));return Math.hypot(p[0]-a[0]-dx*t,p[1]-a[1]-dy*t)};
const dpoly=(P,x,y)=>dedans(P,x,y)?0:Math.min(...P.map((a,i)=>dseg([x,y],a,P[(i+1)%P.length])));
const COTE={s:-90,n:90,e:0,w:180},VERS={s:-90,n:90,e:0,o:180,w:180};
const nom=k=>A[k]?k:A['maison_'+k]?'maison_'+k:A['boutique_'+k]?'boutique_'+k:k;
// ---------- the table ----------
function lit(file){const T={carte:'',fichier:'',R:[],P:[],V:[],S:[],loin:[],X:[],garde:[],D:[],C:[],arbres:0,buissons:0,semis:null,terre:null,air:null,etat:{}};for(const l of fs.readFileSync(file,'utf8').split('\n')){const v=l.replace(/#.*/,'').trim().split(/\s+/);if(!v[0])continue;const[c,...a]=v,pts=L=>L.map(p=>p.split(',').map(Number));
 if(c==='carte'){T.carte=a[0];T.fichier=a[1]}else if(c==='R')T.R.push({old:a[0],ox:+a[1],oy:+a[2],k:nom(a[3]),face:a[4],etat:a[5]??'intacte'});else if(c==='M')T.R.push({k:nom(a[0]),ox:+a[1],oy:+a[2],face:a[3],etat:a[4]??'intacte'});else if(c==='O')T.X.push({k:a[0],x:+a[1],y:+a[2]});else if(c==='P')T.P.push({k:a[0],x:+a[1],y:+a[2],d:+(a[3]??0)});else if(c==='V')T.V.push({l:+a[0],t:[+a[1],+a[2]],pts:pts(a.slice(3))});else if(c==='S')T.S.push({t:+a[0],pts:pts(a.slice(1))});else if(c==='D')T.D.push([a[0],...a.slice(1).map(Number)]);else if(c==='C')T.C.push({rue:+a[0],cote:a[1],sortes:a.slice(2)});else if(c==='arbres')T.arbres=+a[0];else if(c==='buissons')T.buissons=+a[0];else if(c==='semis')T.semis=a.map(v=>{const[k,n]=v.split(':');return[k,+n]});else if(c==='terre')T.terre=+a[0];else if(c==='loin')T.loin.push(a.map(nom));else if(c==='air')T.air=JSON.parse(l.slice(l.indexOf('{')))}return T}
const OUT={},rapport=[];const dit=s=>{rapport.push(s);console.log(s)};
for(const table of process.argv.slice(2)){
const T=lit(table),K=await carte(T.fichier,T.carte),lim=K.lim;
const obj=K.o.split(';').filter(x=>x.trim()).map(l=>{const[k,x,y,d=0,z=0,s=1]=l.trim().split(/\s+/);return{k,x:+x,y:+y,d:+d,z:+z,s:+s}});
const inconnus=new Set(obj.filter(o=>!A[o.k]).map(o=>o.k));
const pres=(k,x,y)=>{let b=null,m=3;for(const o of obj)if(o.k===k){const q=Math.hypot(o.x-x,o.y-y);if(q<m){m=q;b=o}}return b};
const oteS=new Set;for(const e of[...T.R,...T.X]){const k=e.old??(e.face?null:e.k);if(!k)continue;const o=pres(k,e.ox??e.x,e.oy??e.y);if(o)oteS.add(o);else dit(`!! a oter introuvable: ${k} ${e.ox??e.x} ${e.oy??e.y}`)}
const reste=obj.filter(o=>!oteS.has(o));
const estMaison=o=>{const b=boite(o.k);return b&&b[2]-b[0]>4.5&&b[3]-b[1]>4.5&&!/sable|terre|herisson|arbre|sapin|rocher|heliport|kiosque|monument/.test(o.k)};
// gameplay points that must stay free: [x,y,radius,name]
const jeu=[];const pt=(n,p,r)=>p&&jeu.push([p[0],p[1],r,n]);(K.machines??[]).forEach((p,i)=>pt('machine'+i,p,2.2));(K.tels??[]).forEach((p,i)=>pt('tel'+i,p,1.6));for(const n of['gen','avion','grenade','forge'])pt(n,K[n],2.4);(K.depart??[]).forEach((p,i)=>pt('depart'+i,p,1.2));pt('cierge',K.cierge,1.5);(K.exfil?.helicos??[]).forEach((p,i)=>pt('helico'+i,p,6));pt('exfil',K.exfil?.place,10);pt('armee',K.armee?.place,3);
const lignes=[...(K.routes??[]).map(r=>[r,3.0]),...(K.armee?.route?[[K.armee.route,3.6]]:[]),...T.V.map(v=>[v.pts,v.l/2+.25])];
const durs=reste.filter(o=>estMaison(o));const posees=[];
const fixe=/eglise|monument|kiosque|tombe|machine/;
for(const e of T.R){const a=A[e.k];if(!a){dit('!! modele inconnu '+e.k);continue}const b=boite(e.k),B=a.battants??[];const face=e.face in VERS?VERS[e.face]:+e.face;const cote=B.length?(B.find(q=>q.v==='s')??B[0]).v:'s';const d=((face-COTE[cote])%360+360)%360;
 const marche=Math.max(0,...B.map(q=>q.marches??0));
 const essai=(x,y)=>{const o={k:e.k,x,y,d,z:0,s:1},P=rect(o,b);const bad=[];
  for(const p of P)if(dpoly(lim,...p)>0||Math.min(...lim.map((q,i)=>dseg(p,q,lim[(i+1)%lim.length])))<.8){bad.push('limite');break}
  for(const h of[...durs,...posees])if(sat(rect(o,b,.55),rect(h,boite(h.k),.55)))bad.push('maison '+h.k);
  for(const[px,py,r,n]of jeu)if(dpoly(P,px,py)<r)bad.push(n);
  for(const[L,m]of lignes)for(let i=1;i<L.length;i++){const u=L[i-1],v=L[i],n=Math.ceil(Math.hypot(v[0]-u[0],v[1]-u[1])/.8);for(let j=0;j<=n;j++)if(dpoly(P,u[0]+(v[0]-u[0])*j/n,u[1]+(v[1]-u[1])*j/n)<m){bad.push('rue');i=L.length;break}}
  for(const q of B){const s=monde(o,q.d[0],q.d[1]),V={s:[0,-1],n:[0,1],e:[1,0],w:[-1,0]}[q.v];for(const t of[.3,1.4]){const p=monde(o,q.d[0]+V[0]*t,q.d[1]+V[1]*t);for(const h of[...durs,...posees])if(dpoly(rect(h,boite(h.k)),...p)<.5)bad.push('porte '+q.v+' contre '+h.k);if(!dedans(lim,...p))bad.push('porte '+q.v+' hors carte')}}
  for(const h of posees)for(const q of A[h.k].battants??[]){const p=monde(h,q.d[0],q.d[1]);if(dpoly(P,...p)<1.6)bad.push('bouche la porte de '+h.k)}
  for(const[bx,by,q]of K.buttes??[])if(dpoly(P,bx,by)<q*.5)bad.push('trou');
  return{o,bad}};
 let choix=null,premier=null;for(let r=0;r<=(+process.env.RAYON||9)&&!choix;r+=.5){const n=r?Math.ceil(r*6.3/.7):1;for(let i=0;i<n;i++){const g=i*6.2832/n,t=essai(e.ox+Math.cos(g)*r,e.oy+Math.sin(g)*r);premier??=t;if(!t.bad.length){choix=t;choix.r=r;break}}}
 if(!choix){dit(`!! PAS DE PLACE ${e.k} en ${e.ox},${e.oy}: ${[...new Set(premier.bad)].join(', ')}`);continue}
 Object.assign(choix.o,{etat:e.etat,marche,face});posees.push(choix.o);if(choix.r>1.6)dit(`   ${e.k} ${e.ox},${e.oy} deplacee de ${choix.r.toFixed(1)} m (${[...new Set(premier.bad)].join(', ')})`)}
// small things that the new houses or their doors would swallow are taken away
const zones=posees.flatMap(h=>[rect(h,boite(h.k),.35),...(A[h.k].battants??[]).map(q=>{const V={s:[0,-1],n:[0,1],e:[1,0],w:[-1,0]}[q.v],c=[q.d[0]+V[0]*1.1,q.d[1]+V[1]*1.1];return rect(h,[c[0]-.9,c[1]-1.2,c[0]+.9,c[1]+1.2])})]);
const pris=o=>{const b=boite(o.k);if(!b||estMaison(o)||fixe.test(o.k))return false;const P=rect(o,b);return zones.some(z=>sat(z,P))};
const sortis=reste.filter(pris);const garde=reste.filter(o=>!pris(o));
// extra props of the table, street lamps along the streets, life in front of the doors: each only where nothing is
const ajout=[];const libre=(k,x,y,d,m=.1)=>{const b=boite(k);if(!b)return false;const o={k,x,y,d,s:1},P=rect(o,b,m);if(!dedans(lim,x,y))return false;if([...garde,...ajout,...posees].some(h=>boite(h.k)&&!/^terre_/.test(h.k)&&sat(P,rect(h,boite(h.k)))))return false;if(jeu.some(([px,py,r])=>Math.hypot(px-x,py-y)<Math.min(r,3)+.6))return false;if(posees.some(h=>(A[h.k].battants??[]).some(q=>{const p=monde(h,q.d[0],q.d[1]);return Math.hypot(p[0]-x,p[1]-y)<1.9})))return false;return true};
const met=(k,x,y,d,force)=>{if(!A[k]){dit('!! objet inconnu '+k);return false}if(!force&&!libre(k,x,y,d))return false;ajout.push({k,x:+x.toFixed(2),y:+y.toFixed(2),d:Math.round(d),z:0,s:1});return true};
for(const p of T.P)if(!met(p.k,p.x,p.y,p.d))dit(`   objet de table non pose (pris): ${p.k} ${p.x},${p.y}`);
let lampes=0;for(const v of T.V){let s=7,cot=1;for(let i=1;i<v.pts.length;i++){const a=v.pts[i-1],b=v.pts[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]),u=(b[0]-a[0])/l,w=(b[1]-a[1])/l;for(;s<l;s+=17){const o=(v.l/2+.55)*cot,x=a[0]+u*s-w*o,y=a[1]+w*s+u*o,d=Math.atan2(w,u)/R+(cot>0?-90:90);if(![...garde,...ajout].some(q=>/reverbere|lampadaire/.test(q.k)&&Math.hypot(q.x-x,q.y-y)<9)&&met('reverbere',x,y,d)){lampes++}cot=-cot}s-=l}}
// paths: from each door to the pavement in front of it, when nothing stands between
const allees=[];const bordDe=(x,y)=>{let b=null;for(const v of T.V)for(let i=1;i<v.pts.length;i++){const a=v.pts[i-1],c=v.pts[i],dx=c[0]-a[0],dy=c[1]-a[1],t=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy))),px=a[0]+dx*t,py=a[1]+dy*t,d=Math.hypot(x-px,y-py),w=v.l/2+Math.max(...v.t)-.15;if(!b||d-w<b.d)b={d:d-w,x:px+(x-px)/d*w,y:py+(y-py)/d*w}}for(const s of T.S)for(let i=0;i<s.pts.length;i++){const a=s.pts[i],c=s.pts[(i+1)%s.pts.length],dx=c[0]-a[0],dy=c[1]-a[1],t=Math.max(0,Math.min(1,((x-a[0])*dx+(y-a[1])*dy)/(dx*dx+dy*dy))),px=a[0]+dx*t,py=a[1]+dy*t,d=Math.hypot(x-px,y-py);if(!b||d-s.t<b.d)b={d:d-s.t,x:px+(x-px)/d*s.t,y:py+(y-py)/d*s.t}}return b};
const VV={s:[0,-1],n:[0,1],e:[1,0],w:[-1,0]};
for(const h of posees)for(const q of A[h.k].battants??[]){const V=VV[q.v],p=monde(h,q.d[0]+V[0]*.2,q.d[1]+V[1]*.2),p2=monde(h,q.d[0]+V[0]*1.6,q.d[1]+V[1]*1.6),b=bordDe(...p2);if(!b||b.d<.3||b.d>13)continue;const P=[p,p2,[b.x,b.y]];let ok=true;for(let i=1;i<3&&ok;i++)for(let j=0;j<=20&&ok;j++){const x=P[i-1][0]+(P[i][0]-P[i-1][0])*j/20,y=P[i-1][1]+(P[i][1]-P[i-1][1])*j/20;for(const o of[...durs,...posees])if(o!==h&&dpoly(rect(o,boite(o.k)),x,y)<.7||o===h&&i===2&&j&&dpoly(rect(o,boite(o.k)),x,y)<.3){ok=false;break}}if(ok)allees.push(P.map(p=>p.map(v=>+v.toFixed(2))))}
const surAllee=(P,m)=>allees.some(L=>{for(let i=1;i<L.length;i++)for(let j=0;j<=16;j++)if(dpoly(P,L[i-1][0]+(L[i][0]-L[i-1][0])*j/16,L[i-1][1]+(L[i][1]-L[i-1][1])*j/16)<m)return true;return false});
const surRue=(x,y,m)=>T.V.some(v=>v.pts.some((p,i)=>i&&dseg([x,y],v.pts[i-1],p)<v.l/2+Math.max(...v.t)+m))||T.S.some(s=>dpoly(s.pts,x,y)<s.t+m);
const ex=K.exfil?.place,champ=(x,y,m=0)=>ex&&Math.hypot(ex[0]-x,ex[1]-y)<(K.exfil.r??16)+m||(K.exfil?.helicos??[]).some(h=>Math.hypot(h[0]-x,h[1]-y)<9+m);
let clot=0;for(const c of T.C){const v=T.V[c.rue],co=c.cote==='g'?1:-1;let n=0,k=0;for(let i=1;i<v.pts.length;i++){const a=v.pts[i-1],b=v.pts[i],l=Math.hypot(b[0]-a[0],b[1]-a[1]),u=(b[0]-a[0])/l,w=(b[1]-a[1])/l,off=v.l/2+v.t[co>0?0:1]+.45;for(let s=1.2;s<l-1;){const so=c.sortes[k%c.sortes.length],B=boite(so),L=B?B[2]-B[0]:3,x=a[0]+u*(s+L/2)-w*off*co,y=a[1]+w*(s+L/2)+u*off*co,d=Math.atan2(w,u)/R+(co>0?180:0),o={k:so,x,y,d,s:1};if(n>=3){n=0;k++;s+=3.2;continue}if(s+L<l&&B&&!surRue(x,y,.2)&&!champ(x,y)&&!surAllee(rect(o,B),.55)&&libre(so,x,y,d,.02)){ajout.push({k:so,x:+x.toFixed(2),y:+y.toFixed(2),d:Math.round(d*10)/10,z:0,s:1});clot++;n++}else n=n?3:0;s+=L}}}
let na=0,nb=0;{let g=4711;const r=()=>(g=(g*16807)%2147483647)/2147483647;const xs=lim.map(p=>p[0]),ys=lim.map(p=>p[1]);const AR=['arbre_a','arbre_b','arbre_a'];for(let t=0;t<9000&&na<T.arbres;t++){const x=Math.min(...xs)+r()*(Math.max(...xs)-Math.min(...xs)),y=Math.min(...ys)+r()*(Math.max(...ys)-Math.min(...ys)),k=AR[t%3];if(!dedans(lim,x,y)||surRue(x,y,1.0)||champ(x,y,5))continue;if([...durs,...posees].some(h=>dpoly(rect(h,boite(h.k)),x,y)<2.6))continue;if(jeu.some(j=>Math.hypot(j[0]-x,j[1]-y)<4))continue;if([...garde,...ajout].some(o=>Math.hypot(o.x-x,o.y-y)<(/arbre|sapin/.test(o.k)?8:/^terre/.test(o.k)?1:2)))continue;if(allees.some(L=>dseg([x,y],L[1],L[2])<1.6))continue;if((K.buttes??[]).some(b=>Math.hypot(b[0]-x,b[1]-y)<b[2]))continue;ajout.push({k,x:+x.toFixed(2),y:+y.toFixed(2),d:Math.floor(r()*360),z:0,s:+(.72+r()*.32).toFixed(2)});na++}
 const BU=['buisson_or','buisson_roux','buisson_or','buisson_nu'];for(const h of posees){const b=boite(h.k);for(let i=0;i<14&&nb<T.buissons;i++){const c=Math.floor(r()*4),e=.75+r()*.5,X=c===0?b[0]-e:c===1?b[2]+e:b[0]+r()*(b[2]-b[0]),Y=c===2?b[1]-e:c===3?b[3]+e:b[1]+r()*(b[3]-b[1]),[x,y]=monde(h,X,Y),k=BU[Math.floor(r()*4)];if(!A[k]||!dedans(lim,x,y)||surRue(x,y,.8)||allees.some(L=>dseg([x,y],L[0],L[1])<1.9||dseg([x,y],L[1],L[2])<1.7))continue;if(posees.some(h=>(A[h.k].battants??[]).some(q=>{const p=monde(h,q.d[0],q.d[1]);return Math.hypot(p[0]-x,p[1]-y)<2.6})))continue;if(jeu.some(j=>Math.hypot(j[0]-x,j[1]-y)<2.6)||[...garde,...ajout].some(o=>Math.hypot(o.x-x,o.y-y)<1.7))continue;ajout.push({k,x:+x.toFixed(2),y:+y.toFixed(2),d:Math.floor(r()*360),z:0,s:+(.42+r()*.3).toFixed(2)});nb++}}}
let vie=0,alea=7;const rnd=()=>(alea=(alea*16807)%2147483647)/2147483647;
const VIE={intacte:['rue_banc','rue_bac','rue_velo','rue_tonneau','rue_table','rue_cagette','rue_poubelles','rue_plante'],abimee:['cartons','sacs_noirs','poubelle_zinc','rue_echelle','rue_seau','terre_eclats_a'],ruine:['terre_gravats_b','terre_briques','terre_planches','pneu','fut','terre_eclats_b']};
for(const h of posees){const q=(A[h.k].battants??[]).find(q=>q.v==='s')??(A[h.k].battants??[])[0];if(!q)continue;const V={s:[0,-1],n:[0,1],e:[1,0],w:[-1,0]}[q.v],T_=[-V[1],V[0]];let n=0;for(const[t,o]of[[2.6,.2],[-2.8,.3],[3.9,.5],[-4.1,.2],[1.9,.1]]){if(n>=3)break;const L=VIE[h.etat]??VIE.intacte,k=L[Math.floor(rnd()*L.length)],p=monde(h,q.d[0]+V[0]*o+T_[0]*t,q.d[1]+V[1]*o+T_[1]*t);if(A[k]&&met(k,p[0],p[1],h.face+90)){n++;vie++}}}
// ---------- check by program ----------
const tous=[...garde,...ajout,...posees];
const G=.2,x0=Math.min(...lim.map(p=>p[0])),x1=Math.max(...lim.map(p=>p[0])),y0=Math.min(...lim.map(p=>p[1])),y1=Math.max(...lim.map(p=>p[1])),W=Math.ceil((x1-x0)/G),H=Math.ceil((y1-y0)/G),mur=new Uint8Array(W*H);
const plein=(x,y)=>{const i=Math.floor((x-x0)/G),j=Math.floor((y-y0)/G);if(i>=0&&j>=0&&i<W&&j<H)mur[j*W+i]=1};
const bins={};let sansCol=new Set;
for(const o of tous){const a=A[o.k],b=boite(o.k);if(!b||/^(terre_|arbre_|sapin_|buisson|rocher_0|bois_mort)/.test(o.k))continue;
 if(a.col?.n&&bin(a.f)){const B_=bins[a.f]??=fs.readFileSync(bin(a.f));const F=new Float32Array(B_.buffer.slice(B_.byteOffset+a.col.p,B_.byteOffset+a.col.p+a.col.n*36));
  for(let t=0;t<F.length;t+=9){const P=[0,3,6].map(c=>[F[t+c]*o.s,F[t+c+2]*o.s,F[t+c+1]*o.s]);const lo=Math.min(...P.map(p=>p[1])),hi=Math.max(...P.map(p=>p[1]));if(hi<.8||lo>1.5)continue;
   const l=Math.max(Math.hypot(P[1][0]-P[0][0],P[1][1]-P[0][1],P[1][2]-P[0][2]),Math.hypot(P[2][0]-P[0][0],P[2][1]-P[0][1],P[2][2]-P[0][2])),n=Math.min(160,Math.ceil(l/.12)||1);
   for(let i=0;i<=n;i++)for(let j=0;j<=n-i;j++){const u=i/n,v=j/n,h=P[0][1]+(P[1][1]-P[0][1])*u+(P[2][1]-P[0][1])*v;if(h<.8||h>1.5)continue;const X=P[0][0]+(P[1][0]-P[0][0])*u+(P[2][0]-P[0][0])*v,Z=P[0][2]+(P[1][2]-P[0][2])*u+(P[2][2]-P[0][2])*v,[rx,ry]=rot(X,Z,o.d);plein(o.x+rx,o.y+ry)}}}
 else if(b[5]>.6&&!/heliport|linge|cable/.test(o.k)){sansCol.add(o.k);const P=rect(o,b),xs=P.map(p=>p[0]),ys=P.map(p=>p[1]);for(let x=Math.min(...xs);x<=Math.max(...xs);x+=G)for(let y=Math.min(...ys);y<=Math.max(...ys);y+=G)if(dedans(P,x,y))plein(x,y)}}
// a body is 0.3 m wide on each side; flood from the start
const gros=new Uint8Array(W*H);for(let j=1;j<H-1;j++)for(let i=1;i<W-1;i++)if(mur[j*W+i])for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)if(!(a&&b))gros[(j+a)*W+i+b]=1;
const vu=new Uint8Array(W*H),f=[];const idx=(x,y)=>Math.floor((y-y0)/G)*W+Math.floor((x-x0)/G);{const s=idx(...(K.depart?.[0]??[0,0]));vu[s]=1;f.push(s)}while(f.length){const c=f.pop(),i=c%W,j=(c/W)|0;for(const[a,b]of[[1,0],[-1,0],[0,1],[0,-1]]){const u=i+a,v=j+b,k=v*W+u;if(u<0||v<0||u>=W||v>=H||vu[k]||gros[k]||!dedans(lim,x0+(u+.5)*G,y0+(v+.5)*G))continue;vu[k]=1;f.push(k)}}
const atteint=(x,y,r)=>{for(let a=-r;a<=r;a+=G)for(let b=-r;b<=r;b+=G)if(a*a+b*b<=r*r&&vu[idx(x+a,y+b)])return true;return false};
let fautes=0;const faute=s=>{fautes++;dit('FAUTE '+s)};
for(const[x,y,,n]of jeu)if(!/helico|cierge|exfil/.test(n)&&!atteint(x,y,1.5))faute('pas atteint: '+n+' '+x+','+y);
for(const[x,y,,n]of jeu)if(/^depart/.test(n)&&gros[idx(x,y)])faute('depart pris '+n);
let portes=0,pieces=0,piecesN=0,deux=0,entree=0;
for(const h of posees){const B=A[h.k].battants??[];let ok=0;for(const q of B){const V={s:[0,-1],n:[0,1],e:[1,0],w:[-1,0]}[q.v],de=monde(h,q.d[0]+V[0]*.7,q.d[1]+V[1]*.7),in_=monde(h,q.x+(q.v==='s'||q.v==='n'?q.w/2*(q.a===180?-1:1):0)-V[0]*.9,q.y+(q.v==='e'||q.v==='w'?q.w/2*(q.a===270?-1:1):0)-V[1]*.9);portes++;if(atteint(...de,.6))ok++;else faute(`porte bouchee ${h.k} ${q.v} (${de.map(v=>v.toFixed(1))})`)}
 if(new Set(B.map(q=>q.v)).size>1||B.length>1)deux++;let in_=0;for(const s of(A[h.k].sols??[]).filter(s=>s[4]<1.5)){piecesN++;let got=false;for(let x=s[0]+.3;x<s[2]-.3&&!got;x+=.4)for(let y=s[1]+.3;y<s[3]-.3&&!got;y+=.4){const p=monde(h,x,y);if(vu[idx(...p)])got=true}if(got){pieces++;in_++}}if(B.length&&in_)entree++;else if(B.length)faute('maison sans entree '+h.k+' '+h.x.toFixed(1)+','+h.y.toFixed(1))}
// no two neighbours alike
for(let i=0;i<posees.length;i++)for(let j=i+1;j<posees.length;j++)if(posees[i].k===posees[j].k&&Math.hypot(posees[i].x-posees[j].x,posees[i].y-posees[j].y)<28)dit(`   voisines pareilles: ${posees[i].k} ${posees[i].x.toFixed(0)},${posees[i].y.toFixed(0)} et ${posees[j].x.toFixed(0)},${posees[j].y.toFixed(0)}`);
const modeles=[...new Set(posees.map(o=>o.k))],paquets=[...new Set(tous.map(o=>A[o.k]?.f).filter(Boolean))];
const poids=P=>P.reduce((s,f)=>s+(bin(f)?fs.statSync(bin(f)).size:0),0)/1e6;
const paquets0=[...new Set(obj.map(o=>A[o.k]?.f).filter(Boolean))];
if(process.env.DETAIL){dit('avant: '+paquets0.map(f=>f+' '+poids([f]).toFixed(1)).join(' | '));dit('apres: '+paquets.map(f=>f+' '+poids([f]).toFixed(1)+' +lum'+['.json'].length).join(' | '))}
const tri=L=>L.reduce((s,o)=>s+(A[o.k]?.parts?.near??[]).reduce((t,p)=>t+(p.i??0)/3,0),0);
dit(`${T.carte}: ${posees.length}/${T.R.length} maisons (${modeles.length} modeles), ouvertes et atteintes ${entree}, a deux sorties ${deux}, portes ${portes}, pieces du bas atteintes ${pieces}/${piecesN}; reverberes ajoutes ${lampes}, objets de vie ${vie}, clotures ${clot}, arbres ${na}, buissons ${nb}, allees ${allees.length}, petits objets otes ${sortis.length}; postes ${jeu.length}; FAUTES ${fautes}`);
dit(`paquets .bin ${paquets0.length} (${poids(paquets0).toFixed(0)} Mo) -> ${paquets.length} (${poids(paquets).toFixed(0)} Mo); triangles pres, carte entiere ${(tri(obj)/1e6).toFixed(2)} M -> ${(tri(tous)/1e6).toFixed(2)} M; absents des donnees dans la carte d'origine: ${[...inconnus].join(' ')||'aucun'}`);
dit(`otes: ${sortis.map(o=>o.k+'@'+o.x.toFixed(0)+','+o.y.toFixed(0)).join(' ')}`);
// things of the decoration list swallowed by a house
let decor;{const t=path.join(tmp,'decor.mjs');fs.writeFileSync(t,fs.readFileSync(BASE+'/decor_liste.js','utf8').replace(/^import .*$/gm,''));const M=await import(t+'?'+T.carte);const L=Object.values(M).find(v=>v?.[T.carte]?.o)?.[T.carte];if(L){const all=L.o.split(';').filter(x=>x.trim());const g=all.filter(l=>{const[k,x,y,d=0]=l.trim().split(/\s+/);return !zones.some(z=>dedans(z,+x,+y))});decor=g.join(';').replace(/\n/g,'');dit(`decor: ${all.length-g.length} objets otes sur ${all.length}`)}else dit('decor: pas de liste pour '+T.carte)}
const NOUV={muret:'murette_v'};const li=o=>`${NOUV[o.k]??o.k} ${+o.x.toFixed(3)} ${+o.y.toFixed(3)} ${+o.d.toFixed(1)}`+(o.z||o.s!==1?` ${o.z} ${o.s}`:'');
let k=0;const loin=T.loin.length?(K.loin??'').split(';').filter(Boolean).map((l,i)=>{const v=l.trim().split(/\s+/);const L=T.loin.flat();if(/^(maison|residence|etage)/.test(v[0]))v[0]=L[k++%L.length];return v.join(' ')}).join(';'):K.loin;
OUT[T.carte]={decor,o:[...garde,...posees,...ajout].map(li).join(';'),loin,dalles:T.D.length?T.D:[],sols:{voies:T.V,places:T.S},allees,terre:T.terre,semis:T.semis,air:T.air,boucher:posees.map(h=>[h.k,+h.x.toFixed(3),+h.y.toFixed(3),h.etat])};
// top view, for a look
const svg=[`<svg xmlns="http://www.w3.org/2000/svg" viewBox="${x0-3} ${-y1-3} ${x1-x0+6} ${y1-y0+6}" width="1200"><rect x="${x0-3}" y="${-y1-3}" width="999" height="999" fill="#dfe3d8"/>`];const poly=(P,c)=>svg.push(`<polygon points="${P.map(p=>p[0]+','+-p[1]).join(' ')}" fill="${c}"/>`);
for(const v of T.V)svg.push(`<polyline points="${v.pts.map(p=>p[0]+','+-p[1]).join(' ')}" fill="none" stroke="#888" stroke-width="${v.l}"/>`);for(const s of T.S)poly(s.pts,'#b9ae99');for(const o of tous){const b=boite(o.k);if(b&&!/^terre_/.test(o.k))poly(rect(o,b),posees.includes(o)?{intacte:'#c0603c',abimee:'#a8803c',ruine:'#705040'}[o.etat]??'#c0603c':'#667')}for(const h of posees)svg.push(`<text x="${h.x}" y="${-h.y}" font-size="1.7" text-anchor="middle" fill="#fff">${h.k.replace(/maison_|boutique_/,'')}</text>`);for(const[x,y,,n]of jeu)if(!/helico|exfil|armee/.test(n))svg.push(`<circle cx="${x}" cy="${-y}" r="0.8" fill="#06c"/>`);
fs.writeFileSync(ICI+'/log/plan_'+T.carte+'.svg',svg.join('')+'</svg>')}
fs.writeFileSync(ICI+'/neuf/pose_data.js','// Written by outils/pose.mjs from the tables: do not edit by hand.\nexport default '+JSON.stringify(OUT)+';\n');
fs.writeFileSync(ICI+'/log/pose.txt',rapport.join('\n')+'\n');fs.rmSync(tmp,{recursive:true,force:true});
