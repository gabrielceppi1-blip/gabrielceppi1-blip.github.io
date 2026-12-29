"""pose_code.py <dossier jeu> : met CE QUI BOUGE dans le programme (vivant30.js + 3 accroches dans ile_m2.js et 2 dans jeu.js). Relancable ; s'arrete sans rien ecrire si le texte attendu a change. A passer apres routes/pose_code.py (les deux ne touchent pas les memes lignes)."""
import sys,os,shutil
D=os.path.dirname(os.path.abspath(__file__))+'/';Q=sys.argv[1].rstrip('/')+'/'
def ou(n,D_):
    F=[Q+k+n for k in D_ if os.path.exists(Q+k+n)]
    if not F: sys.exit('ARRET, rien ecrit : '+n+' introuvable dans '+Q)
    return F[0]
SK="mat:await K.skin(p.m,l==='in'&&p.l!==undefined?'in':l==='meuble'&&p.k!==undefined?'meuble':'air',n),col:/^Feuilles|^Loin/.test(p.m)||"
C={ou('ile_m2.js',('en-attente/code/','')):[
("import * as TO from './toits27.js';","import * as TO from './toits27.js';import * as VI from './vivant30.js';import {mou as mou30} from './image.js';"),
(SK,"mat:VI.souple("+SK[4:].replace(',n),col:',',n),p.m,n,l),col:')),
("await ouvre([n])};\n /* before the jump","await ouvre([n])};\n VI.monte({K,A,inst,ouvr,G:G0,mou:mou30,sol:lit,carte:I.carte,etat:()=>R.E,clair:()=>RN.clair,get camera(){return RN.camera},prepare:L=>prepare([],L)});\n /* before the jump")],
ou('jeu.js',('en-attente/code/','')):[
("import {life} from './vie.js';","import {life} from './vie.js';import * as VI30 from './vivant30.js';"),
("LIFE.draw(now/1000,dt,e);DUSK.draw(","LIFE.draw(now/1000,dt,e);if(M2)VI30.bouge(now/1000,dt,e,{acteurs:AI.actors,audio,sortie:loops.amb});DUSK.draw(")]}
E={};fait=0
for f,L in C.items():
    s=open(f,encoding='utf8').read()
    for a,b in L:
        if b in s: fait+=1;continue
        if s.count(a)!=1: sys.exit('ARRET, rien ecrit : texte attendu %d fois dans %s : %s'%(s.count(a),f,a[:80]))
        s=s.replace(a,b)
    E[f]=s
for f,s in E.items(): open(f,'w',encoding='utf8').write(s)
shutil.copyfile(D+'vivant30.js',os.path.dirname(list(C)[0])+'/vivant30.js');print('vie : programme pose (%d changements, %d deja la)'%(sum(map(len,C.values()))-fait,fait))
