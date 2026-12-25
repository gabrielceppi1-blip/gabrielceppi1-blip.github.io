# ---------- the print ----------
c('image.js',"export {PROF,FONDU};","import {BEAU,TETE,BORDS,OEIL,REBOND,REND_TETE,rend,voisins} from './beaute_image.js';\nexport {PROF,FONDU};")
c('image.js',"uniform vec3 cR,bal,froid,chaud;${Z}\nvec3 aces","uniform vec3 cR,bal,froid,chaud;${Z}\n${TETE}\nvec3 aces")
c('image.js',"c/=1.-max(c.r,max(c.g,c.b));${COIN}\n","c/=1.-max(c.r,max(c.g,c.b));${COIN}${REBOND}${BORDS}\n")
c('image.js',"c*=expo*bal*(1.-vig*dot(d,d)*1.5);","c*=expo*bal*(1.-vig*dot(d,d)*1.5);${OEIL}")
c('image.js',"cR:{value:new T.Color},bal:v3(),froid:v3(),chaud:v3()});\n}","cR:{value:new T.Color},bal:v3(),froid:v3(),chaud:v3(),lo:v(),kL:{value:0},kU:{value:0},kB:{value:0},vf:v2(),mC:{value:new T.Matrix4},oeil:v3()});if(o.film)this.vo=voisins(mat,t);\n}")
c('image.js',"M.sat.value=f.sat;M.vig.value=f.vig;","M.sat.value=f.sat;M.vig.value=f.vig*(o.beau?.6:1);{const k=o.beau?BEAU.eye*(o.oeil??1):0;M.kL.value=k;M.kU.value=z&&o.beau?BEAU.bord:0;M.kB.value=z&&o.beau&&o.coins>0?BEAU.rebond:0;M.vf.value.set(t*c.aspect,t);M.mC.value.copy(c.matrixWorld);M.oeil.value.copy(c.position);if(k>0)M.lo.value=this.vo.fais((m,r)=>this.run(gl,m,r),inp.texture,o.expo*f.expo)}")
c('image.js',"[...this.rt,...this.gl,...this.ray].forEach(t=>t.dispose());","[...this.rt,...this.gl,...this.ray].forEach(t=>t.dispose());this.vo?.jette();")
# shade at two scales, for the same number of looks: the first line is short (what touches), the last one wide (corners, narrow streets)
c('image.js',"float R=1.25,g=gris(),k=fract(g*7.31+.37),A=0.;vec2 r=min(R/(z*vf)*.5,vec2(.16,.24));","float g=gris(),k=fract(g*7.31+.37),A=0.;vec3 B=vec3(0.);")
c('image.js',"for(int s=0;s<LIGNES;s++){float f=","for(int s=0;s<LIGNES;s++){float R=mix(.85,3.4,float(s)/float(LIGNES-1));vec2 r=min(R/(z*vf)*.5,vec2(.16,.24));float f=")
# the sun is not dimmed by a corner, the shade is; the shade takes the colour of what stands there
# what is lit gives its colour to what stands beside it: on the same looks as the shade
c('image.js',"uniform vec2 px,vf;uniform vec3 so;${Z}${G}vec3 P(vec2 p)","uniform vec2 px,vf;uniform vec3 so;${Z}${G}${REND_TETE}vec3 P(vec2 p)")
c('image.js',"if(z>95.||z<.9){gl_FragColor=vec4(1.,z,0.,1.);return;}","if(z>95.||z<.9){gl_FragColor=vec4(1.,z,0.,0.);return;}")
c('image.js',"float m=length(e),o=length(i);h0=max(","float m=length(e),o=length(i),a0=h0,a1=h1;h0=max(")
c('image.js',"clamp(1.6-1.6*o/R,0.,1.)*step(.018*z*.3,o)));}","clamp(1.6-1.6*o/R,0.,1.)*step(.018*z*.3,o)));${rend('h0','a0','e','m','+q')}${rend('h1','a1','i','o','-q')}}")
c('image.js',"gl_FragColor=vec4(mix(A,1.,smoothstep(50.,95.,z)),z,0.,1.);}`,{zz:v(),px:v2(),vf:v2(),nf:v2(),so:v3()}","B*=(1.-smoothstep(35.,60.,z))/float(LIGNES);gl_FragColor=vec4(mix(A,1.,smoothstep(50.,95.,z)),z,B.r,B.b);}`,{zz:v(),px:v2(),vf:v2(),nf:v2(),so:v3(),im:v(),gi:{value:0}}")
c('image.js',"vec2 c=textureLod(t,u,0.).rg;float s=c.x,w=1.;","vec4 c=textureLod(t,u,0.);vec3 s=c.xzw;float w=1.;")
c('image.js',"vec2 q=textureLod(t,u+d*float(i*j),0.).rg;float k=","vec4 q=textureLod(t,u+d*float(i*j),0.);float k=")
c('image.js',"s+=q.x*k;w+=k;}gl_FragColor=vec4(s/w,c.y,0.,1.);}","s+=q.xzw*k;w+=k;}s/=w;gl_FragColor=vec4(s.x,c.y,s.yz);}")
c('image.js',"const COIN='if(kA>0.){float z=Z(u);","const COIN='vec2 rb=vec2(0.);if(kA>0.){float z=Z(u);")
c('image.js',"vec2 r=texelFetch(ao,clamp(i+e,ivec2(0),m),0).rg;","vec4 r=texelFetch(ao,clamp(i+e,ivec2(0),m),0);")
c('image.js',"A+=r.x*k;W+=k;}","A+=r.x*k;rb+=r.zw*k;W+=k;}rb/=W;")
c('image.js',"A.nf.value.set(c.near,c.far);A.so.value","A.im.value=inp.texture;A.gi.value=o.beau&&BEAU.rebond>0?1:0;A.nf.value.set(c.near,c.far);A.so.value")
c('image.js',"a=mix(a,1.,smoothstep(1.2,4.,l)*.6);c*=mix(vec3(a),vec3(a*a*.3+a*.7,a*a*.12+a*.88,a),.35);","a=mix(a,1.,smoothstep(.30,1.5,l)*.55);vec3 q_=clamp(c/max(max(c.r,max(c.g,c.b)),1e-4),0.,1.);a*=.5+.5*a;c*=mix(vec3(a),clamp(a+a*(1.-a)*(q_-.62)*.9,0.,1.),.8);")
c('jeu.js',"return{coins:quality>0?1:0,","return{beau:quality>0,oeil:N?.55:a.oeil??1,coins:quality>0?1:0,")
# ---------- the air ----------
c('air.js',"export const AIR=new Float32Array(16);","export const AIR=new Float32Array(24);")
c('air.js',"import {ILE,AIR2} from './iles.js';","import {ILE,AIR2} from './iles.js';\nimport {voile,regles,NUAGES} from './beaute_air.js';")
c('air.js',"export const LUEUR=`uniform vec4 airZ[4];","export const LUEUR=`uniform vec4 airZ[6];")
c('air.js',"t=k*L;return vec4(f+lueur(d/max(L,.001)),max(1.-exp(-t*t*mix(1.,h,airZ[2].z)),smoothstep(airZ[1].w*.62,airZ[1].w*.97,L)));}","t=k*L,p=exp(-t*t*mix(1.,h,airZ[2].z));if(airZ[4].z>0.)p*=1.-airZ[4].x*(1.-exp(-L*airZ[4].y))*mix(1.,h,airZ[2].z*.6);return vec4(f+lueur(d/max(L,.001)),max(1.-p,smoothstep(airZ[1].w*.62,airZ[1].w*.97,L)));}")
c('air.js',"AIR[11]=phone?0:a.mouille??0;","AIR[11]=phone?0:a.mouille??0;{const v=phone?[0,1,0]:voile(a);AIR[16]=v[0];AIR[17]=v[1];AIR[19]=v[2]}")
c('air.js',"if(ILE===2)AIRS.ile={...JOUR,...AIR2};","if(ILE===2)AIRS.ile={...JOUR,...AIR2};regles(AIRS);")
# the light that comes back from the ground: warmer, and more of it
c('air.js',"(rs*vec3(.23,.205,.165)+rm*vec3(.135,.115,.088))","(rs*vec3(.34,.29,.215)+rm*vec3(.165,.137,.10))")
# far away a fine relief becomes a rougher surface, not a crackle
c('air.js',"// ---------- The sky ----------","put('lights_physical_fragment','vec3 dxy = max( abs( dFdx( nonPerturbedNormal ) ), abs( dFdy( nonPerturbedNormal ) ) );','vec3 dxy = min( max( abs( dFdx( normal ) ), abs( dFdy( normal ) ) ), vec3( .42 ) );');\n// ---------- The sky ----------")
# ---------- leaves: the light goes through ----------
c('nature.js',"reflectedLight.directDiffuse*=vec3(1.)+t*vec3(1.35,1.15,.45);","reflectedLight.directDiffuse*=vec3(1.)+t*vec3(1.35,1.15,.45);reflectedLight.directDiffuse+=directionalLights[0].color*diffuseColor.rgb*vec3(1.12,1.1,.42)*(.035+.13*max(0.,.25-dot(normalize(vNormal),L))+.10*t);")
# ---------- rooms: the bottom of the light is higher and warm, the floors shine a little ----------
c('monde.js',"reflectedLight.indirectDiffuse=diffuseColor.rgb*(l*1.25+.02);reflectedLight.directSpecular=vec3(0.);reflectedLight.indirectSpecular*=.16;}'}","reflectedLight.indirectDiffuse=diffuseColor.rgb*(l*1.25+vec3(.046,.041,.034));reflectedLight.directSpecular=vec3(0.);reflectedLight.indirectSpecular*=(.10+l*.9)*mix(.7,1.6,step(.8,inverseTransformDirection(normal,viewMatrix).y));}'}")
c('monde.js',"reflectedLight.indirectDiffuse=diffuseColor.rgb*(vE*vE*11.25+.02);","reflectedLight.indirectDiffuse=diffuseColor.rgb*(vE*vE*11.25+vec3(.046,.041,.034));")
# ---------- walls: each house a little different, and each of its walls in large patches ----------
c('murs2.js'," normal=normalize(normal+mat3(viewMatrix)*(t0*q.x+b0*q.y)*.42);","if(uF>.5){float a=fract(vH*17.31+.13),b=fract(vH*41.7+.57);c*=mix(vec3(1.05,1.,.93),vec3(.955,1.,1.05),a)*(.93+.14*b)*(.95+.10*m2.g);}\n normal=normalize(normal+mat3(viewMatrix)*(t0*q.x+b0*q.y)*.42);")

# the darkest tones: the eye that opens does this work now, so what touches stays really dark
c('image.js',"c*=1.+exp(-8.*dot(max(c,vec3(0.)),vec3(.3,.59,.11)));","c*=1.+(kL>0.?.34:1.)*exp(-8.*dot(max(c,vec3(0.)),vec3(.3,.59,.11)));")
c('jeu.js',"lueur:N?.34:.17,seuil:N?1.1:1.9,","lueur:N?.34:.20,seuil:N?1.1:1.7,")
# ---------- the places of two against two: their light is cooked; the sun counts more, the eye opens less ----------
c('lieux_esc.js',"return{...JOUR,...a,base:(a.base??0)+(K.y0??5),","return{...JOUR,...a,force:(a.force??JOUR.force)*1.25,oeil:.7,...LIEUX[K.id],base:(a.base??0)+(K.y0??5),")
# nothing of the veil on « Rapide »
c('jeu.js',"W.finesse=q;W.detail=phone?","W.finesse=q;AIR[18]=q>0&&!phone?1:0;W.detail=phone?")

# ---------- the shade of the clouds goes over the ground ----------
c('air.js',"/** A second small map follows the eye with all that moves; it fades out at its edge. */","C.fog_pars_fragment=C.fog_pars_fragment.replace('#endif',NUAGES+'\\n#endif');put('lights_fragment_begin','getDirectionalLightInfo( directionalLight, directLight );','getDirectionalLightInfo( directionalLight, directLight );\\n#if defined( USE_FOG ) && UNROLLED_LOOP_INDEX == 0\\ndirectLight.color*=nuages(vAirD);\\n#endif');\n/** A second small map follows the eye with all that moves; it fades out at its edge. */")

# ---------- the sky one sees: azure, not navy; the clouds stay as they are, the light it gives too ----------
c('air.js',"vec3 h=f+lueur(normalize(vec3(n.x,max(n.y,0.),n.z)));","if(vrai*airZ[4].z>0.&&nuit<.5){/* the picture of the sky is packed in squares: where it is calm it is made soft again */vec2 y=vec2(atan(n.z,n.x)*.15915494+tour,1.-(90.-max(e,-5.))/95.625);vec3 g=vec3(0.);for(int i=0;i<8;i++){float a=float(i)*.7854+.3,r=i<4?.0022:.0046;vec3 k=textureLod(t,y+vec2(cos(a*3.),sin(a*3.)*2.)*r,0.).rgb;g+=k*k*force;}g*=teinte;float m=dot(g,vec3(.33)),w=abs(dot(c0,vec3(.33))-m)/max(m,.004);vec3 so=c-c0,p=mix(c0,g,1.-smoothstep(.08,.30,w));/* the blue, and only what is truly blue, becomes azure; a sky that is dark comes up a little */float q=smoothstep(.40,.62,(p.b-p.r)/max(p.b,1e-3));p=mix(p*(1.+.65*(1.-smoothstep(.03,.24,m))),p*vec3(1.80,1.95,1.66)+vec3(.022,.060,.088),q);c=p+so;}\n vec3 h=f+lueur(normalize(vec3(n.x,max(n.y,0.),n.z)));")
# a puddle in full sun is a mirror, not snow
c('air.js',"*(1.+ea.x*1.2*smoothstep(.04,.40,dot(normal,geometryViewDir)))","*mix(1.,.72+.7*smoothstep(.04,.40,dot(normal,geometryViewDir)),ea.x)")
c('lieux_esc.js',"const JOUR={image:'jour',cap:[-.696,.616,.37]","import {LIEUX} from './beaute_air.js';\nconst JOUR={image:'jour',cap:[-.696,.616,.37]")
c('air.js',"float s=max(dot(n,airZ[0].xyz),0.);c=c*teinte+disque","float s=max(dot(n,airZ[0].xyz),0.);vec3 c0=c*teinte;c=c*teinte+disque")
# moss on a step grows in patches, it is not a carpet laid with a ruler
c('murs2.js',"mo=smoothstep(.70,.95,mo);","if(uF>.5)mo-=.62*smoothstep(.93,.99,n0.y)*(1.-smoothstep(.40,.60,m2.b*.45+m1.b*.55+g*.12));mo=smoothstep(.70,.95,mo);")
# the watchman of the black picture takes all this away with the rest
c('jeu.js',"{...levels(),coins:0,lueur:0,rayons:0}","{...levels(),beau:false,coins:0,lueur:0,rayons:0}")
