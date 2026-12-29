// The living paints: eight matters that move on the weapon, and the bullets that go with them. One patch for all of them, one drawn picture of noise, no light in the scene.
import * as T from 'three';
/** Seamless noise, as in camos.js. */
const rnd=s=>()=>(s=Math.imul(s^s>>>15,2246822507)+0x9e3779b9|0,((s^s>>>13)>>>0)/4294967296);
/** b: colour of the bullets (light), p: colours of the still picture before it comes, m and g: metal and roughness, d: the sentence of the shop. */
export const VIFS={
 encre:{t:'Encre violette',r:4,c:12000,b:[[.44,.07,1]],p:['#1a0538','#6a2bd0'],d:'Une encre profonde qui coule sous une peau de verre, veinée de lilas.',
  s:`vec4 a=N3(q*1.7+vec3(.0,t*.008,t*.016));vec3 p=q*2.4+(a.rgb-.5)*.80+vec3(t*.005,-t*.008,t*.024)-V*.03;vec4 b=N3(p),c=N3(p*2.2+(b.rgb-.5)*.36+V*.05+7.);
   float d=smoothstep(.12,.92,b.r*.72+c.r*.28),w=b.r*11.+c.r*2.6+a.r*4.,fw=fwidth(w),u=1.-abs(sin(w)),fil=pow(u,7.)*smoothstep(.22,.55,b.r+.25*c.r)*(1.-smoothstep(.45,1.5,fw)),fin=pow(1.-abs(sin(w*2.3+c.g)),8.)*smoothstep(.35,.75,d)*(1.-smoothstep(.12,.45,fw));
   A=mix(vec3(.008,.001,.026),vec3(.046,.006,.190),smoothstep(.0,.55,d));A=mix(A,vec3(.165,.016,.455),smoothstep(.45,1.,d));A+=vec3(.52,.27,.90)*(fil*.60+fin*.20);
   float br=.5+.5*sin(t*.8+q.z*10.+a.r*8.);E=vec3(.055,.006,.200)*smoothstep(.2,1.,d)*(.6+.6*br)+vec3(.46,.20,.95)*(fil*.62+fin*.20)*(.25+.85*br*br);R=.09;M=.05;`},
 aurore:{t:'Nuit polaire',r:4,c:11000,b:[[.10,1,.55]],p:['#04121c','#1fbf86'],d:'Une aurore boréale glisse le long du canon, sous un ciel plein d’étoiles.',
  s:`float z=q.z+t*.0045;vec4 a=N3(vec3(q.x,q.y,z)*1.3);float zz=z*3.+(a.r-.5)*.9,ra=texture2D(vN,vec2(zz*1.9,q.y*.35+t*.006)).r*.65+texture2D(vN,vec2(zz*5.3+.4,q.y*.5-t*.01)).r*.45;
   vec3 g=vec3(0.);for(int i=0;i<2;i++){float k=float(i),y=q.y*(7.5+k*3.)+(texture2D(vN,vec2(z*(1.1+k*.7)+t*.004,.2+k*.45)).r-.5)*2.9+t*.017*(1.-k*2.)+k*.5+q.x*3.,f=fract(y),c=smoothstep(.0,.07,f)*exp(-f*3.0)*(1.-smoothstep(.75,1.,f));
    vec3 col=mix(vec3(.06,1.,.42),vec3(.02,.55,.72),smoothstep(.04,.34,f));col=mix(col,vec3(.58,.10,.82),smoothstep(.22,.62,f));g+=col*c*(k<.5?1.:.55)*smoothstep(.22,.62,texture2D(vN,vec2(z*.8-t*.007,.7+k*.2)).r+.12);}
   g*=.35+ra*1.15;float cl=dot(g,vec3(.33)),st=smoothstep(.42,.80,N3(q*4.+3.).a)*(.45+.55*sin(t*2.3+q.z*210.+q.y*90.));
   A=mix(vec3(.003,.008,.022),vec3(.008,.024,.050),a.r)+g*.20;E=g*.68+vec3(.75,.85,1.)*max(st,0.)*.75*(1.-min(1.,cl*2.5));R=.15;M=.1;`},
 braise:{t:'Braise vive',r:3,c:8000,b:[[1,.30,.03]],p:['#120d0b','#d2450c'],d:'Sous la cendre noire, le feu respire encore.',
  s:`vec4 a=N3(q*2.2+t*.004),c=N3(q*4.2+(a.rgb-.5)*.22);float k=c.b,ash=N3(q*13.).r,re=.5+.5*sin(t*.95+a.r*13.+q.z*5.);re=re*re;
   float h=1.-smoothstep(.02,.11+.10*re,k),w=1.-smoothstep(.0,.42,k);float hot=h*(.35+.85*re)*smoothstep(.34,.62,a.r+.10*re);
   A=mix(vec3(.030,.027,.026),vec3(.15,.14,.135),smoothstep(.45,.75,ash)*smoothstep(.15,.5,k))*(.7+.5*ash);A=mix(A,vec3(.02,.006,.003),h);
   E=vec3(1.5,.24,.018)*hot+vec3(1.4,.85,.22)*hot*hot*hot*.5+vec3(.34,.030,.003)*w*w*(.25+.75*re)*smoothstep(.36,.60,a.r);R=.92-.2*h;M=.0;`},
 foudre:{t:'Ciel d’orage',r:4,c:10000,b:[[.45,.72,1]],i:.22,p:['#141a24','#a9ccff'],d:'Un ciel lourd et noir. De temps en temps, l’éclair court d’un bout à l’autre.',
  s:`vec4 a=N3(q*1.5+vec3(0.,t*.005,t*.012)),b=N3(q*2.9+(a.rgb-.5)*.55+vec3(0.,0.,t*.018));float cl=smoothstep(.22,.80,b.r*.62+a.r*.38);A=mix(vec3(.007,.009,.015),vec3(.105,.125,.165),cl*cl);A+=vec3(.05,.055,.065)*smoothstep(.72,.95,b.r);
   float e=0.,s=0.,S=vW.y>.5?q.x:q.y;for(int i=0;i<2;i++){float T=t*(i==0?.45:.31)+float(i)*.5,n=floor(T),f=fract(T),r=fract(sin(n*12.9898+float(i)*4.1)*43758.5),z=q.z*(r>.5?1.:-1.);
    float y0=(texture2D(vN,vec2(z*1.6+r*7.,r)).r-.5)*.085+(texture2D(vN,vec2(z*7.+r*3.,r+.3)).r-.5)*.034+(texture2D(vN,vec2(z*27.,r+.6)).r-.5)*.010,y1=y0+(texture2D(vN,vec2(z*3.3+r*5.,r+.8)).r-.44)*.13+(texture2D(vN,vec2(z*19.,r+.9)).r-.5)*.014;
    float d=abs(fract((S-y0)/.15+r)-.5)*.15,d1=abs(fract((S-y1)/.15+r)-.5)*.15,on=smoothstep(.0,.03,f)*(1.-smoothstep(.12,.46,f))*(.55+.45*step(.35,fract(f*27.))),x=z*1.2+.6-f*13.;
    float l0=(1.-smoothstep(.0006,.0019,d))+.75*(1.-smoothstep(.0002,.0012,d1))+.26*exp(-d*140.)+.12*exp(-d1*170.);e+=l0*on*(1.-smoothstep(-.1,.15,x));s+=on*smoothstep(.30,.75,a.r+(r-.5)*.3);}
   A+=vec3(.05,.07,.12)*s;E=vec3(.62,.86,1.55)*e*1.5+vec3(.09,.14,.32)*s*(.25+cl*.9);R=.30;M=.25;`},
 huile:{t:'Huile sur l’eau',r:3,c:9000,b:[[1,.20,.62],[.12,.85,.90],[1,.72,.16],[.42,.30,1]],p:['#0b0d12','#5a3a86'],d:'Un film d’huile sur une eau noire : ses couleurs changent quand tu bouges, tes balles aussi.',
  s:`vec4 a=N3(q*1.2+vec3(t*.006,0.,t*.010));vec3 p=q*vec3(1.6,2.2,1.2)+(a.rgb-.5)*.95+vec3(0.,t*.007,-t*.012);vec4 b=N3(p);float e=b.r*.80+a.r*.55,h=fract(e*1.25+(1.-fr0)*.75+t*.014)*4.;
   vec3 c=mix(vec3(.020,.040,.30),vec3(.0,.29,.31),smoothstep(0.,1.,h));c=mix(c,vec3(.80,.47,.15),smoothstep(1.,1.9,h));c=mix(c,vec3(.44,.030,.22),smoothstep(1.9,2.9,h));c=mix(c,vec3(.020,.040,.30),smoothstep(3.,4.,h));
   float film=smoothstep(.44,.72,e),bd=1.-smoothstep(.0,.16,abs(film-.22)),li=pow(1.-abs(sin(e*24.+b.g)),6.)*film;
   A=mix(vec3(.004,.006,.011),c*(.72+.4*b.r),film)+vec3(.42,.36,.22)*bd*.20+c*li*.45;E=c*film*vec3(.055,.055,.060)*(1.+li*1.5);R=mix(.04,.17,film);M=mix(.05,.72,film);`},
 glace:{t:'Glace de lac',r:3,c:8500,b:[[.40,.88,1]],p:['#0c3446','#bfeaf4'],d:'Une glace claire, fendue et éclairée du dedans par une lumière qui passe.',
  s:`vec4 a=N3(q*1.7);vec3 j=(a.rgb-.5)*.12;float c1=N3(q*2.3+j).b,c2=N3(q*3.6+j*1.6-V*.055+5.).b,c3=N3(q*1.9-V*.12+2.).b;vec4 g=N3(q*8.);
   float k1=1.-smoothstep(.0,.026,c1),h1=1.-smoothstep(.0,.16,c1),k2=1.-smoothstep(.0,.040,c2),k3=1.-smoothstep(.0,.13,c3),bu=smoothstep(.45,.85,N3(q*3.-V*.05).a),ne=smoothstep(.55,.86,a.r+.16*(g.r-.5));
   float li=pow(.5+.5*sin(q.z*7.-t*.75+a.r*4.),3.);A=mix(vec3(.003,.030,.060),vec3(.022,.170,.250),smoothstep(.20,.80,a.r+.15*k3));A+=vec3(.05,.13,.16)*k3*.7;A=mix(A,vec3(.50,.66,.70),ne*.62);
   A+=vec3(.66,.80,.84)*(k1*.80+h1*h1*.10+k2*.22+bu*.26);E=vec3(.006,.085,.130)*(.12+li*1.9)*(.35+a.r)*(1.-ne*.6)+vec3(.16,.60,.80)*(k2*.40+k3*.16+bu*.25+k1*.10)*(.10+li);R=mix(.07,.50,max(ne*.8,k1*.6));M=.0;`},
 feuilles:{t:'Vent d’or',r:4,c:12000,b:[[1,.66,.12]],p:['#07130f','#d9a02e'],d:'Des feuilles d’or emportées par le vent sur une laque presque noire.',
  s:`vec3 n=abs(vCn);vec2 u=n.y>max(n.x,n.z)?vec2(-q.z,q.x):n.x>n.z?vec2(-q.z,q.y):q.xy;vec4 a=N3(q*1.7+vec3(0.,0.,t*.03));vec3 go=vec3(0.);float al=0.,sh=0.;
   for(int i=0;i<3;i++){float k=float(i),S=i==0?34.:i==1?52.:78.;vec2 p=u*S+vec2(-t*(1.15-.22*k),sin(t*.5+u.x*6.+k*2.)*.55+k*3.7)+(a.rg-.5)*.7;vec2 c=floor(p),f=fract(p)-.5;vec4 r=fract(sin(vec4(dot(c,vec2(127.1,311.7)),dot(c,vec2(269.5,183.3)),dot(c,vec2(41.3,289.1)),dot(c,vec2(97.7,17.3)))+k*7.)*43758.5453);
    if(r.x<.62){f-=(r.yz-.5)*.34;float an=r.w*6.2832+t*(r.y-.5)*1.9;vec2 g=vec2(f.x*cos(an)+f.y*sin(an),f.y*cos(an)-f.x*sin(an));float tu=.35+.65*abs(sin(t*(.5+r.z)+r.w*20.));g.y/=tu;float L=.30,x=clamp(g.x/L,-1.,1.),wd=.135*(1.-x*x)*(1.+.35*x);float d=abs(g.y)-wd,aa=fwidth(d)+.004,m=(1.-smoothstep(-aa,aa,d))*step(abs(g.x),L);
     float ne=1.-smoothstep(.0,.018+aa,abs(g.y)),sv=smoothstep(.6,1.,abs(sin((g.x+abs(g.y)*.8)*34.)));vec3 gc=mix(vec3(.52,.25,.035),vec3(1.,.66,.20),.25+.75*tu*(.45+.55*r.y))*(1.-.45*ne-.18*sv);m*=1.-.22*k;go=mix(go,gc,m*(1.-al*.9));al=max(al,m);sh=max(sh,(1.-smoothstep(-.02,.09,d))*step(abs(g.x),L+.05));}}
   A=mix(vec3(.004,.016,.013)+vec3(.010,.040,.030)*smoothstep(.4,.8,a.r),vec3(.002),sh*.6);A=mix(A,go,al);E=go*al*.16+vec3(.55,.33,.06)*al*pow(max(0.,sin(q.z*11.-t*1.1+a.r*6.)),8.)*.5;R=mix(.10,.26,al);M=mix(.1,.92,al);`},
 laque:{t:'Laque de sang',r:3,c:7500,b:[[1,.035,.05]],i:.2,p:['#2a0205','#b3101a'],d:'Une laque rouge profonde. Pose la main dessus : elle a un pouls.',
  s:`vec4 a=N3(q*1.9),b=N3(q*2.7+(a.rgb-.5)*.55-V*.045),c=N3(q*5.+(b.rgb-.5)*.3-V*.03);float T=fract(t*.62-(-q.z)*.42),pu=exp(-T*6.)+.62*exp(-abs(T-.24)*15.);float v=smoothstep(.80,.97,b.g),v2=smoothstep(.88,.985,c.g)*smoothstep(.35,.6,a.r);
   A=mix(vec3(.022,.0,.002),vec3(.36,.005,.010),smoothstep(.22,.85,a.r*.6+b.r*.4))*(.35+.75*fr0);A=mix(A,vec3(.008,.0,.001),(v*.8+v2*.5)*(1.-.7*min(1.,pu)));E=vec3(.26,.003,.007)*pu*(.12+.6*a.r)+vec3(1.25,.070,.050)*(v*.70+v2*.35)*pu*(.35+a.r)+vec3(.05,.0,.001)*(v+v2);R=.07;M=.10;`},
 nacre:{t:'Nacre sertie',r:4,c:15000,b:[[1,.80,.50],[1,.93,.86]],i:.5,p:['#8a6530','#efe3d2'],d:'Des perles de nacre serties une à une dans l’or brossé. Elles s’allument quand l’arme tourne.',
  s:`vec2 g=vA==0?q.zy:vA==1?q.xz:q.xy;vec2 a=g/.0058,s=vec2(1.,1.7320508),A1=mod(a,s)-s*.5,B1=mod(a-s*.5,s)-s*.5;bool k=dot(A1,A1)<dot(B1,B1);vec2 c=k?A1:B1,id=floor((a-c)*4.+.5);float d=length(c)*2.,fw=length(fwidth(a))*1.2,h1=fract(sin(dot(id,vec2(12.9898,78.233)))*43758.5453),h2=fract(h1*57.31),r=.70+.07*h1,w=vA==0?vW.x:vA==1?vW.y:vW.z;
   float pl=smoothstep(.56,.80,w),loin=1.-smoothstep(.35,.9,fw),b=(1.-smoothstep(r-.03-fw,r+.03+fw,d))*pl;vec2 m=c*2./r;float z=sqrt(max(.02,1.-min(dot(m,m),.98))),sg=vA==0?sign(vCn.x):vA==1?sign(vCn.y):sign(vCn.z);vec3 n=normalize(vA==0?vec3(sg*z,m.y,m.x):vA==1?vec3(m.x,sg*z,m.y):vec3(m.x,m.y,sg*z)),N0=normalize(vCn);n=normalize(mix(N0,n,loin));
   vec3 rf=reflect(-V,n);rf.x*=vCn.x>0.?-1.:1.;float ph=max(dot(n,V),0.),e1=pow(max(dot(rf,normalize(vec3(-.62,.70,.34))),0.),26.),e2=pow(max(dot(rf,normalize(vec3(-.66,.22,-.70))),0.),20.),e3=pow(max(dot(rf,normalize(vec3(-.70,-.20,.68))),0.),20.);
   vec3 ir=.5+.5*cos(6.2832*(vec3(.02,.36,.68)+(1.-ph)*.95+h2*.42+t*.012)),pe=mix(vec3(.80,.73,.67),ir*vec3(1.,.93,1.),.36)*(.10+.62*smoothstep(.05,1.,ph));
   float br=.86+.20*fract(sin(floor((vA==1?q.x:q.y)*5200.)*12.9898)*43758.5453)*loin,creux=1.-.72*smoothstep(r+.34,r+.02,d)*pl;vec3 or=vec3(1.,.745,.315)*br*creux;vec2 f=fract(q.zy*2600.+q.x*1700.)-.5;float gz=fract(sin(dot(floor(q.zy*2600.+q.x*1700.),vec2(41.3,17.7)))*9371.7),et=smoothstep(.985,1.,cos((dot(V,vec3(31.,23.,37.))+gz*6.2832)*1.))*step(.72,gz)*(1.-smoothstep(.15,.4,length(f)))*(1.-smoothstep(.25,.7,fwidth(q.z*2600.)))*(1.-b);
   A=mix(or*1.15,pe,b);E=(vec3(1.,.97,.93)*(e1*1.7+e2*.45)+ir*e3*.22)*b*(.35+.65*loin)+vec3(1.,.84,.50)*et*1.9;R=mix(.25,.13,b);M=mix(1.,.0,b);`}};
export const NOMS=Object.keys(VIFS).filter(k=>k!=='nacre');/* the page of the shop has eight places; the ninth is bought in the ARSENAL */
/** t: the clock of the paints. e: how much of their own light is left (less when the eye is on the sights). */
export const HEURE={value:0},FORCE={value:.7};
let arret=null;/** A still picture is taken at the best moment of its paint; then the clock goes on. */
export const pose=k=>arret=VIFS[k]?VIFS[k].i??1:null;
export const montre=()=>{HEURE.value=arret??performance.now()/1000%3600};
let bruit=null;
/** One picture of 512 for all of them. Red: clouds. Green: veins. Blue: cracks between cells. Alpha: dots. */
export function grain(n=512){if(bruit)return bruit;const F=(cells,seed,oct)=>{const f=new Float32Array(n*n),r=rnd(seed);let amp=1,sum=0;for(let o=0;o<oct;o++){const c=cells*2**o,g=Float32Array.from({length:c*c},r),X=new Uint16Array(n),X1=new Uint16Array(n),S=new Float32Array(n);for(let x=0;x<n;x++){const u=x/n*c,i=u|0,a=u-i;X[x]=i;X1[x]=(i+1)%c;S[x]=a*a*a*(a*(a*6-15)+10)}for(let y=0;y<n;y++){const j=X[y]*c,k=X1[y]*c,t=S[y];for(let x=0;x<n;x++){const s=S[x],A=g[j+X[x]],B=g[j+X1[x]],C=g[k+X[x]],D=g[k+X1[x]];f[y*n+x]+=amp*((A+(B-A)*s)*(1-t)+(C+(D-C)*s)*t)}}sum+=amp;amp*=.5}for(let i=0;i<f.length;i++)f[i]/=sum;return f};
 const d=new Uint8Array(n*n*4),a=F(4,11,6),b=F(5,29,4),w1=F(6,41,3),w2=F(6,53,3),C=9,r=rnd(97),P=Array.from({length:C*C},()=>[.12+.76*r(),.12+.76*r()]),K=38,Q=Array.from({length:K*K},()=>[r(),r(),r()]);
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const i=y*n+x,u=x/n*C+(w1[i]-.5)*.9,v=y/n*C+(w2[i]-.5)*.9,I=Math.floor(u),J=Math.floor(v);let m=9,k=9;for(let q=-1;q<2;q++)for(let p=-1;p<2;p++){const c=P[((J+q+C)%C)*C+(I+p+C)%C],z=Math.hypot(I+p+c[0]-u,J+q+c[1]-v);if(z<m){k=m;m=z}else if(z<k)k=z}
  const X=x/n*K,Y=y/n*K,e=Q[(Y|0)*K+(X|0)],s=e[2]<.22?Math.max(0,1-Math.hypot(X%1-.25-.5*e[0],Y%1-.25-.5*e[1])/(.10+.16*e[1])):0,o=i*4;
  d[o]=255*Math.min(1,Math.max(0,(a[i]-.5)*1.75+.5));d[o+1]=255*(1-Math.min(1,Math.abs(b[i]-.5)*3.4));d[o+2]=255*Math.min(1,k-m);d[o+3]=255*s}
 const t=new T.DataTexture(d,n,n);t.wrapS=t.wrapT=T.RepeatWrapping;t.magFilter=T.LinearFilter;t.minFilter=T.LinearMipmapLinearFilter;t.generateMipmaps=true;t.needsUpdate=true;return bruit=t}
const copies=new Map;
/** The same material, alive. The caller has already left the glass, the lights and the cartridges alone. */
export function vif(m,k){const key=m.uuid+k;if(copies.has(key))return copies.get(key);const n=m.clone(),before=m.onBeforeCompile,cle=m.customProgramCacheKey?.bind(m);n.name=m.name;
 n.onBeforeCompile=(s,r)=>{before?.call(m,s,r);/* the materials of the world already have a « vW »: theirs changes its name here, or nothing compiles and the weapon vanishes */for(const k of['vertexShader','fragmentShader'])s[k]=s[k].replace(/\bvW\b/g,'vWm');s.uniforms.vN={value:grain()};s.uniforms.vT=HEURE;s.uniforms.vE=FORCE;
  s.vertexShader='varying vec3 vCp,vCn,vCv;\n'+s.vertexShader.replace('#include <project_vertex>','#include <project_vertex>\nvCp=position;vCn=normal;vCv=inverse(mat3(modelViewMatrix))*(-mvPosition.xyz);');
  s.fragmentShader='varying vec3 vCp,vCn,vCv;uniform sampler2D vN;uniform float vT,vE;vec3 vL;float vR,vM_;vec3 vW;int vA,vB;float vK;\n/* the picture is laid from the side that faces it; a second side is read only near the edges */vec4 N1(vec3 q,float l,int k){return textureLod(vN,k==0?q.zy:k==1?q.xz:q.xy,l);}vec4 N3(vec3 q){vec3 a=dFdx(q),b=dFdy(q);float l=.5*log2(max(dot(a,a),dot(b,b))*262144.+1e-9)-.35;vec4 r=N1(q,l,vA);if(vK>.0)r=mix(r,N1(q,l,vB),vK);return r;}\n'+s.fragmentShader.replace('#include <map_fragment>',`#include <map_fragment>
  {vW=pow(abs(normalize(vCn)),vec3(6.));vW/=vW.x+vW.y+vW.z;vA=vW.x>vW.y&&vW.x>vW.z?0:vW.y>vW.z?1:2;vB=vA==0?(vW.y>vW.z?1:2):vA==1?(vW.x>vW.z?0:2):(vW.x>vW.y?0:1);{float a=vA==0?vW.x:vA==1?vW.y:vW.z,b=vB==0?vW.x:vB==1?vW.y:vW.z;vK=.5*smoothstep(.05,.5,b/(a+b));}vec3 q=vCp,V=normalize(vCv),A=vec3(0.),E=vec3(0.);float t=vT,R=.3,M=0.,fr0=abs(dot(V,normalize(vCn))),l=dot(diffuseColor.rgb,vec3(.3,.59,.11));${VIFS[k].s}
  float o=.55+.62*smoothstep(.0,.16,l);diffuseColor.rgb=A*o;vL=E*vE*(.45+.55*o);vR=R;vM_=M;}`)
  .replace('#include <lights_physical_fragment>','roughnessFactor=mix(roughnessFactor,vR,.80);metalnessFactor=mix(metalnessFactor,vM_,.92);totalEmissiveRadiance+=vL;\n#include <lights_physical_fragment>')};
 n.customProgramCacheKey=()=>(cle?.()??'')+'vif'+k;n.onBeforeRender=montre;copies.set(key,n);return n}
/** The still picture of a paint (menus, phones): its two colours first, then the drawing made once with the paint itself. */
let ouvre=null;export const images=f=>ouvre=f;
export function image(k,n=512){const e=document.createElement('canvas');e.width=e.height=n;const p=e.getContext('2d'),g=p.createLinearGradient(0,0,n,n),P=VIFS[k].p;g.addColorStop(0,P[0]);g.addColorStop(.5,P[1]);g.addColorStop(1,P[0]);p.fillStyle=g;p.fillRect(0,0,n,n);const q=ouvre?.(`menu_vif_${k}.webp`);let f=null,ok=false;q?.then?.(i=>{p.drawImage(i,0,0,n,n);ok=true;f?.()},()=>0);e.suite=g=>{f=g;if(ok)g()};return e}
/** The living paint that a weapon wears now, '' for all the others. */
export const peau=a=>{const k=a?.o?.userData.peau;return k&&VIFS[k]?k:''};
/** Asked by perso.js before it shows a painted weapon in the hands of a friend: nothing freezes. */
export const atelier={compile:null};
// ====================================================================================
// The bullets: a streak that stays a moment in the air, a spark where it ends, and the same matter when an enemy falls. Two draws in all, none when nothing flies.
export function eclats({scene,camera,gl,phone}){
const NT=phone?10:28,NG=phone?50:150,sec=()=>performance.now()/1000%3600,U={t:{value:0}},C={},BASE=new T.Color(5,2.6,.8);let tour=0,finT=-1,finG=-1;
for(const k in VIFS)C[k]=VIFS[k].b.map(b=>{const c=new T.Color(...b);return{k,c,/* what the tracer of everybody must be multiplied by */r:new T.Color(c.r*6/BASE.r,c.g*6/BASE.g,c.b*6/BASE.b),h:c.getHex()}});
/* golden tracers of the weapons found behind the steel door (quetes_secretes.js) */C['#or']=[[1,.62,.10],[1,.78,.30]].map(b=>{const c=new T.Color(...b);return{k:'#or',c,r:new T.Color(c.r*6/BASE.r,c.g*6/BASE.g,c.b*6/BASE.b),h:c.getHex()}});
/** The colour of the next bullet; vu: only looked at. */
const balle=(a,vu)=>{const k=typeof a==='string'?a:a?.tr?'#or':peau(a),L=C[k];return L?L[L.length>1?(vu?tour:tour++)%L.length:0]:null};
const at=(g,n,z,N)=>{const a=new T.InstancedBufferAttribute(new Float32Array(N*z),z);a.setUsage(T.DynamicDrawUsage);g.setAttribute(n,a);return a},met=(a,i,...v)=>{a.array.set(v,i*a.itemSize);a.needsUpdate=true};
const mk=(g,n,vs,fs)=>{g.instanceCount=n;const o=new T.Mesh(g,new T.ShaderMaterial({uniforms:U,vertexShader:vs,fragmentShader:fs,transparent:true,depthWrite:false,fog:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,side:T.DoubleSide}));o.frustumCulled=false;o.visible=false;o.renderOrder=8;o.userData.vif=true;scene.add(o);return o};
// ---------- The streak ----------
const g1=new T.InstancedBufferGeometry;{const p=new T.PlaneGeometry(1,1,1,14).translate(0,.5,0);g1.setAttribute('position',p.attributes.position);g1.setIndex(p.index)}
const tA=at(g1,'iA',4,NT),tB=at(g1,'iB',4,NT),tC=at(g1,'iC',4,NT);let nT=0;
const trait=mk(g1,NT,`attribute vec4 iA,iB,iC;uniform float t;varying vec2 u;varying vec3 c;varying float x,a,L,s;void main(){a=t-iA.w;L=distance(iA.xyz,iB.xyz);c=iC.rgb;s=iC.w;float k=position.y*position.y;x=k*L;u=vec2(position.x*2.,k);if(a>.5||a<0.){gl_Position=vec4(2.,2.,2.,1.);return;}
 vec3 A=(viewMatrix*vec4(iA.xyz,1.)).xyz,B=(viewMatrix*vec4(iB.xyz,1.)).xyz,p=mix(A,B,k),d=cross(normalize(B-A),normalize(p));p+=normalize(d+vec3(1e-5))*position.x*iB.w*(1.+a*2.2)*(1.+max(0.,-p.z)*.030);gl_Position=projectionMatrix*vec4(p,1.);}`,
`uniform float t;varying vec2 u;varying vec3 c;varying float x,a,L,s;float h(float n){return fract(sin(n*12.9898)*43758.5);}float N(float n){float i=floor(n),f=fract(n);return mix(h(i),h(i+1.),f*f*(3.-2.*f));}
 void main(){float vu=1.-smoothstep(a*430.,a*430.+5.,x),old=max(0.,a-x/430.),e=exp(-old*9.)*smoothstep(.5,.32,a)*smoothstep(.15,1.6,x)*vu;float w=.45+.75*N(x*1.7+s*31.-a*9.)*N(x*.6+s*7.),q=u.x+(N(x*2.3+s*11.+a*5.)-.5)*min(1.,old*4.);float co=exp(-q*q*34.)*exp(-old*22.),ha=exp(-q*q*5.);
 vec3 k=(c*2.1*ha*w+(c*1.9+.16)*co*1.5)*e;gl_FragColor=vec4(k,min(.55,ha*w*e*.35));
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`);
// ---------- The grains ----------
const g2=new T.InstancedBufferGeometry;{const p=new T.PlaneGeometry(1,1);g2.setAttribute('position',p.attributes.position);g2.setIndex(p.index)}
const gA=at(g2,'iA',4,NG),gB=at(g2,'iB',4,NG),gC=at(g2,'iC',4,NG),gD=at(g2,'iD',4,NG);let nG=0;
/** iA: place, birth. iB: speed, life. iC: colour, size. iD: shape, seed, weight. Shapes: 0 a glow, 1 a leaf or a splinter, 2 a drop. */
const grains=mk(g2,NG,`attribute vec4 iA,iB,iC,iD;uniform float t;varying vec2 u;varying vec3 c;varying float k,f;void main(){float a=t-iA.w;k=a/iB.w;c=iC.rgb;f=iD.x;u=position.xy*2.;if(k>1.||k<0.){gl_Position=vec4(2.,2.,2.,1.);return;}
 vec3 p=iA.xyz+iB.xyz*(1.-exp(-a*5.))/5.;p.y-=iD.z*a*a*.5;vec4 v=viewMatrix*vec4(p,1.);float g=iD.y*6.28+a*(iD.y-.5)*22.,C=cos(g),S=sin(g);vec2 q=position.xy*iC.w*(f<.5?1.-.5*k:1.);if(f>.5&&f<1.5)q.y*=.30+.70*abs(sin(a*13.+iD.y*40.));q=f>.5?vec2(q.x*C-q.y*S,q.x*S+q.y*C):q;v.xy+=q;gl_Position=projectionMatrix*v;}`,
`varying vec2 u;varying vec3 c;varying float k,f;void main(){float o=1.-k*k,a;vec3 e;if(f<.5){float r=dot(u,u);a=exp(-r*4.5)*(1.-smoothstep(.75,1.,r));e=(c*2.2+vec3(.45)*exp(-r*22.))*a*o;a*=.2;}
 else if(f<1.5){float d=abs(u.y)-.42*(1.-u.x*u.x);a=1.-smoothstep(-.08,.02,d);e=c*(.55+.8*(1.-abs(u.y)*2.)+.5*smoothstep(.12,.0,abs(u.y)))*a*o;a*=o;}
 else{float r=length(u);a=1.-smoothstep(.55,.95,r);e=c*(.28+.9*smoothstep(.55,.0,length(u-vec2(-.28,.3))))*a*o;a*=o*.85;}
 gl_FragColor=vec4(e,a);
#include <tonemapping_fragment>
#include <colorspace_fragment>
}`);
const FORME={encre:2,aurore:0,braise:0,foudre:0,huile:2,glace:1,feuilles:1,laque:2,nacre:0},R=x=>(Math.random()-.5)*x;
function grain1(p,vx,vy,vz,T_,c,z,f,w){const i=nG++%NG,t=sec();met(gA,i,p.x,p.y,p.z,t);met(gB,i,vx,vy,vz,T_);met(gC,i,c.r,c.g,c.b,z);met(gD,i,f,Math.random(),w,0);finG=Math.max(finG,t+T_);grains.visible=true}
/** One shot from a to b; touche: something stopped it. */
function tire(a,b,q,touche,fin=1){if(!q)return;const i=nT++%NT,t=sec();met(tA,i,a.x,a.y,a.z,t);met(tB,i,b.x,b.y,b.z,.052*fin);met(tC,i,q.c.r,q.c.g,q.c.b,Math.random());finT=t+.5;trait.visible=true;
 if(touche){const d=b.distanceTo(camera.position),z=Math.min(3,1+d*.03);if(d>160)return;grain1(b,0,0,0,.18,q.c,.42*z,0,0);for(let j=0;j<(phone?2:5);j++)grain1(b,R(5),.6+Math.random()*2.6,R(5),.22+Math.random()*.16,q.c,(.045+Math.random()*.055)*z,FORME[q.k],9)}}
/** An enemy falls: a short burst of the same matter. Never the dead, never a friend. */
function mort(a,k){const L=C[k];if(!L||a.team==='z')return;const p=new T.Vector3(a.x,a.y+(a.low?.7:1.15),a.z);if(p.distanceTo(camera.position)>120)return;const n=phone?8:18;grain1(p,0,0,0,.26,L[0].c,1.15,0,0);for(let j=0;j<n;j++){const g=j/n*6.283+R(.5),v=2.6+Math.random()*3.6;grain1(p,Math.cos(g)*v,R(5)+1.2,Math.sin(g)*v,.28+Math.random()*.12,L[j%L.length].c,.07+Math.random()*.10,j%4?FORME[k]:0,4)}}
/** The flash at the muzzle takes a part of the colour; an ordinary weapon keeps its own. */
const F0=new T.Color(6,3,.9),G0=new T.Color(0xffb060),t1=new T.Color;
function bouche(flash,glow,q){const c=flash.material.uniforms.c.value;c.copy(F0);glow.color.copy(G0);if(q){c.lerp(t1.copy(q.c).multiplyScalar(7),.55);glow.color.lerp(q.c,.5)}}
function tick(aim=0){const t=sec();U.t.value=t;FORCE.value=.7*(1-.6*aim);if(trait.visible&&(t>finT||t<finT-9))trait.visible=false;if(grains.visible&&(t>finG||t<finG-9))grains.visible=false}
// ---------- Made ready before one sees them ----------
const faits=new Set,compile=L=>{if(phone||!gl.compileAsync)return Promise.resolve();try{const r=new T.WebGLRenderTarget(8,8),o=gl.getRenderTarget();gl.setRenderTarget(r);const p=L.map(m=>gl.compileAsync(m,camera,scene));gl.setRenderTarget(o);r.dispose();return Promise.race([Promise.all(p),new Promise(k=>setTimeout(k,5000))]).catch(()=>0)}catch{return Promise.resolve()}};atelier.compile=compile;
function chaud(a){if(!peau(a))return;const L=[];a.o.traverse(m=>{if(!m.isMesh)return;const u=m.material.uuid;if(m.material.customProgramCacheKey?.().includes('vif')&&!faits.has(u)){faits.add(u);L.push(m)}});if(L.length)compile(L)}
compile([trait,grains]);
return{balle,tire,mort,bouche,tick,chaud,peau,trait,grains,get vus(){return{t:nT,g:nG}}}}
