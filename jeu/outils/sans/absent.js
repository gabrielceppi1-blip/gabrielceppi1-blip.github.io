// Un mode absent du programme : ses valeurs de repos sont écrites ; toute autre fonction qu'on lui demande ne fait rien, et le dit une fois dans la console.
const dits=new Set;
export const absent=(nom,o)=>new Proxy(o,{get:(t,k)=>{if(k in t||typeof k==='symbol'||k==='then')return t[k];const q=nom+'.'+k;if(!dits.has(q)){dits.add(q);console.warn('mode absent :',q)}return()=>{}}});
