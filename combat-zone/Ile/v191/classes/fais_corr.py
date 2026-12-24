"""python3 fais_corr.py : writes corr.json, each old text checked on Base with the earlier changes applied."""
import json,os
D='/tmp/claude-0/s/676820219990/scratchpad/v191/';B=D+'Base/';L=[];T={}
def c(f,o,n):
    t=T.setdefault(f,open(B+f,encoding='utf8').read());k=t.count(o);assert k==1,(f,k,o[:110]);T[f]=t.replace(o,n);L.append([f,o,n])
# ---------- One to ten classes ----------
F='classes.js'
c(F,"// Five classes: two weapons each,","// Up to ten classes (five at the beginning): two weapons each,")
c(F,"export const NB=5,LONG=14;","export const NB=5,MAX=10,LONG=14;")
c(F,"a.choix=had&&a.choix>=0&&a.choix<NB?a.choix|0:0;","a.choix=had&&a.choix>=0&&a.choix<Math.min(MAX,a.classes.length)?a.choix|0:0;")
c(F,"else{a.classes=a.classes.slice(0,NB).map(","else a.classes=a.classes.slice(0,MAX).map(")
c(F,":saine(a,c,i));for(let i=a.classes.length;i<NB;i++)a.classes.push(vide(a,MODELES.find(m=>!a.classes.some(c=>c.armes[0]===m.armes[0]))??MODELES[i]))}",":saine(a,c,i));")
c(F,"if(!(k>=0&&k<NB)||!a.classes?.[k])return false;range(a);a.choix=k;const c=a.classes[k];","if(!(k>=0)||!a.classes?.[k])return false;range(a);met(a,k);return true}\n/** The class k goes where the game reads it. */\nfunction met(a,k){a.choix=k;const c=a.classes[k];")
c(F,"q.camo=c.camos[n]??q.camo??'usine'}return true}","""q.camo=c.camos[n]??q.camo??'usine'}}
/** A name that no class has yet: the same with a number. */
const suivant=(a,t)=>{const b=t.replace(/ \\d+$/,'').trim();for(let i=2;;i++){const s=' '+i,n=b.slice(0,LONG-s.length).trim()+s;if(!a.classes.some(c=>c.nom===n))return n}};
/** One more class at the end of the list: the copy of the class « de », or one that is ready to play with a weapon no other has. Its number, or -1 when there are ten already. */
export function cree(a,de=-1){range(a);if(a.classes.length>=MAX)return-1;let c;if(a.classes[de]){c=copie(a.classes[de]);c.nom=suivant(a,c.nom)}else{const m=MODELES.find(m=>!a.classes.some(q=>q.armes[0]===m.armes[0]))??MODELES[a.classes.length%MODELES.length];c=vide(a,m);if(a.classes.some(q=>q.nom===c.nom))c.nom=suivant(a,'Classe '+a.classes.length)}a.classes.push(c);return a.classes.length-1}
/** One class less, never the last one. When it was the one in hand, its neighbour comes into the hand. */
export function supprime(a,k){if(!(a.classes?.length>1)||!a.classes[k])return false;range(a);const la=k===a.choix;a.classes.splice(k,1);if(la)met(a,Math.min(k,a.classes.length-1));else if(k<a.choix)a.choix--;return true}""")
c(F,"return`<div class=\"cls ${cl}\">${","return`<div class=\"cls ${cl}\"${a.classes.length===NB?'':` style=\"grid-template-columns:repeat(${Math.max(3,a.classes.length)},minmax(0,1fr))\"`}>${")
# ---------- The strategic drops: all the classes, keys 1 to 9 and 0 ----------
F='largages.js'
c(F,"import {armesDe,mots,atoutsDe,NB} from './classes.js';","import {armesDe,mots,atoutsDe} from './classes.js';")
c(F,"#tescl .poi{position:absolute;","""#tescl .rang.deux{grid-template-rows:repeat(2,minmax(0,1fr))}#tescl .deux .c{padding:9u 16u}#tescl .deux .c>b{font-size:27u}#tescl .deux .c kbd{top:9u;min-width:28u;font-size:21u}#tescl .deux .a img{height:88u;margin:0}#tescl .deux .a+.a{margin-top:4u;padding-top:3u}#tescl .deux .a+.a img{height:54u}#tescl .deux .a i{font-size:22u}#tescl .deux .a em{-webkit-line-clamp:1;margin-top:0}#tescl .deux .a+.a em{display:none}#tescl .deux .t{display:flex;gap:16u;padding-top:6u}#tescl .deux .t span{font-size:0;gap:0}
#tescl .poi{position:absolute;""")
c(F,"<div class=\"rang\">${A().classes.map(","<div class=\"rang${A().classes.length>5?' deux':''}\" style=\"grid-template-columns:repeat(${Math.max(3,Math.min(5,A().classes.length))},minmax(0,1fr))\">${A().classes.map(")
c(F,"`<kbd>${i+1}</kbd>`","`<kbd>${(i+1)%10}</kbd>`")
c(F,"<kbd style=\"margin-left:9px\">5</kbd>ou un clic","<kbd style=\"margin-left:9px\">${A().classes.length%10}</kbd>ou un clic")
c(F,"point();vise(phone?-1:2)}","point();vise(phone?-1:Math.min(2,A().classes.length-1))}")
c(F,"key(n){if(q&&n>=1&&n<=NB)prendre(q,n-1)}","key(n){if(q&&n>=1&&n<=A().classes.length)prendre(q,n-1)}")
# ---------- The small pictures of weapons: well lit whatever the metal ----------
F='vitrine.js'
c(F,"P.environmentIntensity=.55;{const a=new T.DirectionalLight(0xfff0dc,3.2);a.position.set(-1,2,2);const b=new T.DirectionalLight(0xbcd6ff,2.6);b.position.set(1.6,1,-1.4);P.add(a,b)}","P.environmentIntensity=.95;{const a=new T.DirectionalLight(0xffe6c8,3.6);a.position.set(-1,2,2);const b=new T.DirectionalLight(0xa9ccff,3.4);b.position.set(1.6,1,-1.4);const d=new T.DirectionalLight(0xffd2a8,1.5);d.position.set(-1.6,-.6,1.2);P.add(a,b,d)}\n/** The light of one picture is measured on the thing itself: a black weapon is lit until one sees its shape, a white one is left as it is. */\nconst pose_=(q)=>{let s=0,n=0;for(let i=0;i<q.length;i+=16){if(T.DataUtils.fromHalfFloat(q[i+3])<.6)continue;s+=Math.log(1e-3+.30*T.DataUtils.fromHalfFloat(q[i])+.59*T.DataUtils.fromHalfFloat(q[i+1])+.11*T.DataUtils.fromHalfFloat(q[i+2]));n++}const g=n?Math.min(6,Math.max(.75,(.062/Math.exp(s/n))**.85)):1;const t=new Uint8Array(31744);for(let i=0;i<31744;i++){const v=T.DataUtils.fromHalfFloat(i)*g,w=Math.min(1,v*1.9/(1+v*.75));t[i]=Math.round(255*(w<=.0031308?w*12.92:1.055*Math.pow(w,1/2.4)-.055))}return t};")
c(F,"const e=shoot(P,ortho,w,h);pose('');","const e=shoot(P,ortho,w,h,1);pose('');")
c(F,"function shoot(sc,ca,w,h){","function shoot(sc,ca,w,h,fin){")
c(F,"im=p.createImageData(w,h);for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=((h-1-y)*w+x)*4,j=(y*w+x)*4,a=","im=p.createImageData(w,h),lu=fin?pose_(q):lut;for(let y=0;y<h;y++)for(let x=0;x<w;x++){const i=((h-1-y)*w+x)*4,j=(y*w+x)*4,a=")
c(F,"im.data[j]=lut[q[i]];im.data[j+1]=lut[q[i+1]];im.data[j+2]=lut[q[i+2]];","im.data[j]=lu[q[i]]??0;im.data[j+1]=lu[q[i+1]]??0;im.data[j+2]=lu[q[i+2]]??0;")
# ---------- Two weapons of 1.9 had the same name in the packs (« cz »): the Scorpion was shown with the body of the CZ 75 ----------
c('monde.js',"export const json=n=>JSON.parse(new TextDecoder().decode(bytes(n)));","export const json=n=>{const d=JSON.parse(new TextDecoder().decode(bytes(n)));/* the Scorpion and the CZ 75 came with the same names: the Scorpion has its own */if(n==='plus_armes_b_cz.json')d.assets=Object.fromEntries(Object.entries(d.assets).map(([k,v])=>[k.replace(/^cz/,'evo'),v]));return d};")
c('neuves_b.js',"m:'cz',mag:'cz_chargeur',stock:'cz_crosse',bolt:'cz_culasse',","m:'evo',mag:'evo_chargeur',stock:'evo_crosse',bolt:'evo_culasse',")
c('neuves_b.js',"objet:'cz_levier'","objet:'evo_levier'")
# ---------- The moving paints made the weapon vanish: their shader and the one of the world both had a « vW » ----------
c('eclats.js',"before?.call(m,s,r);s.uniforms.vN={value:grain()};","before?.call(m,s,r);/* the materials of the world already have a « vW »: theirs changes its name here, or nothing compiles and the weapon vanishes */for(const k of['vertexShader','fragmentShader'])s[k]=s[k].replace(/\\bvW\\b/g,'vWm');s.uniforms.vN={value:grain()};")
json.dump(L,open(D+'classes/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(L),'changements')
