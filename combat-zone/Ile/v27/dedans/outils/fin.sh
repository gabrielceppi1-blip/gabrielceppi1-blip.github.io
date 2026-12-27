#!/bin/bash
# fin.sh : attend tout_q (essai/q3), verifie, met l'etat final dans modeles/, un passage dans la page, vues Blender, PLANCHE2
D=/tmp/claude-0/s/676820219990/scratchpad/v27/dedans; cd $D; until [ "$(cat essai/q3.fini)" = ok ]; do sleep 5; done
python3 - <<'P' || { echo "PAS PROMU"; exit 1; }
import re,sys
D='/tmp/claude-0/s/676820219990/scratchpad/v27/dedans/essai/';b=open(D+'q3.bat').read();r=open(D+'q3.rep').read();F=re.findall(r'^FINI (\S+) \((\d+), (\d+)\)',r,re.M);mal=[f for f in F if int(f[1])<int(f[2])-(2 if 'arcades' in f[0] else 0)]
print('rates',re.findall(r'^RATE.*',b,re.M),'faits',len(re.findall(r'^FAIT',b,re.M)),'lieux',len(F),'butin manquant',mal);print(open(D+'q3.fan').read().count('fantomes 0 '),'lieux sans arret invisible',[l[:160] for l in open(D+'q3.fan') if 'fantomes 0 ' not in l]);print('pertes',re.findall(r'^(\S+) tour \d+ butin .*? hors meubles ([\d.]+)',r,re.M)[-60:])
sys.exit(bool(re.findall(r'^RATE',b,re.M)) or len(F)<26 or bool(mal))
P
for f in essai/etat3/*.json essai/etat3/*.bin; do [ -L "$f" ] || cp "$f" modeles/; done; python3 outils/butin_d.py | tail -1; echo PROMU
python3 outils/tris.py modeles | cut -c1-170 > essai/tris3.txt
bash outils/passe.sh 2; cat essai/passe2.fini; python3 outils/poids2.py; grep -E "ERREURS|ratés|RAT" jeu/log/p2.log | cut -c1-200
cd outils; SORTIE27=$D/modeles ./py.sh rendu27.py ../essai/v6.jpg 3 600 400 chateau_logis cimetiere@400,0,0,0 stade_sud@200,0,0,0 immeuble_zinc@700,0,0,0 immeuble_zinc_m0@700,0,0,0 mitoyenne_2@900,0,0,0 spp=28 sol=non -- 7.5,8.3,1.8\>13,14.5,0.9,85 4.8,15.6,-2.2\>9,11.3,-3.1,85 402.3,11,1.9\>398,8.6,1.3,90 699.0,-0.1,1.8\>690,3,0.9,80 177.2,-33.9,1.9\>182,-38,1.0,85 902.4,4.0,7.4\>897.6,-3.5,6.3,85 > ../essai/v6.log 2>&1
python3 planche2.py; date -u +%H:%M
