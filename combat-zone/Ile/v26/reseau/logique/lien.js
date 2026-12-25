// A line of paper: rooms by their name, words in order, late by 20 to 60 ms.
export const WHY={vieux:'v',net:'n',muet:'m'};const S=globalThis.SALLES??=new Map;let num=0;
export function hub(on){const L=new Map;const H={L,on};const add=(peer,pid)=>{L.set(pid,peer)};
 const livre=(peer,t)=>{const p=peer;p.q=(p.q??Promise.resolve()).then(()=>new Promise(r=>setTimeout(()=>{if(p.h.L.has(p.id))try{p.h.on.message(JSON.parse(t),p.id)}catch(e){console.log('ERREUR mot',e.stack.split('\n').slice(0,3).join(' '));globalThis.FAUTES++}r()},p.ms??20)))};
 return{full:()=>false,patience(){},shutDoor(){},nap(){},get size(){return L.size},get door(){return''},async open(n){S.set(n,H);return'ok'},async visit(n){const o=S.get(n);if(!o)return'sourd';const a=++num,b=++num;L.set(a,{h:o,id:b});o.L.set(b,{h:H,id:a});return a},
 send(o,to){const t=JSON.stringify(o);globalThis.MOTS=(globalThis.MOTS??0)+1;for(const i of[].concat(to)){const p=L.get(i);if(p)livre(p,t)}},close(i){const p=L.get(i);if(!p)return;L.delete(i);if(p.h.L.delete(p.id))setTimeout(()=>p.h.on.closed(p.id,'L’autre PC est parti'),30)},reset(){for(const i of[...L.keys()])this.close(i)}}}
