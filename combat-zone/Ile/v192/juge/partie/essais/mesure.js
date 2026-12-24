// Speeds, jumps and climbs of the player, in numbers. The same script before and after.
cz.begin('sol');cz.free=true;vide();const W=cz.W,K=cz.keys,b=cz.body,R=.28,out=[],f2=v=>+(+v).toFixed(2);
let sd=A.seed??7;const rnd=()=>(sd=(sd*16807)%2147483647)/2147483647,lache=()=>{for(const k in K)K[k]=0},feet=()=>b.start.y-R,haut=()=>b.end.y-b.start.y+2*R,v=()=>Math.hypot(cz.speed.x,cz.speed.z);
const T=(s,g,f=60)=>{for(let i=0;i<Math.round(s*f);i++){cz.tick(1/f);if(g&&g(i/f)===false)break}};
const cap=b.clone();const libre=(x,z,h=1.7)=>{const y=W.terrain(x,z);if(y<.4||W.floor(x,z,y+2)>y+.05)return false;cap.start.set(x,y+R+.06,z);cap.end.set(x,y+h-R,z);return!W.touch(cap)};
const piste=(L=44,pente=.2)=>{for(let n=0;n<30000;n++){const x=(rnd()-.5)*760,z=(rnd()-.5)*760,a=rnd()*6.283,y0=W.terrain(x,z);if(y0<.6)continue;let ok=true;for(let d=0;d<L&&ok;d+=.6){const X=x-Math.sin(a)*d,Z=z-Math.cos(a)*d,y=W.terrain(X,Z);if(Math.abs(y-y0)>pente+d*.004||!libre(X,Z))ok=false}if(ok)return[x,y0,z,a]}return null};
const P=piste();if(!P)return'pas de piste';const pose=()=>{lache();cz.go(P[0],P[1]+.05,P[2]);cz.look(P[3],0);T(.3)};out.push('piste '+P.map(f2));
// run
pose();K.KeyW=1;T(1);out.push('marche '+f2(v()));K.ShiftLeft=1;let tt=0;T(1.2);out.push('course '+f2(v()));
// jump while running, keys held
{const x0=b.start.x,z0=b.start.z,v0=v();K.Space=1;let air=0,h=0,y0=feet();T(.05);K.Space=0;let vmin=99;T(1.2,()=>{air+=1/60;h=Math.max(h,feet()-y0);vmin=Math.min(vmin,v());if(cz.state.ground&&air>.1)return false});const va=v();T(.1);out.push('saut touches tenues : avant '+f2(v0)+' à la fin '+f2(va)+' puis '+f2(v())+' durée '+f2(air)+' hauteur '+f2(h)+' longueur '+f2(Math.hypot(b.start.x-x0,b.start.z-z0)))}
pose();K.KeyW=1;K.ShiftLeft=1;T(1);{const x0=b.start.x,z0=b.start.z,v0=v();K.Space=1;let air=0;T(.05);lache();T(1.2,()=>{air+=1/60;if(cz.state.ground&&air>.1)return false});out.push('saut touches lâchées : avant '+f2(v0)+' à la fin '+f2(v())+' longueur '+f2(Math.hypot(b.start.x-x0,b.start.z-z0)))}
// crouch
pose();K.KeyC=1;{let t=0;T(1,()=>{t+=1/60;if(haut()<1.16)return false});out.push('se baisser en '+f2(t)+' s, hauteur '+f2(haut()));K.KeyW=1;T(.6);out.push('baissé '+f2(v()));K.KeyC=0;t=0;T(1,()=>{t+=1/60;if(haut()>1.79)return false});out.push('se relever en '+f2(t))}
// walls taken while running
{let n=0,ok=0,pass=0,tps=0,trop=0,ref=0;const cas=[];const ray=(x,y,z,a,l)=>{const r=new cz.T.Ray(new cz.T.Vector3(x,y,z),new cz.T.Vector3(-Math.sin(a),0,-Math.cos(a)));return W.shot(r,l,null,true)};
 for(let i=0;i<60000&&n<(A.murs??90);i++){const x=(rnd()-.5)*760,z=(rnd()-.5)*760,a=rnd()*6.283;if(!libre(x,z))continue;const y=W.terrain(x,z),h=ray(x,y+.45,z,a,9);if(!h||h.distance<4.5||/arbre|sapin|pin|chene|bouleau/.test(h.e?.n??''))continue;if(Math.abs(h.normal?.x*Math.sin(a)+h.normal?.z*Math.cos(a))<.8)continue;const haut_=ray(x,y+1.95,z,a,h.distance+.8);if(haut_)continue;/* low enough */let ok2=true;for(let d=0;d<h.distance-.6;d+=.5)if(!libre(x-Math.sin(a)*d,z-Math.cos(a)*d))ok2=false;if(!ok2)continue;n++;
  const D=h.distance,X=x-Math.sin(a)*(D-.42),Z=z-Math.cos(a)*(D-.42);
  // reference: standing against it
  lache();cz.go(X,W.terrain(X,Z)+.05,Z);cz.look(a,0);T(.15);const f0=feet();K.KeyW=1;T(.12);K.Space=1;let m0=0;T(1.1,()=>{m0=Math.max(m0,feet()-f0)});lache();T(.4);const r0=(b.start.x-x)*-Math.sin(a)+(b.start.z-z)*-Math.cos(a),R0=r0>D-.15;
  // running, the jump key close to the wall
  cz.go(x,y+.05,z);cz.look(a,0);T(.1);K.KeyW=1;K.ShiftLeft=1;let t=0,t1=0,m=0,g0=feet(),done=0;T(2.6,()=>{t+=1/60;const d=(b.start.x-x)*-Math.sin(a)+(b.start.z-z)*-Math.cos(a);if(D-d<1.6&&!K.Space){K.Space=1;t1=t}m=Math.max(m,feet()-g0);if(d>D+.45){done=1;return false}});if(R0)ref++;if(done){ok++;tps+=t-t1}if(done&&R0)pass++;if(m>f2(m0)+.95&&m>3)trop++;cas.push([h.e?.n,f2(m0),R0?1:0,done,f2(t-t1),f2(m)]);lache();T(.1)}
 out.push('murs '+n+' : franchis à l’arrêt '+ref+', en courant '+ok+' (dont possibles à l’arrêt '+pass+'), temps moyen '+f2(tps/Math.max(1,ok))+' s, trop haut '+trop);if(A.cas)out.push(cas.map(c=>c.join(' ')).join('\n'))}
return out.join('\n')
