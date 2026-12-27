#!/bin/bash
# essai_jeu.sh : le vrai jeu (celui de v27/v27, plus les retouches de fluide si FLUIDE=1) avec les pieces d'ici, sans toucher a v27/v27 : copie code et donnees dans dedans/jeu, applique corr.json + neuf/dedans27.js, refait m2.min.js, les donnees et un lien S/web/m2d
S=/tmp/claude-0/s/676820219990/scratchpad; T=$S/v27/v27; D=$S/v27/dedans; J=$D/jeu; set -e; mkdir -p $J/outils $J/data $J/code $J/log $J/pret; cp $T/code/* $J/code/; cp $D/neuf/*.js $J/code/; cp $T/pret/* $J/pret/; cp $T/data/*.json $T/data/*.bin $T/data/*.webp $J/data/; cp -r $T/outils/etapes $T/outils/page.cjs $J/outils/
python3 - <<'P'
import json,re,subprocess,os,sys
S='/tmp/claude-0/s/676820219990/scratchpad/';D=S+'v27/dedans/';J=D+'jeu/';T=S+'v27/v27/'
for f,a,b in (json.load(open(S+'v27/fluide/corr.json',encoding='utf8')) if os.environ.get('FLUIDE') else [])+json.load(open(D+'corr.json',encoding='utf8')):
    t=open(J+'code/'+f,encoding='utf8').read()
    if b in t: continue
    assert t.count(a)==1,(f,a[:80],t.count(a));open(J+'code/'+f,'w',encoding='utf8').write(t.replace(a,b))
r=subprocess.run([S+'web/npm/node_modules/.bin/esbuild',J+'code/jeu.js','--bundle','--minify','--format=iife','--outfile='+J+'m2.min.js','--log-level=warning'],env={**os.environ,'NODE_PATH':S+'view/node_modules:'+S+'net/node_modules'});assert not r.returncode
t=open(T+'outils/donnees_m2.py',encoding='utf8').read()
def r_(a,b):
    global t
    assert t.count(a)==1,(a[:60],t.count(a));t=t.replace(a,b)
assert "M=S+'v27/v27/'" in t;t=t.replace("S+'v27/v27/","S+'v27/dedans/jeu/");r_("DIRS=[P,","DIRS=[P,S+'v27/dedans/modeles/',S+'v27/dedans/images/',")
r_("        O[1][n]=extrait(b,j['assets'][n],O[0]);paq[n]=nom","        sj=json.load(open(S+'v27/dedans/modeles/sapins27.json'))['assets'] if n.startswith('sapin_n') else {}\n        O[1][n]=extrait(open(S+'v27/dedans/modeles/sapins27.bin','rb').read(),sj[n],O[0]) if n in sj else extrait(b,j['assets'][n],O[0]);paq[n]=nom")
r_("for n in sorted(im):\n    if n in LIEN: continue","im|={f for f in os.listdir(S+'v27/dedans/images') if f.startswith(('dd_','sapin27_'))}\nfor n in sorted(im):\n    if n in LIEN: continue")
open(J+'outils/donnees_m2.py','w',encoding='utf8').write(t)
t=open(T+'outils/lien.py',encoding='utf8').read();r_('M=S+"v27/v27/"','M=S+"v27/dedans/jeu/"');r_('S+"web/v27"','S+"web/m2d"');r_('(OUT)=="v27"','(OUT)=="m2d"');open(J+'outils/lien.py','w',encoding='utf8').write(t)
P
python3 $J/outils/donnees_m2.py | tail -6 | cut -c1-600; python3 $J/outils/lien.py | tail -3 | cut -c1-400; echo ESSAI PRET
