"""python3 fais_corr.py : writes corr.json, each old text found once in Base with the earlier changes applied."""
import json
D='/tmp/claude-0/s/676820219990/scratchpad/v191/';C=[]
T={}
def c(f,a,b):
    t=T.setdefault(f,open(D+'Base/'+f,encoding='utf8').read());assert t.count(a)==1,(f,t.count(a),a[:90]);T[f]=t.replace(a,b);C.append([f,a,b])
c('vitrine.js',"import {piste,VU} from './piste.js';","import {piste,VU} from './piste.js';\nimport {etabli} from './etabli.js';")
c('vitrine.js',"const booth=new T.Group;booth.position.set(0,0,30);S.add(booth);","/** The workbench of the ARSENAL: the same weapons, lent. */\nconst ET=etabli({gl,W,phone,opt,prete:{show,near,turn}});\nconst booth=new T.Group;booth.position.set(0,0,30);S.add(booth);")
c('vitrine.js',"const a=show.find(a=>a.n===n);if(!a)return null;","const a=show.find(a=>a.n===n);if(!a)return null;if(ET?.on)return a;")
c('vitrine.js',"function draw(dt,now){arret=false;","function draw(dt,now){arret=false;if(ET?.on&&ET.tick(dt,now)){for(const e of plaques)e.style.display='none';/* the airfield gives back its pictures meanwhile */if(composer){composer.dispose();finish?.dispose();tirage?.dispose();composer=finish=tirage=null;size=''}return}")
c('vitrine.js',"prepare();\n","prepare().catch(()=>0).then(()=>ET?.pret());\n")
c('vitrine.js',"return{affiche,ratio:","return{etabli:ET,affiche,ratio:")
c('vitrine.js',"rest(){arret=true;","rest(){arret=true;ET?.rest();")
# real gold: brighter, a fine engraving in place of large cells
c('camos.js',"p:['#c08a2a','#d9a640','#8f6218','#e6bd62'],k:'grave'","p:['#f0c566','#fbd688','#a06f26','#fff0c4'],k:'grave'")
c('camos.js',"const w=Math.abs(Math.sin((u*4+Math.sin(v*12.566)*.28)*6.2832)*Math.cos((v*4+Math.sin(u*12.566)*.28)*6.2832));c=w<.10?P[2]:w>.86?P[3]:a[i]>.5?P[1]:P[0]","const A=Math.sin((u*6+Math.sin(v*18.85)*.20)*6.2832),B=Math.sin((v*6+Math.sin(u*18.85)*.20)*6.2832),w=Math.min(Math.abs(A),Math.abs(B)),z=Math.abs(A*B);c=w<.085?P[2]:z>.93?P[3]:a[i]>.5?P[1]:P[0];k=.93+.07*Math.sin((A*B>0?u+v:u-v)*402.12)")
# a precious paint of our own: beads of mother-of-pearl set one by one in brushed gold; every bead has its own round light, so that they light up in turn when the weapon turns
NACRE="""vec2 g=vA==0?q.zy:vA==1?q.xz:q.xy;vec2 a=g/.0058,s=vec2(1.,1.7320508),A1=mod(a,s)-s*.5,B1=mod(a-s*.5,s)-s*.5;bool k=dot(A1,A1)<dot(B1,B1);vec2 c=k?A1:B1,id=floor((a-c)*4.+.5);float d=length(c)*2.,fw=length(fwidth(a))*1.2,h1=fract(sin(dot(id,vec2(12.9898,78.233)))*43758.5453),h2=fract(h1*57.31),r=.70+.07*h1,w=vA==0?vW.x:vA==1?vW.y:vW.z;
   float pl=smoothstep(.56,.80,w),loin=1.-smoothstep(.35,.9,fw),b=(1.-smoothstep(r-.03-fw,r+.03+fw,d))*pl;vec2 m=c*2./r;float z=sqrt(max(.02,1.-min(dot(m,m),.98))),sg=vA==0?sign(vCn.x):vA==1?sign(vCn.y):sign(vCn.z);vec3 n=normalize(vA==0?vec3(sg*z,m.y,m.x):vA==1?vec3(m.x,sg*z,m.y):vec3(m.x,m.y,sg*z)),N0=normalize(vCn);n=normalize(mix(N0,n,loin));
   vec3 rf=reflect(-V,n);rf.x*=vCn.x>0.?-1.:1.;float ph=max(dot(n,V),0.),e1=pow(max(dot(rf,normalize(vec3(-.62,.70,.34))),0.),26.),e2=pow(max(dot(rf,normalize(vec3(-.66,.22,-.70))),0.),20.),e3=pow(max(dot(rf,normalize(vec3(-.70,-.20,.68))),0.),20.);
   vec3 ir=.5+.5*cos(6.2832*(vec3(.02,.36,.68)+(1.-ph)*.95+h2*.42+t*.012)),pe=mix(vec3(.80,.73,.67),ir*vec3(1.,.93,1.),.36)*(.10+.62*smoothstep(.05,1.,ph));
   float br=.86+.20*fract(sin(floor((vA==1?q.x:q.y)*5200.)*12.9898)*43758.5453)*loin,creux=1.-.72*smoothstep(r+.34,r+.02,d)*pl;vec3 or=vec3(1.,.745,.315)*br*creux;vec2 f=fract(q.zy*2600.+q.x*1700.)-.5;float gz=fract(sin(dot(floor(q.zy*2600.+q.x*1700.),vec2(41.3,17.7)))*9371.7),et=smoothstep(.985,1.,cos((dot(V,vec3(31.,23.,37.))+gz*6.2832)*1.))*step(.72,gz)*(1.-smoothstep(.15,.4,length(f)))*(1.-smoothstep(.25,.7,fwidth(q.z*2600.)))*(1.-b);
   A=mix(or*1.15,pe,b);E=(vec3(1.,.97,.93)*(e1*1.7+e2*.45)+ir*e3*.22)*b*(.35+.65*loin)+vec3(1.,.84,.50)*et*1.9;R=mix(.25,.13,b);M=mix(1.,.0,b);"""
c('eclats.js',"R=.07;M=.10;`}};","R=.07;M=.10;`},\n nacre:{t:'Nacre sertie',r:4,c:15000,b:[[1,.80,.50],[1,.93,.86]],i:.5,p:['#8a6530','#efe3d2'],d:'Des perles de nacre serties une à une dans l’or brossé. Elles s’allument quand l’arme tourne.',\n  s:`"+NACRE+"`}};")
c('eclats.js',"export const NOMS=Object.keys(VIFS);","export const NOMS=Object.keys(VIFS).filter(k=>k!=='nacre');/* the page of the shop has eight places; the ninth is bought in the ARSENAL */")
c('eclats.js',"feuilles:1,laque:2}","feuilles:1,laque:2,nacre:0}")
# the authors of the new models
c('credits.js',"« Quad Bike 3d » : Deepu.Dra<br>","« Quad Bike 3d » : Deepu.Dra<br>« Military Tactical Backpack » : Liam3D<br>« PB34 Satchel Low » : SCANIMAT<br>« Leather Bag » : andree<br>« Metal Tool Box Photoscan PBR » : Kless<br>« Fighting Ka-Bar knifes » : vitvitskyi<br>« Grenade RGD-5 » : _Alexandr<br>« Dogtags - US Vietnam War » : Kingy<br>« Ammunition Box & Ammunition » : creationwasteland<br>")
json.dump(C,open(D+'etabli/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(C),'corrections')
