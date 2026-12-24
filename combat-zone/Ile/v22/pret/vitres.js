// The panes of the rooms where nobody goes (kit_vitre): true glass (sky, street, dirt, waves, breaks) and, behind it, a false room with its own depth, computed in the shader.
// One pane for a whole window. uv: metres from its lower left corner. Colour (0..1): r number of the window, g width / 4 m, b height / 4 m, a kind (0 house, 40/255 shop).
import * as T from 'three';
/** rue: the street seen from its middle (a cube, made once); ou: where from; nuit: 0 day, 1 night; mir: how strong the street is in the panes. */
export const VU={rue:{value:null},ou:{value:new T.Vector3},taille:{value:new T.Vector3(15,7,30)},nuit:{value:0},mir:{value:0},graine:{value:3}};
/** The same draw as the shader: what a window will show. g: side curtains <2.4, net <3.7, half curtain <4.7, slats <5.5, blind <6.1, closed <6.5, nothing. */
export const tirage=n=>{const h=x=>{let p=(x*.1031+.137)%1;p*=p+33.33;p*=p+p;return p%1},i=n+VU.graine.value;return{g:h(i+59)*8,lampe:h(i+31)>.8,casse:h(i+71)<=.026,meuble:h(i+47)>.25}};
const HEAD=`uniform samplerCube rue;uniform vec3 ou,taille;uniform float nuit,mir,graine;varying vec3 vWp,vWn;varying vec2 vM;varying vec4 vC;
float vh(float n){float p=fract(n*.1031+.137);p*=p+33.33;p*=p+p;return fract(p);}
float vh2(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
float vno(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(vh2(i),vh2(i+vec2(1.,0.)),f.x),mix(vh2(i+vec2(0.,1.)),vh2(i+vec2(1.,1.)),f.x),f.y);}
float bande(float x,float a,float b,float e){return smoothstep(a-e,a+e,x)*smoothstep(b+e,b-e,x);}
/* a box of the room: how far along the ray, and which face */
float coffre(vec3 o,vec3 i,vec3 a,vec3 b,out vec3 n){vec3 p=(a-o)*i,q=(b-o)*i,l=min(p,q),h=max(p,q);float t=max(l.x,max(l.y,l.z)),u=min(h.x,min(h.y,h.z));n=vec3(0.);if(t>u||t<0.)return 1e4;n=t==l.x?vec3(-sign(i.x),0.,0.):t==l.y?vec3(0.,-sign(i.y),0.):vec3(0.,0.,-sign(i.z));return t;}
vec3 papier(float k){return k<.17?vec3(.52,.44,.30):k<.33?vec3(.30,.37,.30):k<.5?vec3(.46,.29,.23):k<.67?vec3(.56,.53,.46):k<.83?vec3(.28,.34,.42):vec3(.50,.42,.38);}
`;
const CORPS=`
{vec3 Nw=normalize(vWn),Bw=normalize(vec3(0.,1.,0.)-Nw*Nw.y),Tw=cross(Bw,Nw),V=normalize(vWp-cameraPosition);
 vec2 dim=max(vC.gb*4.,vec2(.2));float id=floor(vC.r*255.+.5)+graine,shop=step(.25,vC.a)*step(vC.a,.6);vec2 m=vM;
 float a1=vh(id),a2=vh(id+17.),a3=vh(id+31.),a4=vh(id+47.),a5=vh(id+59.),a6=vh(id+71.),fin=clamp(max(fwidth(m.x),fwidth(m.y))*40.,0.,1.);
 /* --- light that comes in from the street --- */
 vec3 ciel=getIBLIrradiance(normalize(normal))*RECIPROCAL_PI,sol=vec3(0.),Ls=vec3(0.,0.,1.);
 #if NUM_DIR_LIGHTS > 0
 {vec3 Lw=inverseTransformDirection(directionalLights[0].direction,viewMatrix);Ls=vec3(dot(Lw,Tw),dot(Lw,Bw),dot(Lw,Nw));sol=directionalLights[0].color*RECIPROCAL_PI*soleilV;}
 #endif
 float lampe=step(mix(.80,.42,nuit),a3)*(1.-shop)+shop*step(.35,a3);
 /* --- the room: x right, y up, z into the house --- */
 vec3 d=vec3(dot(V,Tw),dot(V,Bw),max(-dot(V,Nw),.03)),o=vec3(m,0.);
 float cass=step(a6,.026)*(1.-shop);vec2 cw=vec2(dim.x>.72?dim.x*.5:dim.x,dim.y/3.),ce=floor(vec2(vh(id+5.)*dim.x/cw.x,vh(id+7.)*3.)),cc=(ce+vec2(.35+.3*a1,.35+.3*a2))*cw,cr=m-cc;float dansC=step(0.,m.x-ce.x*cw.x)*step(m.x,(ce.x+1.)*cw.x)*step(ce.y*cw.y,m.y)*step(m.y,(ce.y+1.)*cw.y)*cass;
 float ang=atan(cr.y,cr.x),ray=length(cr),dents=.09+.075*vh2(vec2(floor(ang*2.6),id))+.05*vno(vec2(ang*3.,id)),trou=dansC*step(ray,dents),fel=0.;
 if(dansC>.5){float s=floor(ang*2.6+.5);float e=abs(ang*2.6-s)/2.6*ray;fel=smoothstep(.0035+fwidth(m.x),.0,e)*step(dents,ray)*step(vh(s+id),.75)+smoothstep(.006+fwidth(ray),.0,abs(ray-dents));}
 vec3 mn=vec3(-.35-1.5*a1,-.88-.12*a2,0.),mx=vec3(dim.x+.35+1.5*a2,dim.y+.32+.25*a4,2.7+1.6*a5);if(shop>.5){mn=vec3(-.25,-.55,0.);mx=vec3(dim.x+.25,dim.y+.7,3.6);}
 vec3 inv=1./(d+vec3(1e-5)),tt=max((mn-o)*inv,(mx-o)*inv);float t=min(tt.x,min(tt.y,tt.z));vec3 n=t==tt.x?vec3(-sign(d.x),0.,0.):t==tt.y?vec3(0.,-sign(d.y),0.):vec3(0.,0.,-1.);vec3 p=o+d*t,al,gl=vec3(0.);
 vec3 mur=papier(a4);float plinthe=smoothstep(mn.y+.13,mn.y+.12,p.y);
 if(abs(n.y)>.5){if(n.y>0.){/* boards or tiles */float w=.14,k=floor(p.x/w),j=abs(fract(p.x/w)-.5);al=vec3(.23,.145,.085)*(.75+.5*vh(k+id))*(1.-.5*smoothstep(.46,.5,j)*(1.-fin));if(a5>.6){vec2 q=floor(p.xz/.3);al=mix(vec3(.42,.40,.35),vec3(.20,.17,.15),mod(q.x+q.y,2.));}vec2 r=abs(p.xz-vec2((mn.x+mx.x)*.5,mx.z*.5))-vec2(.75,.95);if(max(r.x,r.y)<0.&&a5<.6)al=mix(vec3(.33,.10,.08),vec3(.45,.36,.20),step(-.13,max(r.x,r.y))*step(max(r.x,r.y),-.07));}else{float j=abs(fract(p.x/.62)-.5);al=a2>.55?mix(vec3(.24,.16,.10),vec3(.62,.59,.52),step(.10,j)):vec3(.62,.60,.55);}}
 else{vec2 q=abs(n.x)>.5?p.zy:p.xy;float L=abs(n.x)>.5?mx.z:mx.x-mn.x,u=abs(n.x)>.5?p.z:p.x-mn.x;al=mur;float ray2=.5+.5*sin(u*41.);if(a1<.4)al*=mix(1.,.80+.35*step(.5,ray2),1.-fin);float dado=smoothstep(.01,.0,p.y-mn.y-1.0);if(a2<.5)al=mix(al,vec3(.36,.30,.22)*(a4<.5?1.:.75),dado);al=mix(al,vec3(.40,.36,.30),plinthe);
  if(n.z<-.5){/* the back wall: a door ajar and frames */float x0=mix(.35,L-1.2,a3);vec2 e=vec2(u-x0,p.y-mn.y);if(e.x>-.08&&e.x<.92&&e.y<2.1){bool cad=e.x<0.||e.x>.84||e.y>2.02;al=cad?vec3(.45,.40,.33):a5>.5?vec3(.05,.045,.04):vec3(.31,.23,.15)*(1.-.35*step(.0,bande(e.x,.14,.70,.01)*max(bande(e.y,.25,.85,.01),bande(e.y,1.05,1.85,.01))-.5));}
   else{for(int i=0;i<2;i++){float f=float(i);vec2 c=vec2(mod(x0+1.35+f*.72,L-.3)+.1,1.52+.12*vh(id+f)),z=vec2(.17+.10*vh(id+3.+f),.21+.08*vh(id+9.+f)),g=abs(e+vec2(x0,0.)-c)-z;float k=max(g.x,g.y);if(k<0.)al=k>-.035?vec3(.30,.20,.09):mix(vec3(.35,.38,.33),vec3(.13,.17,.12),smoothstep(-.10,.12,(e.y-c.y)+.10*sin(e.x*19.+f*3.)));}}}
  if(shop>.5&&n.z<-.5){/* shelves and what is for sale, out of focus */float h=.42,k=floor((p.y-mn.y)/h),fy=fract((p.y-mn.y)/h)*h,cx=.13+.10*vh(k+id),j=floor(u/cx),r=vh2(vec2(j,k+id)),hh=.12+.22*r;al=vec3(.15,.10,.065);if(fy<.035)al=vec3(.36,.25,.15);else if(fy<hh&&r>.14){vec3 g=papier(vh2(vec2(j+7.,k)));al=mix(g,vec3(.55,.42,.22),step(.7,r))*(.6+.55*smoothstep(.5,.0,abs(fract(u/cx)-.5)));}}}
 /* furniture: two boxes, in the round */
 {vec3 q;float x1=mix(mn.x+.05,mx.x-1.15,a5);vec3 A=vec3(x1,mn.y,mx.z-.55),B=vec3(x1+1.05,mn.y+(a1>.5?1.95:.95),mx.z-.02);if(shop>.5){A=vec3(mn.x+.3,mn.y,1.5);B=vec3(mx.x-.5,mn.y+.95,2.1);}float s=coffre(o,inv,A,B,q);if(s<t){t=s;n=q;p=o+d*t;vec2 e=vec2(p.x-A.x,p.y-A.y);al=vec3(.25,.155,.085)*(.8+.4*a2);if(abs(q.z)>.5){float c=abs(fract(e.x/.525)-.5)*.525,v=B.y-A.y;al*=1.-.55*smoothstep(.012,.0,.2625-c)-.35*bande(c,.17,.185,.004)*bande(e.y,.15,v-.12,.01);if(v>1.5&&e.y>.95&&a6>.5)al=mix(al,vec3(.55,.52,.44)*(.5+.6*vh2(floor(e*vec2(9.,4.)))),bande(c,.0,.16,.004)*step(.06,mod(e.y,.36)));}}
  vec3 C=vec3(mix(mn.x+.7,mx.x-1.4,a2),mn.y+.72,1.1),D=C+vec3(.95,.045,.75);if(shop<.5&&a4>.25){s=coffre(o,inv,C,D,q);if(s<t){t=s;n=q;p=o+d*t;al=mix(vec3(.33,.22,.13),vec3(.55,.50,.42),step(.6,a1))*(.85+.3*vno(p.xz*vec2(3.,22.)));}for(int i=0;i<4;i++){vec3 f=C+vec3(i<2?.03:.87,-.72,(i==0||i==2)?.03:.67);s=coffre(o,inv,f,f+vec3(.05,.72,.05),q);if(s<t){t=s;n=q;p=o+d*t;al=vec3(.22,.14,.08);}}
   /* a jug with a few stems */vec3 g=C+vec3(.47,.045,.35);s=coffre(o,inv,g-vec3(.055,0.,.055),g+vec3(.055,.17,.055),q);if(s<t){t=s;n=q;p=o+d*t;al=vec3(.52,.50,.44);}{vec3 w=o+d*((g.z-o.z)*inv.z);vec2 e=w.xy-g.xy-vec2(0.,.30);float f=length(e*vec2(1.,.85));if((g.z-o.z)*inv.z<t&&f<.15*(.6+.6*vno(e*34.+id))){t=(g.z-o.z)*inv.z;p=w;n=vec3(0.,.5,-.8);al=vno(e*46.+id*3.)>.62?papier(a6)*1.3:vec3(.11,.19,.07);}}}}
 /* light of the day: the window as a lamp, the sun as a true patch */
 vec3 c=vec3(dim*.5,0.),w=c-p;float r2=dot(w,w)+.35;vec3 wn=w/sqrt(r2);float jour=dim.x*dim.y*max(dot(n,wn),0.)*max(-wn.z*-1.,wn.z<0.?-wn.z:0.)/r2;vec3 lum=ciel*(jour*.95+.045)*1.35;
 if(Ls.z>.02){float k=p.z/Ls.z;vec2 h=p.xy+Ls.xy*k;vec2 g=min(h,dim-h);float bar=dim.x>.72?smoothstep(.02,.045,abs(h.x-dim.x*.5)):1.;bar*=smoothstep(.010,.024,abs(fract(h.y/dim.y*3.)-.5)*dim.y/3.<.0?1.:(.5-abs(fract(h.y/dim.y*3.)-.5))*dim.y/3.);lum+=sol*max(dot(n,vec3(Ls.xy,-Ls.z)),0.)*smoothstep(.0,.05,min(g.x,g.y))*bar*.36;lum+=sol*Ls.z*.016;}
 /* the lamp on its wire */
 vec3 lp=vec3((mn.x+mx.x)*.5+(a2-.5)*.5,mx.y-.62,mx.z*.46),lc=vec3(1.,.60,.27)*mix(.95,1.15,nuit);if(lampe>.5){vec3 e=lp-p;float q=dot(e,e)+.08;lum+=lc*(max(dot(n,e/sqrt(q)),0.)*.85+.13)/(q+.35);}
 vec3 piece=al*lum;if(lampe>.5){float k=dot(lp-o,d);vec3 e=o+d*k-lp;float r=length(e);if(k<t+.2){piece+=lc*(.045/(r*r*9.+.05)*.10);vec2 q=vec2(length(e.xz),e.y);if(q.y<.10&&q.y>-.05&&q.x<.06+(.10-q.y)*.85)piece=lc*(q.y<-.03?3.6:1.0)*vec3(1.,.86,.62);if(q.x<.006&&q.y>.1)piece*=.3;}}
 /* --- curtains, a hand behind the glass --- */
 {vec2 h=m+d.xy/d.z*.07;float g=a5*8.,k=0.;vec3 tis=vec3(.62,.59,.52);float ouv=1.,pli=.5+.5*sin(h.x*(38.+20.*a1)+2.*sin(h.y*2.2+id));
  float x=min(h.x,dim.x-h.x);if(shop>.5||vC.a>.1)g=9.;
  if(g<2.4){/* two lengths of cloth drawn aside */float l=dim.x*(.13+.16*a2)+.045*sin(h.y*3.+id)-.05*smoothstep(.55,.35,h.y/dim.y);k=smoothstep(l+.012,l-.012,x);tis=mix(papier(a6),vec3(.60,.56,.48),step(.45,a1));ouv=.10;}
  else if(g<3.7){/* a net */k=.50+.30*pli;tis=vec3(.80,.79,.74);ouv=.55;float b=.5+.5*sin(h.x*24.)*sin(h.y*24.);k+=.14*b*step(h.y,dim.y*.35)*(1.-fin);}
  else if(g<4.7){/* half curtain on a rod */k=smoothstep(.006,-.006,h.y-dim.y*.56)*(.86+.1*pli);tis=vec3(.76,.72,.62);tis=mix(tis,vec3(.58,.22,.17),.7*step(.5,fract(h.x*9.))*step(.5,a2)*(1.-fin*.6));ouv=.35;if(abs(h.y-dim.y*.565)<.009){k=1.;tis=vec3(.35,.25,.12);}}
  else if(g<5.5){/* slats */float b=dim.y*(.15+.75*a2);if(h.y>b){float s=fract(h.y/.042);k=mix(smoothstep(.16,.24,s),.8,fin);tis=vec3(.60,.58,.52)*(.62+.5*s);ouv=.12;pli=.6;}}
  else if(g<6.1){/* roller blind */float b=dim.y*(.35+.5*a1);k=step(b,h.y);tis=vec3(.64,.57,.41);ouv=.30;pli=.8;if(h.y>b&&h.y<b+.025)tis*=.6;}
  else if(g<6.5){k=1.;tis=papier(a6)*1.05;ouv=.14;}
  float q=mix(1.,.55+.6*pli,step(g,4.7));vec3 cl=tis*q*(ciel*.36+sol*max(Ls.z,0.)*.42)+tis*(lampe>.5?lc*.13*(ouv+.25):vec3(0.));piece=mix(piece,cl,clamp(k,0.,1.));}
 /* inner edge of the hole */
 {vec2 e=min(m,dim-m);piece*=.45+.55*smoothstep(0.,.07,min(e.x,e.y));}
 /* --- the glass --- */
 float vg=1.-trou;vec2 pc=floor(m/cw);float pn=vh2(pc+id);vec3 on=vec3((vno(m*5.+id)-.5)*.034+(vh(pn*77.)-.5)*.018,(vno(m*vec2(4.,2.6)+id*2.)-.5)*.044+(vh(pn*33.)-.5)*.018,0.);if(fel>0.)on.xy+=.10;
 vec3 Ng=normalize(Nw+Tw*on.x+Bw*on.y),R=reflect(V,Ng);float co=max(dot(-V,Ng),0.),F=.135+.865*pow(1.-co,3.6);
 vec3 re=getIBLRadiance(-normalize((viewMatrix*vec4(V,0.)).xyz),normalize((viewMatrix*vec4(Ng,0.)).xyz),.03);
 if(mir>0.){/* the street is a long box around the place where its picture was made */vec3 P=vWp-ou,iv=1./(R+vec3(1e-5)),b=max((taille-P)*iv,(-taille-P)*iv);float k=min(b.x,b.z);vec3 q=P+R*max(k,2.);vec4 s=textureLod(rue,vec3(-q.x,q.y,q.z)*vec3(-1.,1.,1.),.8);re=mix(re,s.rgb,mir*smoothstep(-.02,.0,k));}
 re=min(re,vec3(6.));
 /* dust in the corners, tears of rain */
 vec2 e=min(m,dim-m);vec2 ep=min(fract(m/cw),1.-fract(m/cw))*cw;float bo=smoothstep(.16,.0,min(ep.x,ep.y)),pl=vno(vec2(m.x*31.+id,m.y*1.6))*.6+vno(m*7.+id)*.4,sale=clamp(bo*.42*(.4+pl)+.03+.20*smoothstep(.55,.95,pl)*(.4+.6*a2),0.,.5)*vg;
 vec3 pou=vec3(.30,.275,.225)*(ciel+sol*max(Ls.z,0.)*.55);
 vec3 fond=mix(piece*mix(1.,.86,vg),re,F*vg);fond=mix(fond,pou,sale*.34);fond=mix(fond,(ciel+sol*.5)*.75,clamp(fel,0.,1.)*.55);
 if(vC.a>.6){/* a church window (200): lozenges of coloured glass held by lead, a wheel of petals in the upper part, a border; our own drawing */vec2 q=m,c0=vec2(dim.x*.5,dim.y-dim.x*.62);float bd=min(min(q.x,dim.x-q.x),min(q.y,dim.y-q.y)),cel=.17,pl=0.;vec2 l=vec2(q.x+q.y*.62,q.x-q.y*.62)/cel,k=floor(l),j=abs(fract(l)-.5);float bord_=min(.5-j.x,.5-j.y)*cel,ton=vh2(k+id),ro=length(q-c0)/(dim.x*.40);vec3 v_=ton<.30?vec3(.10,.22,.46):ton<.52?vec3(.52,.36,.09):ton<.72?vec3(.12,.34,.20):ton<.88?vec3(.46,.10,.08):vec3(.62,.60,.50);
  if(ro<1.){float an=atan(q.y-c0.y,q.x-c0.x)*8./6.2832,ip=floor(an+.5),f=abs(an-ip);bord_=min(min((.5-f)*ro*dim.x*.30,abs(ro-.34)*dim.x*.40),(1.-ro)*dim.x*.40);v_=ro<.34?vec3(.60,.42,.10):mod(ip,2.)<.5?vec3(.12,.20,.48):vec3(.50,.11,.10);}
  if(bd<.075){v_=mod(floor((q.x+q.y)/.15),2.)<.5?vec3(.50,.36,.12):vec3(.10,.20,.38);bord_=min(bd,abs(bd-.075));}float plomb=smoothstep(.006+fwidth(q.x),.002,bord_);v_*=.75+.5*vno(q*9.+id);
  vec3 vi=v_*(ciel*.34+sol*max(Ls.z,0.)*.22)+v_*mix(0.,1.,nuit)*vec3(1.,.70,.40)*.55;fond=mix(mix(vi,vec3(.018),plomb),re,F*.55*(1.-plomb));}
 reflectedLight.directDiffuse=vec3(0.);reflectedLight.indirectDiffuse=vec3(0.);reflectedLight.indirectSpecular=vec3(0.);reflectedLight.directSpecular*=vg*(1.-sale)*.8;totalEmissiveRadiance=fond;}
`;
let mat=null;
/** kit_vitre. One material for all the closed windows of a place. */
export function vitre(){if(mat)return mat;const m=mat=new T.MeshStandardMaterial({color:0x050505,roughness:.045,metalness:0,envMapIntensity:1});m.name='kit_vitre';m.vertexColors=false;
 m.onBeforeCompile=s=>{Object.assign(s.uniforms,{rue:VU.rue,ou:VU.ou,taille:VU.taille,nuit:VU.nuit,mir:VU.mir,graine:VU.graine});
  s.vertexShader='attribute vec4 color;\nvarying vec3 vWp,vWn;varying vec2 vM;varying vec4 vC;\n'+s.vertexShader.replace('#include <project_vertex>',`#include <project_vertex>
{vec4 w=vec4(transformed,1.);vec3 q=objectNormal;
#ifdef USE_INSTANCING
w=instanceMatrix*w;q=mat3(instanceMatrix)*q;
#endif
vWp=(modelMatrix*w).xyz;vWn=mat3(modelMatrix)*q;vM=uv;vC=color;}`);
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\n'+HEAD).replace('#include <lights_physical_pars_fragment>','#include <lights_physical_pars_fragment>\n')
   .replace('#include <aomap_fragment>','float soleilV=ombreV;\n'+CORPS).replace('#include <lights_fragment_begin>','float ombreV=1.;\n#include <lights_fragment_begin>');
 };m.customProgramCacheKey=()=>'kit_vitre';return m}
/** The picture of the street that the panes give back: made once, when the place is built. ou: middle of the street, at 3 m; taille: half length, height, half width of the box. */
export function miroirDeRue(gl,scene,ou,taille,cote=256){const r=new T.WebGLCubeRenderTarget(cote,{type:T.HalfFloatType,generateMipmaps:true,minFilter:T.LinearMipmapLinearFilter}),c=new T.CubeCamera(.3,400,r),k=VU.mir.value,tm=gl.toneMapping;VU.mir.value=0;gl.toneMapping=T.NoToneMapping;c.position.copy(ou);scene.add(c);c.update(gl,scene);c.removeFromParent();gl.toneMapping=tm;VU.rue.value?.dispose?.();VU.rue.value=r.texture;VU.ou.value.copy(ou);VU.taille.value.copy(taille);VU.mir.value=k||.92;return r}
/** The numbers of one pane, for whoever builds a geometry: [r, g, b, a] in 0..255. */
export const chiffres=(n,w,h,genre=0)=>[n%254+1,Math.min(255,Math.round(w/4*255)),Math.min(255,Math.round(h/4*255)),genre];
