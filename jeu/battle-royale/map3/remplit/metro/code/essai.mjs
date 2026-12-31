// essai.mjs : la regle « sous terre » et le trou du terrain, avec le vrai texte des modules
import fs from 'fs';const R=new URL('./jeu/battle-royale/code/',import.meta.url).pathname,A=new URL('../essai/p2/m2_carte.json',import.meta.url).pathname,carte=JSON.parse(fs.readFileSync(A));
const p=fs.readFileSync(R+'planchers29.js','utf8'),t=fs.readFileSync(R+'terrain27.js','utf8'),l=(s,k)=>s.split('\n').filter(x=>k.some(q=>x.includes(q))).map(x=>x.replace(/export /g,'')).join('\n');
const PL=new Function(l(p,['uv=(p,x,y)=>','let SOUS=','function sous(']).replace(/^.*?const ici=/m,'const ici=')+';return{creuse,sous}')().valueOf();PL.creuse({carte});
const uvz=q=>[q[0]+(q[4]+q[6])/2*q[2]-(q[5]+q[7])/2*q[3],q[1]+(q[4]+q[6])/2*q[3]+(q[5]+q[7])/2*q[2]];let ko=0,ou=0;
for(const q of carte.souterrains){const[x,y]=uvz(q);if(PL.sous(x,-y,q[8]+1)===null)ko++;const haut=PL.sous(x,-y);if(q[9]>1e6){ou++;if(haut===null)ko++}else if(haut!==null&&!carte.souterrains.some(o=>o[9]>1e6&&Math.abs(o[0]-q[0])<30))ko++}
if(PL.sous(500,500,0)!==null)ko++;
const F=new Function('const C=64,PAS=[1,2,4,8,16];'+l(t,['const IND=new Map','for(let i=0;i<n;i++)for(let j=0;j<n;j++){const a=id(','function perce(']).replace(/(^|\n)([^\n]*const IND)/,'$1$2')+';return{indices,perce}')(),par=new Map;for(const k of carte.trous){const i=k/2561|0,j=k%2561,c=(i>>6)*40+(j>>6);(par.get(c)??par.set(c,new Set).get(c)).add(i%64*64+j%64)}
let ot=0;for(const S of par.values())ot+=(F.indices(0,0).length-F.perce(0,S).length)/3;console.log(ko?'RATE '+ko:'BON','|',carte.souterrains.length,'regles',ou,'ouvertures |',carte.trous.length,'cases ->',ot,'triangles retires (attendu',carte.trous.length*2+')',par.size,'carres');
