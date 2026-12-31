// The hours of the train: from the metres of the way and the stations, where it is at each second of its turn. It slows down (1.5 m/s2), stands eight seconds, starts again. No drawing here: checked by itself in node.
/** L: one point a metre; gares: the metres where the middle of the train stops; V: full speed. */
export function horaire(L,gares,V,{frein=1.5,elan=1.3,tient=8,milieu=48,navette=false,bout=25}={}){if(navette)return aller_retour(L.length-1,gares,V,{frein,elan,tient,milieu,bout});const N=L.length-1,G=[...gares].map(g=>(g+milieu)%N).sort((a,b)=>a-b),D=V*V/2/frein,E=V*V/2/elan,S=[];let t=0;
 /* from one station to the next: starts, runs, brakes */for(let i=0;i<G.length;i++){const a=G[i],d=((G[(i+1)%G.length]-a)%N+N)%N||N,h=typeof tient==='function'?tient(i):tient;S.push({t,a,k:'arret',T:h,i});t+=h;let v=V,e=E,f=D;if(e+f>d){v=Math.sqrt(2*d/(1/elan+1/frein));e=v*v/2/elan;f=v*v/2/frein}const t1=v/elan,t2=(d-e-f)/v,t3=v/frein;S.push({t,a,k:'va',v,e,f,d,t1,t2,t3,T:t1+t2+t3,i});t+=t1+t2+t3}
 const T=t,quand=u=>{u=((u%T)+T)%T;let q=S[0];for(const x of S)if(x.t<=u)q=x;else break;return[q,u-q.t]};
 const ou=u=>{const[q,w]=quand(u);if(q.k==='arret')return q.a;let d;if(w<q.t1)d=.5*elan*w*w;else if(w<q.t1+q.t2)d=q.e+(w-q.t1)*q.v;else{const r=q.T-w;d=q.d-.5*frein*r*r}return(q.a+d)%N};
 return{T,N,G,S,ou,arret:u=>{const[q,w]=quand(u);return q.k==='arret'?q.T-w:0},vitesse:u=>{const[q,w]=quand(u);return q.k==='arret'?0:w<q.t1?w*elan:w<q.t1+q.t2?q.v:(q.T-w)*frein},prochaine:u=>{const[q,w]=quand(u);return q.k==='arret'?{i:q.i,dans:0}:{i:(q.i+1)%G.length,dans:q.T-w}}}}

/** A line with two ends: the way there and back is one turn twice as long, folded in two. Same answers as above, in metres of the line; sens: 1 there, -1 back (at a station: the way it will leave). */
function aller_retour(N,gares,V,{frein,elan,tient,milieu,bout}){const F=[...gares].map(g=>g+milieu).sort((a,b)=>a-b),n=F.length,A=F[0],D=F[n-1]-A,plie=m=>A+(m<=D?m:2*D-m),
 H=horaire({length:2*D+1},[...F.map(g=>g-A),...F.slice(1,-1).reverse().map(g=>2*D-g+A)],V,{frein,elan,milieu:0,tient:i=>i%(n-1)?tient:bout}),gare=i=>i<n?i:2*n-2-i;
 return{...H,N,G:F,ou:u=>plie(H.ou(u)),sens:u=>{const m=H.ou(u);return m<D?1:-1},prochaine:u=>{const p=H.prochaine(u);return{...p,i:gare(p.i)}}}}
