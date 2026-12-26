// The wall of the zone: a front of embers and red dust one sees from the other end of the map, a line of fire where it touches the ground, and a player who is warned before it is on him.
import * as T from 'three';
const CSS=`#front{position:absolute;left:50%;top:21.5%;transform:translateX(-50%);display:none;align-items:center;gap:calc(14*var(--u,1px));padding:calc(7*var(--u,1px)) calc(22*var(--u,1px)) calc(8*var(--u,1px)) calc(14*var(--u,1px));background:rgba(38,13,6,.80);border-left:calc(5*var(--u,1px)) solid #ff8a3a;color:#fff;white-space:nowrap;font-weight:700;font-size:max(15px,calc(27*var(--u,1px)));line-height:1.12;zoom:var(--ath,1)}
#front svg{width:calc(50*var(--u,1px));height:calc(50*var(--u,1px));min-width:26px;min-height:26px;flex:none}#front small{display:block;font-size:max(13px,calc(23*var(--u,1px)));font-weight:600;color:#ffd2b0}
#front.dans{background:rgba(142,24,10,.90);border-left-color:#fff}#front.dans small{color:#fff}#front.pres svg{animation:front_ .5s ease-in-out infinite alternate}@keyframes front_{to{opacity:.45}}
#lueur{position:absolute;left:50%;top:50%;width:230vmax;height:230vmax;margin:-115vmax;opacity:0;pointer-events:none;background:conic-gradient(from -62deg at 50% 50%,transparent 0deg,rgba(255,96,24,.85) 62deg,transparent 124deg);-webkit-mask:radial-gradient(circle,transparent 0 30vmin,#000 78vmin);mask:radial-gradient(circle,transparent 0 30vmin,#000 78vmin)}
#gaz{background:radial-gradient(ellipse at center,rgba(196,66,22,.20) 0 22%,rgba(150,36,10,.80))!important}#gaz:after{content:"";position:absolute;inset:0;box-shadow:inset 0 0 14vmin rgba(255,88,24,.75);animation:gaz_ 1s ease-in-out infinite alternate}@keyframes gaz_{from{opacity:.35}}
body.spec :is(#front,#lueur),body.achat :is(#front,#lueur),body.stand :is(#front,#lueur){display:none!important}`;
const VS='varying vec2 u;varying float d;void main(){u=uv;vec4 p=modelViewMatrix*vec4(position,1.);d=-p.z;gl_Position=projectionMatrix*p;}';
const BRUIT='float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}float n(vec2 p,float w){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);float a=mod(i.x,w),b=mod(i.x+1.,w);return mix(mix(h(vec2(a,i.y)),h(vec2(b,i.y)),f.x),mix(h(vec2(a,i.y+1.)),h(vec2(b,i.y+1.)),f.x),f.y);}';
/* The grain keeps its size in metres while the circle shrinks: each scale gives way to the next one, nothing jumps. */
const FS=`varying vec2 u;varying float d;uniform float t,r,haut;${BRUIT}
void main(){float L=log2(max(r,1.)*6.2832/20.),b=floor(L),k=L-b,w=exp2(max(b,2.)),y=u.y*haut/(r*6.2832/w);
 vec2 p=vec2(u.x*w,y*.62-t*.15);p+=.55*vec2(n(p*2.+vec2(0.,t*.05),w*2.)-.5,n(p*2.+vec2(0.,7.3-t*.08),w*2.)-.5);
 float s=0.,m=0.,e=1.;for(int i=0;i<4;i++){float q=i==0?1.-k*.6:i==3?.12+k*.2:exp2(-float(i))*(1.+k*.4);s+=n(p*e-vec2(0.,t*.10*e),w*e)*q;m+=q;e*=2.;}s/=m;
 /* tongues of fire that climb, high near the ground and torn above; sparks */float f=n(vec2(p.x*3.,y*1.15-t*.95),w*3.)*.55+n(vec2(p.x*7.,y*2.6-t*2.1),w*7.)*.30+n(vec2(p.x*16.,y*6.-t*4.),w*16.)*.15;f=smoothstep(.50,.80,f+.10*(1.-u.y*2.6))*smoothstep(.62,.06,u.y);
 float g=smoothstep(.955,.99,n(vec2(u.x*w*48.,y*48.-t*9.),w*48.))*smoothstep(.85,.2,u.y);
 float a=mix(.54,.93,smoothstep(.28,.62,s));a*=smoothstep(1.,.40,u.y+.20*(s-.5));a=max(a,max(f*.92,g*.9));a*=smoothstep(.15,1.6,d);
 vec3 c=mix(vec3(.17,.018,.008),vec3(.60,.095,.016),smoothstep(.24,.76,s));c=mix(c,mix(vec3(1.05,.20,.022),vec3(1.8,.62,.085),f),f*.85)+vec3(2.4,.85,.16)*g;gl_FragColor=vec4(c,a);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`;
export function front({scene,W,phone,$,tone,yaw,roule}){const st=document.createElement('style');st.textContent=CSS;document.head.append(st);
 const mat=new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,uniforms:{t:W.temps,r:{value:500},haut:{value:178}},vertexShader:VS,fragmentShader:FS});
 // The line of fire: it follows the ground on both sides of the place where the wall is nearest.
 const N=phone?90:260,PAS=1.25,g=new T.BufferGeometry,P=new Float32Array((N+1)*4*3),U=new Float32Array((N+1)*4*2),X=[];for(let i=0;i<=N;i++){const o=i*8;U.set([i*PAS,1,i*PAS,0,i*PAS,0,i*PAS,1],o);if(i<N){const a=i*4;X.push(a,a+1,a+4,a+1,a+5,a+4,a+2,a+3,a+6,a+3,a+7,a+6)}}g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('uv',new T.BufferAttribute(U,2));g.setIndex(X);
 const feu=new T.Mesh(g,new T.ShaderMaterial({transparent:true,depthWrite:false,side:T.DoubleSide,blending:T.AdditiveBlending,polygonOffset:true,polygonOffsetFactor:-3,polygonOffsetUnits:-3,uniforms:{t:W.temps,L:{value:N*PAS}},vertexShader:VS,fragmentShader:`varying vec2 u;varying float d;uniform float t,L;${BRUIT}void main(){float q=n(vec2(u.x*.55,u.y*1.6-t*1.5),4096.)*.6+n(vec2(u.x*1.7,u.y*3.-t*2.6),4096.)*.4,a=pow(1.-u.y,1.7)*smoothstep(.05,.75,q+(1.-u.y)*.55);a*=smoothstep(0.,18.,u.x)*smoothstep(L,L-18.,u.x)*smoothstep(.1,1.2,d);gl_FragColor=vec4(mix(vec3(1.05,.15,.015),vec3(2.1,.80,.14),pow(1.-u.y,3.)*q*1.5)*a,a);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
 }`}));feu.frustumCulled=false;feu.renderOrder=4;feu.visible=false;scene.add(feu);let cle='';
 function ligne(z,p){const a0=Math.atan2(p.z-z.z,p.x-z.x),k=[z.x.toFixed(1),z.z.toFixed(1),z.r.toFixed(1),Math.round(a0*z.r/2)].join();if(k===cle)return;cle=k;const da=Math.min(PAS/Math.max(z.r,.6),6.2832/N),y=(x,q)=>Math.max(W.terrain(x,q),-.05);for(let i=0;i<=N;i++){const a=a0+(i-N/2)*da,cx=Math.cos(a),cz=Math.sin(a),x=z.x+cx*z.r,q=z.z+cz*z.r,b=Math.max(0,z.r-2.4),x1=z.x+cx*b,q1=z.z+cz*b,h=y(x,q),o=i*12;P[o]=x;P[o+1]=h+4.2;P[o+2]=q;P[o+3]=x;P[o+4]=h-.3;P[o+5]=q;P[o+6]=x;P[o+7]=h+.10;P[o+8]=q;P[o+9]=x1;P[o+10]=y(x1,q1)+.10;P[o+11]=q1}g.attributes.position.needsUpdate=true}
 const lu=document.createElement('div'),bo=document.createElement('div');lu.id='lueur';bo.id='front';bo.innerHTML='<svg viewBox="0 0 24 24"><path d="M12 2 20 20 12 15.6 4 20Z" fill="#fff"/></svg><div><span></span><small></small></div>';$('ath').prepend(lu);$('ath').append(bo);const fl=bo.firstChild,t1=bo.querySelector('span'),t2=bo.querySelector('small');
 let av=null,vit=0,bip=0,son=0,vu='';const S={e:0,vit:0,eta:0,dit:''},ecrit=(e,v)=>{if(e.textContent!==v)e.textContent=v};
 function stop(){if(!feu.visible&&!vu)return;feu.visible=false;lu.style.opacity=0;bo.style.display='none';vu='';av=null;vit=0;S.dit='';if(son){son=0;roule?.('braises_boucle',0)}}
 /** Each picture. G: the match; p: where the player is; on: he is on foot, alive, in a Battle Royale. */
 function tick(dt,G,p,on,mur){const z=G.zone;mat.uniforms.r.value=Math.max(z.r,1);mat.uniforms.haut.value=mur;feu.visible=true;ligne(z,p);const dx=p.x-z.x,dz=p.z-z.z,D=Math.hypot(dx,dz),e=z.r-D;S.e=e;
  /* how fast it comes, the steps of the player left out */if(av&&dt>0){const v=(av.r-Math.hypot(p.x-av.x,p.z-av.z)-e)/dt;vit+=(Math.max(0,Math.min(60,v))-vit)*(1-Math.exp(-dt*3))}av={x:z.x,z:z.z,r:z.r};S.vit=vit;
  const n=G.next,sauf=!n||Math.hypot(p.x-n.x,p.z-n.z)<n.r-1,prox=Math.max(0,1-Math.max(0,e)/75)*(on?1:0),v=on?(G.outside?.42:prox*prox*.40):0;if(roule&&Math.abs(v-son)>.015){son=v;roule('braises_boucle',v,.72)}
  let a='',b='',k='',vers=0;const eta=vit>.15?e/vit:1e9;S.eta=eta;const W_=Math.atan2(-dx,-dz)/* towards the outside */;
  if(on&&G.outside){a='Tu es dans la zone, sors !';b=`Bord à ${Math.max(1,Math.ceil(-e))} m, suis la flèche`;k='dans';vers=W_+Math.PI}
  else if(on&&G.closing&&!sauf&&e<130&&vit>.15){a='La zone arrive';b=`${Math.max(1,Math.round(e))} m, sur toi dans ${Math.max(1,Math.ceil(eta))} s`;k=eta<8?'pres':'loin';vers=W_}
  else if(on&&!G.closing&&!sauf&&G.left<=20&&n){const q=Math.hypot(p.x-n.x,p.z-n.z)-n.r;a=`La zone se referme dans ${Math.max(1,Math.ceil(G.left))} s`;b=`Cercle blanc à ${Math.max(1,Math.round(q))} m, suis la flèche`;k='loin';vers=Math.atan2(-(n.x-p.x),-(n.z-p.z))}
  S.dit=a&&a+' / '+b;if(k!==vu){vu=k;bo.style.display=k?'flex':'none';bo.className=k}if(k){ecrit(t1,a);ecrit(t2,b);fl.style.transform=`rotate(${yaw()-vers}rad)`}
  const o=!on||G.outside?0:G.closing&&!sauf?Math.pow(Math.max(0,1-e/70),1.3)*.85:Math.pow(Math.max(0,1-e/14),1.3)*.5;lu.style.opacity=o.toFixed(3);if(o>.004)lu.style.transform=`rotate(${yaw()-W_}rad)`;
  if(k==='pres'||k==='dans'){if((bip-=dt)<=0){bip=k==='dans'?1:eta<4?.42:.8;tone(k==='dans'?300:eta<4?880:660,.06,.10)}}else bip=0}
 return{mat,feu,S,tick,stop}}
