"""pose_code.py <dossier jeu> : met la matiere des routes dans le programme (ile27.js + bitume30.js). Relancable ; s'arrete sans rien ecrire si le texte attendu a change."""
import sys,os,shutil
D=os.path.dirname(os.path.abspath(__file__))+'/';Q=sys.argv[1].rstrip('/')+'/';F=[Q+k for k in('en-attente/code/ile27.js','ile27.js') if os.path.exists(Q+k)][:1]
if not F: sys.exit('ile27.js introuvable dans '+Q)
f=F[0];s=open(f,encoding='utf8').read()
C=[("import {mur2,images as lire} from './murs2.js';","import {mur2,images as lire} from './murs2.js';import {bitume30,marques30} from './bitume30.js';"),
("if(n==='terre')return c.terre;if(/^sol_/","if(n==='terre')return c.terre;if(n==='rt_marques')return marques30(c.tex);if(/^sol_/"),
("const m=await lire(n,c.tex);m.name=n;if(n==='sol_bordure')","const m=await lire(n==='sol_asphalte'?'sol_bitume':n,c.tex);m.name=n;if(n==='sol_bordure')"),
("if(n==='sol_asphalte')r.color.setRGB(2.15,2.1,2.0);if(n==='sol_asphalte')goudron(r);","if(n==='sol_asphalte')bitume30(r,nom);"),
("const LOIN={charrettes:240,","const LOIN={marquage:190,charrettes:240,"),
("/^dalle/.test(f.n)?.5:0;if(f.m==='terre')","/^dalle/.test(f.n)?.5:f.n==='marquage'?1.6:0;if(f.m==='terre')")]
fait=0
for a,b in C:
    if b in s: fait+=1;continue
    if s.count(a)!=1: sys.exit('ARRET, rien ecrit : texte attendu %d fois dans %s : %s'%(s.count(a),f,a[:70]))
    s=s.replace(a,b)
open(f,'w',encoding='utf8').write(s);shutil.copyfile(D+'donnees/bitume30.js',os.path.dirname(f)+'/bitume30.js');print('routes : programme pose (%d changements, %d deja la)'%(len(C)-fait,fait))
