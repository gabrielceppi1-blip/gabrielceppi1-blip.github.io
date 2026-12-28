// The ground is never one matter. For the whole map, one point a metre, said once under the loading screen: where the earth shows through the short grass (patches of 2 to 6 m, then 20 to 40 m, then more than 100 m, small paths), where the grass stands high (at the foot of walls, fences, posts, trunks, stones, along the roads), how dry the place is, where the flowers are. The ground (nature.js) and the blades (prairie.js) read the same picture: they always agree, and as it is as large as the map nothing comes back twice.
import * as T from 'three';
const une=()=>{const t=new T.DataTexture(new Uint8Array([40,90,128,0]),1,1);t.needsUpdate=true;return t};
/** What the shaders read. carte: red bare earth, green high grass, blue dry (1) or fresh (0), alpha flowers; la: 1 where such a picture exists. ras, terre, haut: colours of the short grass, of the earth, of the high grass (what the photos are multiplied by). */
export const TA={carte:{value:une()},la:{value:0},ras:{value:new T.Vector3(.44,.435,.50)},terre:{value:new T.Vector3(.74,.69,.64)},haut:{value:new T.Vector3(.95,1.02,1.08)},D:null,N:0,R:0};
if(typeof window!=='undefined')window.TACHES=TA;
const S=(a,b,x)=>{x=(x-a)/(b-a);x=x<0?0:x>1?1:x;return x*x*(3-2*x)};
/** Smooth hazard, its lattice turned by `a` so that no two follow the same lines and none follows the map: v(x, z) from 0 to 1. */
function hasard(pas,a,g,N){const n=Math.ceil(N*1.45/pas)+4,G=new Float32Array(n*n);let s=g*7919+17;for(let i=0;i<G.length;i++){s=(s*16807)%2147483647;G[i]=s/2147483647}const c=Math.cos(a)/pas,d=Math.sin(a)/pas,o=n/2;return(x,z)=>{const u=x*c-z*d+o,v=x*d+z*c+o,i=u|0,j=v|0,f=u-i,h=v-j,p=f*f*(3-2*f),q=h*h*(3-2*h),k=j*n+i,A=G[k],B=G[k+n];return(A+(G[k+1]-A)*p)*(1-q)+(B+(G[k+n+1]-B)*p)*q}}
/** H: heights; sol, ombre, masque: what nature.js reads (four numbers a metre); N points a side, R half a side; inst: what stands where [x, y north, height, turn, size]; boite(name): [half width, half depth] of a thing, or null; pause: lets the page breathe. */
export async function taches({H,sol,ombre,masque,N,R,inst={},boite=()=>null,pause=async()=>{}}){const n=N*N,D=new Uint8Array(n*4),d=new Uint8Array(n),O=new Uint8Array(n);
 // how far from what is built or driven on: thirds of a metre, 80 m at most
 for(let k=0;k<n;k++)d[k]=masque[k*4]<100?0:240;
 for(let i=1;i<N-1;i++)for(let k=i*N+1,z=k+N-2;k<z;k++){let m=d[k];if(!m)continue;const a=d[k-1]+3,b=d[k-N]+3,c=d[k-N-1]+4,e=d[k-N+1]+4;if(a<m)m=a;if(b<m)m=b;if(c<m)m=c;if(e<m)m=e;d[k]=m}
 for(let i=N-2;i>0;i--)for(let k=i*N+N-2,z=i*N;k>z;k--){let m=d[k];if(!m)continue;const a=d[k+1]+3,b=d[k+N]+3,c=d[k+N+1]+4,e=d[k+N-1]+4;if(a<m)m=a;if(b<m)m=b;if(c<m)m=c;if(e<m)m=e;d[k]=m}await pause();
 // the feet of what stands in the grass
 const rond=(x,z,r,v)=>{for(let i=Math.max(0,Math.ceil(z-r+R)),I=Math.min(N-1,z+r+R|0);i<=I;i++)for(let j=Math.max(0,Math.ceil(x-r+R)),J=Math.min(N-1,x+r+R|0);j<=J;j++){const q=Math.hypot(j-R-x,i-R-z)/r;if(q<1){const k=i*N+j,w=v*(1-q*q);if(w>O[k])O[k]=w}}};
 for(const nom in inst){if(/^(auto|break|fourgon|camion|velo|barque|drapeau|parasol|linge|balle|caisse_armee|feu_|conteneur|stade|immeuble|quai|navire|pont|grue|buisson)/.test(nom))continue;const ar=/^(sapin|arbre)/.test(nom),b=ar?null:boite(nom);for(const[x,y,,t=0,s=1]of inst[nom]??[]){if(ar){rond(x,-y,1.9,215);continue}const[u,v]=b??[.4,.4],a=t*Math.PI/180,c=Math.cos(a),e=Math.sin(a),U=u*s,V=v*s;if(U>14||V>14)continue;const L=Math.max(U,V),l=Math.min(U,V),n_=Math.max(1,Math.ceil(L/1.2));for(let i=0;i<=n_;i++){const q=n_===1?0:(i/n_*2-1)*L,X=U>=V?q*c:-q*e,Y=U>=V?q*e:q*c;rond(x+X,-(y+Y),l+1.5,235)}}}await pause();
 const h3=hasard(3.3,.41,1,N),h5=hasard(5.3,1.13,2,N),h8=hasard(8.1,.77,3,N),h17=hasard(17,.23,4,N),h27=hasard(27,1.31,5,N),h44=hasard(44,.58,6,N),h130=hasard(131,.93,7,N),hf=hasard(33,.17,8,N),hp=hasard(58,.66,9,N),hq=hasard(83,1.2,10,N);
 for(let i=1;i<N-1;i++){if(i%160===0)await pause();for(let j=1;j<N-1;j++){const k=i*N+j,q=k*4;if(H[k]<-.6||ombre[q+2]>200)continue;const x=j-R,z=i-R,a=h3(x,z),b=h5(x,z),c=h8(x,z),e=h17(x,z),f=h27(x,z),g=h44(x,z),m=h130(x,z),loin=d[k]/3,bo=masque[q+2]/255,ro=masque[q+3]/255,pe=Math.hypot(H[k+1]-H[k-1],H[k+N]-H[k-N])*.5;
  // small paths: where a slow hazard crosses its middle, 1 m wide whatever its slope
  let ch=0;{const p=hp(x,z),v=Math.abs(p-.5);if(v<.06){const gx=hp(x+1,z)-p,gz=hp(x,z+1)-p,w=v/(Math.hypot(gx,gz)+1e-4);ch=(1-S(.45,1.35,w))*S(.44,.56,hq(x,z))}}
  const se=.60-.20*(m-.5),v=.22*a+.34*b+.13*c+.19*f+.12*g+.05*S(.25,.7,pe)*3+.05*bo;let nu=S(se-.055,se+.060,v);
  /* the first metre along a wall or a road is trodden or dug by the rain */const bord=1-S(.3,1.7+1.6*c,loin);nu=Math.max(nu*(1-.5*bord*(1-ro)),bord*(ro>.5?.30+.62*S(.34,.62,.5*b+.5*e):.26),ch*.95);
  /* high grass: a band at the foot of things, broken here and there; elsewhere by islands */const la=1.3+3.4*S(.30,.75,.5*e+.5*c),pied=S(.05,.7,loin)*(1-S(la*.55,la,loin))*(ro>.5?S(.36,.56,.55*c+.45*e):S(.20,.42,.5*c+.5*e)),il=S(.535,.655,.26*b+.34*e+.24*f+.16*g+.10*(.5-m))*.92;
  let ha=Math.max(pied*(.78+.3*a),il,O[k]/255*(.55+.6*S(.25,.6,c)));ha*=(1-.80*S(.45,.95,nu)*(1-.75*pied))*(1-.85*ch)*(1-.45*bo*(1-O[k]/255));
  const fl=S(.555,.70,.52*hf(x,z)+.28*f+.20*b)*(1-.8*nu)*(1-.8*bo)*S(.8,3,loin),to=(.20*c+.34*g+.46*m-.5)*2.3+.5;
  D[q]=255*Math.min(1,nu);D[q+1]=255*Math.min(1,ha);D[q+2]=255*Math.min(1,Math.max(0,to));D[q+3]=255*fl}}
 const t=new T.DataTexture(D,N,N);t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;const v=TA.carte.value;TA.carte.value=t;v.dispose();TA.la.value=1;TA.D=D;TA.N=N;TA.R=R;return t}
/** For the rows of clumps (foule.js, rangs): a clump that would be folded by the card is not even sent. s: least high grass of this ring. */
export function filtre(solh,s=0){if(!TA.D||!solh?.vif)return solh;const b=s*255-26;return Object.assign((x,z,c)=>solh(x,z,c),{vif:(x,z)=>{const k=((z+TA.R+.5|0)*TA.N+(x+TA.R+.5|0))*4;return TA.D[k+1]>=b&&(TA.D[k]<185||TA.D[k+1]>90)&&solh.vif(x,z)}})}
