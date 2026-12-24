import json,os
D=os.path.dirname(os.path.abspath(__file__));B=D+'/../Base/'
L=[
["ecrans.js","get hold(){return hold},","get hold(){return hold},/** The match waits behind another screen (entree.js). */garde(v){hold=!!v},"],
["menu.js","c.begin(m,undefined,k||undefined)","(c.cherche??c.begin)(m,undefined,k||undefined)"],
["menu.js","tab==='ligne'},way:k=>","tab==='ligne'&&root.style.visibility!=='hidden'},way:k=>"],
["jeu.js","import {screens} from './ecrans.js';","import {screens} from './ecrans.js';\nimport {entree} from './entree.js';"],
["jeu.js","if(cz.manual||!HOW[m])return;","if(ENT.debut(m)||cz.manual||!HOW[m])return;"],
["jeu.js","{GUNS.RC.neuf();if(m)SC.clear();","{GUNS.RC.neuf();if(m){SC.clear();ENT.va(m)}"],
["jeu.js","if(m&&away&&m!=='survie'","if(m&&(away||ENT.voyage)&&m!=='survie'"],
["jeu.js","const p=voyage.then(()=>travel(id,doux));","const p=voyage.then(ENT.part(id,doux)).then(()=>travel(id,doux)).finally(()=>ENT.arrive());"],
["jeu.js","phone,begin,started:()=>started,state:","phone,begin,cherche:(...a)=>ENT.cherche(...a),started:()=>started,state:"],
["jeu.js","const TEST=triche({BR,","""/** The search, the picture of the place, the first words of a match. */
const ENT=entree({$,F,C,SC,NET,AI,BR,maps:CARTES,modes:MODES,how:HOW,ile:ILE,lieu:ILES[ILE],phone,url:n=>MENU.url(n),pic:shotOf,dur:()=>!!(NET.on?NET.dur:DUR.veut),tire:drawn,begin,travelTo,resume,started:()=>started,son:()=>sound(),tic:()=>click(1450),ici:()=>W.here?.id??null,get mode(){return mode},grande:()=>big,feu:()=>!!(keys.M0||keys.M2),touche:k=>MENU.keyName(k),joue:()=>$('menu').style.display==='none'&&!CINE.on&&!BR.G.shop&&!TEST.S.on});
const TEST=triche({BR,"""],
["jeu.js",",next,quit,show};",",next,quit,show,ENT};"],
]
T={}
for f,o,n in L:
    t=T.setdefault(f,open(B+f,encoding='utf8').read());k=t.count(o);assert k==1,(f,k,o[:80]);T[f]=t.replace(o,n)
json.dump(L,open(D+'/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(L),'corrections')
