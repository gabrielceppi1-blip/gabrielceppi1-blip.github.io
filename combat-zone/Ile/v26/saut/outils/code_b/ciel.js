// The sky of an hour and of a weather (heure.js): its blue, its clouds lit by the sun, the moon, the stars; and the light it gives to everything.
import * as T from 'three';
/** A cloth of noise that repeats: four sizes, made once. */
function bruit(n=256){const D=new Uint8Array(n*n*4),val=(p,g)=>{const R=new Float32Array(p*p);let s=g;for(let i=0;i<p*p;i++){s=(s*16807)%2147483647;R[i]=s/2147483647}return(x,y)=>{const X=x*p,Y=y*p,i=Math.floor(X),j=Math.floor(Y),a=X-i,b=Y-j,u=a*a*(3-2*a),v=b*b*(3-2*b),q=(k,l)=>R[((l%p+p)%p)*p+(k%p+p)%p];return(q(i,j)*(1-u)+q(i+1,j)*u)*(1-v)+(q(i,j+1)*(1-u)+q(i+1,j+1)*u)*v}};
 const C=[[4,11],[8,23],[16,37],[32,51]].map(([p,g])=>{const O=[0,1,2,3].map(k=>val(p<<k,g+k*97)).filter((_,k)=>(p<<k)<=n/2);return(x,y)=>{let s=0,a=.5,w=0;for(const o of O){s+=o(x,y)*a;w+=a;a*=.52}return s/w}});for(let j=0;j<n;j++)for(let i=0;i<n;i++)for(let k=0;k<4;k++)D[(j*n+i)*4+k]=255*Math.min(1,Math.max(0,(C[k]((i+.5)/n,(j+.5)/n)-.5)*1.7+.5));
 const t=new T.DataTexture(D,n,n);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return t}
export const NUEES={value:null};
const FR=`varying vec3 d;uniform sampler2D br;uniform vec3 zen,hor,halo,sol,lune,nua,omb,bru,cha,cap;uniform float nuages,nuit,temps,vrai,force,tourN,haute;uniform sampler2D nA,nB,nC;
float h21(vec3 p){p=fract(p*vec3(.1031,.1030,.0973));p+=dot(p,p.yxz+33.33);return fract((p.x+p.y)*p.z);}
void main(){vec3 n=normalize(d);float y=max(n.y,0.),s=max(dot(n,cap),0.);
 /* the blue: deep above, clear at the foot, warm around the light */
 float k=pow(1.-y,2.6),b=pow(1.-y,9.);vec3 c=mix(zen,hor,k*.62+b*.38);vec3 hz=normalize(vec3(cap.x,.0,cap.z)+1e-4);float cote=.5+.5*dot(normalize(vec3(n.x,0.,n.z)+1e-4),hz);c+=halo*(pow(s,5.)*.20+pow(s,28.)*.34+b*cote*cote*.30);c*=mix(1.,.80+.34*cote,k);
 /* stars, that the haze takes at the foot */
 if(nuit>.02){vec3 q=n*170.,i=floor(q),f=fract(q)-.5;float r=h21(i);vec3 o=(vec3(h21(i+7.1),h21(i+3.3),h21(i+11.7))-.5)*.6;float e=smoothstep(.22,.0,length(f-o))*step(.965,r)*(.35+.65*fract(r*91.7));float voie=smoothstep(.55,.0,abs(dot(n,normalize(vec3(.42,.55,-.72)))+.10*(texture2D(br,n.xz*.8).r-.5)));e+=smoothstep(.16,.0,length(f+o*.7))*step(.90,fract(r*17.3))*.35*voie;c+=(e*mix(vec3(.75,.85,1.15),vec3(1.2,1.05,.85),fract(r*53.))*1.5+voie*vec3(.012,.016,.030))*nuit*smoothstep(.02,.28,y)*vrai;
  /* the full moon */float m=dot(n,lune);if(m>.9990){vec3 u=normalize(cross(lune,vec3(0.,1.,0.))),v=cross(u,lune);vec2 w=vec2(dot(n,u),dot(n,v))*36.;float t=texture2D(br,w*.10+.3).g*.7+texture2D(br,w*.31).b*.3,D=smoothstep(.99962,.99968,m);c=mix(c,vec3(1.55,1.62,1.75)*(.62+.50*t),D*nuit*vrai);}c+=vec3(.16,.21,.33)*(pow(max(m,0.),90.)*.55+pow(max(m,0.),1200.)*.9)*nuit;}
 /* the disc of the sun */c+=sol*vrai*(1.-nuit)*(smoothstep(.99988,.99994,s)*26.+pow(s,1500.)*1.6+pow(s,140.)*.22)*(1.-.85*smoothstep(.6,.95,nuages));
 /* the clouds: true ones, photographed, that the hour lights again. nA: small ones of fine weather, nB: a high flock, nC: a closed sky */
 if(n.y>-.02){float e=asin(clamp(n.y,-1.,1.))*57.29578,u=atan(n.z,n.x)*.15915494;vec2 q=vec2(u+tourN,(90.-max(e,-5.))/95.625);float lo=max(0.,log2(length(fwidth(n))*.159*4096.)-.35);vec3 A=textureLod(nA,q,lo).rgb,B=textureLod(nB,q+vec2(.31,0.),lo).rgb,C_=textureLod(nC,q+vec2(.1,0.),lo).rgb;
  float ka=smoothstep(.10,.34,nuages)*(1.-smoothstep(.70,.92,nuages)*.6),kb=haute*smoothstep(.16,.45,nuages)*(1.-.4*smoothstep(.7,.95,nuages)),kc=smoothstep(.62,.95,nuages);vec4 L=vec4(0.);
  #define NUEE(T_,k,dur){float al=smoothstep(.10,.92,T_.g)*(k);float r=clamp(T_.r+(T_.b-.5)*.22,0.,1.),bo=(1.-smoothstep(.25,.95,T_.g));vec3 cl=mix(omb,nua,smoothstep(.22,.78,r)*dur+(1.-dur)*.45);/* near the light the thin edges burn */cl+=halo*pow(s,7.)*(.25+1.5*bo)*(1.-.75*kc);cl=mix(cl,cl*(.75+.5*cote)+halo*b*cote*.35,.55);L=vec4(mix(L.rgb,cl,al),al+L.a*(1.-al));}
  NUEE(B,kb*.92,.85) NUEE(A,ka,1.) NUEE(C_,kc,.60)
  float bas=smoothstep(-.005,.10,n.y);L.rgb=mix(mix(hor,L.rgb,.45),L.rgb,bas);c=mix(c,L.rgb/max(L.a,1e-3)*step(.001,L.a)+c*(1.-step(.001,L.a)),L.a*mix(.55,1.,bas));}
 /* the foot of the sky is the haze */c=mix(c,bru+cha*(.20*cote*cote+.5*pow(s,8.)),smoothstep(.16,-.01,n.y)*.86);
 if(n.y<0.&&vrai<.5)c=mix(bru,vec3(.13,.125,.085)*(sol*force*.16+zen*1.4),smoothstep(0.,-.12,n.y));
 gl_FragColor=vec4(max(c,vec3(0.)),1.);
 #include <tonemapping_fragment>
 #include <colorspace_fragment>
}`;
/** The dome. va(E): takes the words of etat(); lumiere(): the light it gives, made again by small steps (a hundredth of the sky at a time is enough, nobody sees it). */
export function ciel({gl,scene,nuees={}}){NUEES.value??=bruit();const v=()=>({value:new T.Vector3}),U={br:NUEES,brume:{value:0},teinte:{value:new T.Vector3(1,1,1)},zen:v(),hor:v(),halo:v(),sol:v(),lune:v(),nua:v(),omb:v(),bru:v(),cha:v(),cap:v(),nuages:{value:.3},haute:{value:.7},tourN:{value:0},nA:{value:null},nB:{value:null},nC:{value:null},nuit:{value:0},temps:{value:0},vrai:{value:1},force:{value:1}},m=new T.ShaderMaterial({side:T.BackSide,depthWrite:false,uniforms:U,vertexShader:'varying vec3 d;void main(){d=position;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:FR}),dome=new T.Mesh(new T.SphereGeometry(1200,48,24),m);dome.frustumCulled=false;dome.renderOrder=-1;const pm=new T.PMREMGenerator(gl);let env=null;U.nA.value=nuees.leger??null;U.nB.value=nuees.haut??null;U.nC.value=nuees.plein??null;
 return{dome,U,va(E){for(const k of['zen','hor','halo','sol','lune','nua','omb','bru','cha','cap'])U[k].value.set(...E[k]);U.nuages.value=E.nuages;U.tourN.value=.5947-Math.atan2(E.soleil[2],E.soleil[0])/6.28318530718;U.nuit.value=E.nuit;U.force.value=E.force},lumiere(){const s=new T.Scene,o=new T.Mesh(dome.geometry,m),t=gl.toneMapping,k=U.vrai.value;s.add(o);U.vrai.value=0;gl.toneMapping=T.NoToneMapping;const e=pm.fromScene(s,.02,1,1500);gl.toneMapping=t;U.vrai.value=k;scene.environment=e.texture;env?.dispose();env=e}}}
