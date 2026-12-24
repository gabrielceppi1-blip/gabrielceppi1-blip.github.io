import json
D='/tmp/claude-0/s/676820219990/scratchpad/v19/style_arsenal';B=D+'/../BaseS/';L=[];T={}
def r(f,o,n):
    if f not in T:T[f]=open(B+f,encoding='utf8').read()
    k=T[f].count(o);assert k==1,(f,k,o[:90]);T[f]=T[f].replace(o,n);L.append([f,o,n])
for f,o,n in json.load(open(D+'/../style_commun/corr_socle.json',encoding='utf8')):r(f,o,n)
K=len(L);m='menu.js'
r(m,"import {accueil as jouer} from './accueil.js';","import {accueil as jouer} from './accueil.js';\nimport {arsenal as atelier} from './arsenal.js';")
r(m,"const jours=()=>`<div","/** The page ARSENAL (arsenal.js). */\nconst AR=atelier({me,C,c,V,url,fr,esc,TEXT,SORTS,stats,conf,tile,AC,photo:c.photo,ratio:c.ratio,pins:c.pins,draw:()=>draw(),mine:()=>mine(),touche:()=>phone?'Avec le bouton POUVOIR':'Avec la touche '+keyName(keyOf('KeyX')),S:{get tab(){return tab},get win(){return win},get sous(){return sous},set sous(v){sous=v},get gun(){return gun},set gun(v){gun=v},get sort(){return sort},set sort(v){sort=v},get place(){return place},set place(v){place=v},get voir(){return voir},set voir(v){voir=v},get essai(){return essai},set essai(v){essai=v}}});\nconst jours=()=>`<div")
r(m,"tab==='arsenal'?arsenal()+(","tab==='arsenal'?AR.on()?AR.page():arsenal()+(")
r(m,"wires();AC.apres();","wires();AC.apres();AR.apres();")
r(m,"function stage(){if(c.started()){V.view='options';return}","function stage(){if(c.started()){V.view='options';return}if(tab==='arsenal'&&AR.scene())return;AR.quitte();")
r(m,"function wires(){","function wires(){if(AR.fils())return;")
r(m,"function retour(){if(win)win='';","function retour(){if(win&&tab==='arsenal'&&!c.started()){win='';draw();return}if(win)win='';else if(!c.started()&&AR.arriere());")
r(m,"if(AC.clic(d)||BQ.clic(d,{tab,sous}))return;","if(AC.clic(d)||BQ.clic(d,{tab,sous})||AR.clic(d))return;")
r(m,"if(d.arme)gun=d.arme;","if(d.arme){gun=d.arme;AR.suite(d)}")
v='vitrine.js'
r(v,"import * as T from 'three';","import * as T from 'three';\nimport {decor} from './arsenal_scene.js';")
r(v,"let fondu=null;function fondArme(){if(fondu)return;","/** The poster of the ARSENAL. o.part: how much of the width of the screen the weapon takes. */const AF=decor({booth,table,toile}),affiche=o=>{AF.dit(o);if(o?.part)side=[side[0],2*Math.atan(.98*(turn.userData.p??1)/(2*1.55*innerWidth/innerHeight*o.part))*180/Math.PI/(28*Math.max(1,1.55*innerHeight/innerWidth))];return!phone};\nlet fondu=null;function fondArme(){if(fondu)return;")
r(v,"turn.userData.k=.98/Math.max(l,.30)*(a.small?.62:1);","turn.userData.k=.98/Math.max(l,.30)*(a.small?.62:1);turn.userData.p=l/Math.max(l,.30)*(a.small?.62:1);turn.userData.r=sz.y/l;")
r(v,"-cur.s*innerWidth,0,innerWidth,innerHeight)","-cur.s*innerWidth,-AF.pas(dt,now,!composer)*innerHeight,innerWidth,innerHeight)")
r(v,"return{chose,","return{affiche,ratio:()=>turn.userData.r,chose,")
json.dump(L,open(D+'/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);json.dump(L[K:],open(D+'/corr_arsenal.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print(len(L),K)
