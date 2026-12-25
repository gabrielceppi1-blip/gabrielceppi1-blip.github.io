// vues.mjs <liste.txt> <feuille.jpg> [colonnes] : lance Valbrune sur l'atelier ouvert, prend les vues (nom x y h  tx ty th fov, hauteurs au-dessus du sol, y vers le nord), fait la feuille
import fs from 'fs';import{execFileSync}from'child_process';const V='/tmp/claude-0/s/676820219990/scratchpad/v26/valbrune/';const post=o=>fetch('http://127.0.0.1:'+(process.env.PORT??9971)+'/',{method:'POST',body:JSON.stringify({s:280,...o})}).then(r=>r.text());
const L=fs.readFileSync(process.argv[2],'utf8').split('\n').map(l=>l.replace(/#.*/,'').trim().split(/\s+/)).filter(l=>l.length>7);
console.log((await post({a:'run',code:fs.readFileSync(V+'atelier/essais/vb.js','utf8'),args:{}})).slice(0,600));
const z=JSON.parse((await post({a:'run',code:'return JSON.stringify(A.map(([x,y])=>{const f=cz.W.floor(x,-y,99);return +f.toFixed(2)}))',args:L.map(l=>[+l[1],+l[2]])})).split('\n')[0]),z2=JSON.parse((await post({a:'run',code:'return JSON.stringify(A.map(([x,y])=>+cz.W.floor(x,-y,99).toFixed(2)))',args:L.map(l=>[+l[4],+l[5]])})).split('\n')[0]);
let i=0;for(const l of L){const v=[+l[1],z[i]+ +l[3],-l[2],+l[4],(l[8]==='abs'?z[i]:z2[i])+ +l[6],-l[5],+l[7]];const r=await post({a:'photo',photo:V+'vues/'+(process.env.BASE_?'av_':'')+l[0]+'.jpg',vue:v});const n=await post({a:'run',code:'const i=cz.gl.info;return i.render.calls+" appels "+(i.render.triangles/1e6).toFixed(2)+" Mt"',args:0});console.log(l[0],n.split('\n')[0],r.split('ERREURS')[1]?.slice(0,300).trim());i++}
if(process.env.MES)console.log((await post({a:'run',code:fs.readFileSync(V+'atelier/essais/memoire.js','utf8'),args:0})).slice(0,1500));
const C=+(process.argv[4]??3);execFileSync('python3',['-c',`from PIL import Image
import sys
n=sys.argv[3:];C=int(sys.argv[2]);w,h=640,400
F=Image.new("RGB",(C*w,-(-len(n)//C)*h))
for i,x in enumerate(n):F.paste(Image.open("${V}vues/"+x+".jpg").convert("RGB").resize((w,h),Image.LANCZOS),(i%C*w,i//C*h))
F.save(sys.argv[1],quality=84)`,process.argv[3],String(C),...L.map(l=>(process.env.BASE_?'av_':'')+l[0])]);console.log('feuille',process.argv[3]);
