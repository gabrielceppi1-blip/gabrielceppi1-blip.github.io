// The ways of the island as the page knows them: from the lines written by the builder, the same questions as voirie27.js answers (which way is near, its height, what one stands on), without building anything.
import {lit,min,max,abs,hyp,borne,lisse,mix} from './commun27.js';
import {Tas} from './voirie27.js';
import {ouvrages} from './ouvrages27.js';
/** J: m2_reseau.json; H: heights; tranchees: [square, height above the tunnel…]. */
export function reseau(J,H,tranchees,N,R){const W=J.W,sol=(x,z)=>lit(H,x,z),K=8,cases=new Map;for(const w of W){w.n=w.P.length;w.f=Uint8Array.from(w.f,c=>+c);w.D=w.P.map((p,i)=>{const a=w.P[max(0,i-1)],b=w.P[min(w.n-1,i+1)],l=hyp(b[0]-a[0],b[1]-a[1])||1;return[(b[0]-a[0])/l,(b[1]-a[1])/l]});
  w.P.forEach((p,i)=>{if(i){const q=w.P[i-1];for(let a=Math.floor((min(p[0],q[0])-16)/K);a<=Math.floor((max(p[0],q[0])+16)/K);a++)for(let b=Math.floor((min(p[1],q[1])-16)/K);b<=Math.floor((max(p[1],q[1])+16)/K);b++){const k=a*65536+b;(cases.get(k)??cases.set(k,[]).get(k)).push([w,i])}}})}
 const COUV=new Map;for(let i=0;i<tranchees.length;i+=2)COUV.set(tranchees[i],tranchees[i+1]);
 const pres=(x,z)=>{const M=new Map;for(const[w,i]of cases.get(Math.floor(x/K)*65536+Math.floor(z/K))??[]){const a=w.P[i-1],b=w.P[i],u=b[0]-a[0],v=b[1]-a[1],t=borne(((x-a[0])*u+(z-a[1])*v)/(u*u+v*v||1),0,1),X=x-a[0]-u*t,Z=z-a[1]-v*t,d=X*X+Z*Z,m=M.get(w);if(!m||d<m.d)M.set(w,{w,d,k:i-1+t,cote:X*-v+Z*u>0?1:-1})}const L=[...M.values()];for(const m of L)m.d=Math.sqrt(m.d);return L.sort((a,b)=>a.d-b.d)},
 haut=(w,k)=>{const i=min(w.n-2,k|0),t=k-i;return w.h[i]+(w.h[i+1]-w.h[i])*t},etage=w=>w.rail?.33:0,
 niveau=(x,z,w,k,L=pres(x,z))=>{let y=haut(w,k);for(const m of L){const v=m.w;if(v===w||v.prio<w.prio||v.prio===w.prio&&v.i>w.i)continue;const q=haut(v,m.k)+etage(v)-etage(w);if(abs(q-y)>1.6)continue;const e=v.l/2+(v.rail?1.2:.2);y=mix(q,y,lisse(e,e+4.5,m.d))}return y},
 rep=(w,k)=>{const i=min(w.n-2,max(0,k|0)),t=k-i,a=w.P[i],b=w.P[i+1],D=[mix(w.D[i][0],w.D[i+1][0],t),0,mix(w.D[i][1],w.D[i+1][1],t)],l=hyp(...D)||1,d=D.map(v=>v/l);return{o:[mix(a[0],b[0],t),mix(w.h[i],w.h[i+1],t),mix(a[1],b[1],t)],d,s:[-d[2],0,d[0]],v:[0,1,0]}},a_=(r,u,y=0)=>[r.o[0]+r.s[0]*u,r.o[1]+y,r.o[2]+r.s[2]*u],
 dessus=(x,z)=>{const i=Math.floor(z)+R,j=Math.floor(x)+R,fz=z-Math.floor(z),fx=x-Math.floor(x);let s=0;for(const[a,b,k]of[[0,0,(1-fz)*(1-fx)],[0,1,(1-fz)*fx],[1,0,fz*(1-fx)],[1,1,fz*fx]]){const c=(i+a)*N+j+b;s+=(COUV.get(c)??H[c])*k}return s};
 const nom=Object.fromEntries(W.map(w=>[w.nom,w])),croix=J.croix.map(c=>({...c,a:nom[c.a],b:nom[c.b]}));
 /** Height of the feet at x, z for someone who is at height y (a bridge above, a road below; a hill above, a tunnel in it). */
 const debout=(x,z,y=1e9)=>{const b=sol(x,z),L=pres(x,z),C=[b];for(const m of L){const w=m.w,f=w.f[Math.round(m.k)];if((m.k<=0||m.k>=w.n-1)&&m.d>w.l/2+.5||f===3)continue;const la=f===1?(w.rail?2.62:w.l/2+.5):f===2?w.l/2+1.35:w.rail?1.75:w.l/2;if(f===2&&m.d<w.l/2+4.1){const q=dessus(x,z)+.03;/* the hill over the tunnel is no step for whoever rides on a roof below */if(q<=y+.35)C.push(q)}if(m.d<=la)C.push(niveau(x,z,w,m.k,L)+(w.rail?(croix.some(c=>(c.a===w||c.b===w)&&hyp(c.x-x,c.z-z)<6)?.33:.17):.03))}let r=-1e9;for(const c of C)if(c<=y+.9&&c>r)r=c;return r>-1e8?r:b};
 const base={W,H,N,sol,sol0:sol,pres,haut,niveau,etage,rep,a_,croix,eau:()=>0,solides:J.solides};
 return{...base,dessus,debout,COUV,/** Rails, sleepers and bolts of one piece of 48 m, made when the eye comes near. */
  rails(w,q){const tas={},al=()=>Math.random();const G={...base,solides:[],objets:[],mur(){},al,tas,Tas:(n,m)=>tas[n]??=Object.assign(new Tas,{mat:m??n})};ouvrages(G,{piece:{w,q}});return tas}}}
