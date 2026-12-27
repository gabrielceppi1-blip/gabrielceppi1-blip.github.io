#!/bin/bash
# final.sh : apres suite.sh ; deux etages dont la marche ne passe pas reprennent la piece de lieux2, controle, images, essai en jeu, planche
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v27/dedans; cd $D/outils; while pgrep -f "outils/suite.sh\|\./suite.sh\|\./tout_d.sh" > /dev/null; do sleep 3; done
for q in immeuble_zinc_m4 immeuble_coin_m5; do for x in json bin; do [ -f "$D/modeles/$q.$x" ] && mv "$D/modeles/$q.$x" "$D/essai/"; ln -sfn "$S/v27/lieux2/modeles/$q.$x" "$D/essai/ctl/$q.$x"; done; done
export SORTIE27=$D/essai/ctl; for q in immeuble_zinc immeuble_coin; do ./py.sh controle27.py $q; done > $D/essai/deux.ctl 2>&1; echo controle > $D/essai/final.fini
SORTIE27=$S/v27/lieux2/modeles; for v in "pavillon_1|-2.5,.4,1.7>-6.6,-4.2,.8,78|1" "mitoyenne_1|3.3,4.4,1.7>-.5,.8,.8,80|2" "immeuble_garage|-13,-6,4.7>2,1,3.6,80|3"; do IFS='|' read -r n c k <<< "$v"; ./py.sh rendu27.py $D/essai/av$k.jpg 1 640 400 $n spp=14 -- "$c" > /dev/null 2>&1; done
SORTIE27=$D/modeles; ./py.sh rendu27.py $D/essai/apa.jpg 5 640 400 pavillon_1 spp=14 -- "-2.5,.4,1.7>-6.6,-4.2,.8,78" "-1.0,5.4,1.7>1.0,3.2,.9,80" "-6.6,-4.2,4.6>-3,.2,3.7,80" "-2.4,1.4,1.7>-6.6,5.4,.8,80" "-6.7,.9,4.6>-2.6,5,3.7,80" > /dev/null 2>&1
./py.sh rendu27.py $D/essai/apb.jpg 2 640 400 mitoyenne_1 spp=14 -- "3.3,4.4,1.7>-.5,.8,.8,80" "-3.3,-.2,1.7>2,-4.2,.8,80" > /dev/null 2>&1; ./py.sh rendu27.py $D/essai/apc.jpg 1 640 400 pavillon_1 spp=14 -- "1.2,-4.2,4.6>5.5,-.8,3.7,80" > /dev/null 2>&1; ./py.sh rendu27.py $D/essai/apd.jpg 2 640 400 immeuble_garage spp=14 -- "-13,-6,4.7>2,1,3.6,80" "12,-7,1.7>-4,1,1.0,80" > /dev/null 2>&1
python3 - <<'P'
from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/v27/dedans/essai/';o=Image.new('RGB',(1920,400));[o.paste(Image.open(D+'av%d.jpg'%k),(640*(k-1),0)) for k in(1,2,3)];o.save(D+'av.jpg')
o=Image.new('RGB',(3200,800));o.paste(Image.open(D+'apa.jpg'),(0,0));o.paste(Image.open(D+'apb.jpg'),(0,400));o.paste(Image.open(D+'apc.jpg'),(1280,400));o.paste(Image.open(D+'apd.jpg'),(1920,400));o.save(D+'ap.jpg')
P
echo images > $D/essai/final.fini; cd $D; bash outils/essai_jeu.sh > essai/essai_jeu.log 2>&1; cp jeu/m2.min.js jeu/m2.dev.js; cd jeu; VUES="$(python3 ../outils/vues_jeu.py)" VIDE= PHOTO=$D/jeu/vues LARGE=800 HAUT=450 REDUIT=2 DUR=1500 bash outils/page.sh d2 vues 5 > /dev/null 2>&1; python3 ../outils/planche.py > ../essai/planche.log 2>&1; echo ok > $D/essai/final.fini
