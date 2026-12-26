// second look: rooms, shop fronts, both endings -> vues/f2.jpg
import fs from 'fs';import{execFileSync}from'child_process';const V='/tmp/claude-0/s/676820219990/scratchpad/v26/valbrune/';const post=o=>fetch('http://127.0.0.1:9971/',{method:'POST',body:JSON.stringify({s:280,...o})}).then(r=>r.text()),E=n=>fs.readFileSync(V+'atelier/essais/'+n,'utf8');const noms=[],J=t=>JSON.parse(t.split('\n')[0]);
console.log((await post({a:'run',code:E('vb.js'),args:{}})).slice(0,200));
const vue=async(n,v)=>{const r=await post({a:'photo',photo:V+'vues/'+n+'.jpg',vue:v});const k=await post({a:'run',code:'const i=cz.gl.info;return i.render.calls+" appels "+(i.render.triangles/1e6).toFixed(2)+" Mt"',args:0});if(+k.split(' ')[0]<120)console.log('IMAGE VIDE (carte graphique perdue ?)');console.log(n,k.split('\n')[0],r.split('ERREURS')[1]?.slice(0,200).trim());noms.push(n)};
const P=JSON.parse(E('pieces.json')),pris=(process.env.PIECES??'bou_22,man_01,bou_21,val_15,bou_24,aba_21').split(',').map(k=>P.find(p=>p.k==='maison_'+k));const C=J(await post({a:'run',code:E('coins.js'),args:pris}));for(const c of C)if(c.v)await vue('d_'+c.k.replace('maison_',''),c.v);else console.log('pas de vue',c.k);
for(const l of fs.readFileSync(process.argv[2],'utf8').split('\n').map(l=>l.replace(/#.*/,'').trim().split(/\s+/)).filter(l=>l.length>7)){const z=J(await post({a:'run',code:'return JSON.stringify(A.map(([x,y])=>+cz.W.floor(x,-y,99).toFixed(2)))',args:[[+l[1],+l[2]],[+l[4],+l[5]]]}));await vue(l[0],[+l[1],z[0]+ +l[3],-l[2],+l[4],z[1]+ +l[6],-l[5],+l[7]])}
if(process.env.MES)console.log((await post({a:'run',code:E('memoire.js'),args:0})).slice(0,600));
if(!process.env.SANSFILM)for(const[n,plan,k]of[[1,'helicos',2],[1,'soleil',2],[2,'encercle',2],[2,'fin',2]]){const r=await post({a:'run',code:E('film.js'),args:{n,plan,k}});try{const o=J(r);console.log(n,plan,'->',o.plan);await vue('fin'+n+'_'+plan,o.vue)}catch{console.log('film',n,plan,r.slice(0,300))}}
execFileSync('python3',['-c',`from PIL import Image
import sys
n=sys.argv[2:];C=3;w,h=640,400
F=Image.new("RGB",(C*w,-(-len(n)//C)*h))
for i,x in enumerate(n):F.paste(Image.open("${V}vues/"+x+".jpg").convert("RGB").resize((w,h),Image.LANCZOS),(i%C*w,i//C*h))
F.save(sys.argv[1],quality=84)`,process.argv[3],...noms]);console.log('feuille',noms.join(' '));
