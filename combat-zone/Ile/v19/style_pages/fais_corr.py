"""Builds corr.json: the hooks of pages.js in menu.js and persos.js, each checked on the ground."""
import json,os
D=os.path.dirname(os.path.abspath(__file__));B=D+'/../BaseS/'
L=[
['menu.js',"import {accueil as jouer} from './accueil.js';","import {accueil as jouer} from './accueil.js';\nimport {pages} from './pages.js';"],
['menu.js',"const PCT=v=>Math.round(v*100)+' %',O=","""/** The shop and the soldiers (pages.js). */
const PG=pages({me,C,c,V,F,url,fr,emb,EMB,tile,things,PASS,BQ,left,vitrine:()=>vitrine(),draw:()=>draw(),mine,say,aller(t,s){tab=t;sous=s;place=voir=essai='';win=''},essaie(i){last=null;venu=tab;c.begin('sol',i)},S:{get tab(){return tab},get sous(){return sous},get pick(){return pick}}});
const PCT=v=>Math.round(v*100)+' %',O="""],
['menu.js',"tab==='operateurs'?operateurs():","PG.a(tab)?PG.page(tab):tab==='operateurs'?operateurs():"],
['menu.js',"function stage(){if(c.started()){V.view='options';return}","function stage(){if(c.started()){V.view='options';return}if(PG.scene())return;"],
['menu.js',"if(e.detail)root.classList.remove('clavier');c.tic();","if(e.detail)root.classList.remove('clavier');c.tic();if(PG.clic(d))return;"],
['menu.js',"let h=win==='filtre'?AC.filtre():'';","{const w=PG.fenetre(win);if(w)return w}let h=win==='filtre'?AC.filtre():'';"],
['boutique.js',"return{lots:LOTS,modele,","return{porte,mis,lots:LOTS,modele,"],
]
T={}
for f,o,n in L:
    T.setdefault(f,open(B+f,encoding='utf8').read());assert T[f].count(o)==1,(f,T[f].count(o),o);T[f]=T[f].replace(o,n)
json.dump(L,open(D+'/corr.json','w',encoding='utf8'),ensure_ascii=False,indent=0);print('ok',len(L))
