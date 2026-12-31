#!/bin/bash
# vues.sh : toutes les vues des trois lieux dans la visionneuse -> essai/v_*.jpg, puis essai/planche.jpg
S=/tmp/claude-0/s/676820219990/scratchpad;D=$S/equipes/quetes;cd $D;export DOS=quetes/pret,final/vite/tout31/pret;V="node $S/equipes/batir/vue/photo.cjs";SO="0.55,0.62,0.56";N=near,in
M="entrepot_cl_bois1:entrepot_cl_bois1:$N:0,0,4,0;entrepot_qt_cave:entrepot_qt_cave:$N:0,0,4,0"      # 4 m plus haut : le sol de la visionneuse boucherait l'escalier
rm -f essai/v_*.jpg
$V $D/essai/v_a.jpg "$M;entrepot_qt_cave:qt_porte_blindee:$N:1.1,3.2,0.8,0" "10.8,10.2,7.4>4,4.6,3.6,58;8.6,5.35,5.9>2.6,5.25,1.6,70;1.8,5.85,2.45>1.8,3.2,1.95,78" 900 560 "$SO"
$V $D/essai/v_b.jpg "$M;entrepot_qt_cave:qt_porte_blindee:$N:2.72,3.2,0.8,0" "1.8,5.85,2.45>1.7,0,1.8,70;2.6,2.7,2.5>-1.2,-1.6,1.6,82;-3.4,-2.2,2.5>1.6,1.6,1.5,82" 900 560 "$SO"
$V $D/essai/v_c.jpg "entrepot_qt_abri:entrepot_qt_abri:$N:0,0,0,0;entrepot_qt_abri:qt_porte_rouille:$N:-0.5,-1.85,0.02,0" "4,-15.5,1.7>0,-2,1.0,46;-1.1,-8.2,1.65>0.1,-2,1.0,60" 900 560 "-0.35,-0.75,0.55"
timeout 200 $V $D/essai/v_cb.jpg "entrepot_qt_abri:entrepot_qt_abri:$N:0,0,0,0;entrepot_qt_abri:qt_porte_rouille:$N:-0.5,-1.85,0.02,0;m2_nature:buisson_3:near:0.35,-3.5,0,30;m2_nature:buisson_0:near:-0.45,-4.3,0,200;m2_nature:buisson_3:near:-0.9,-5.3,0,80;m2_nature:buisson_0:near:0.75,-5.0,0,310;m2_nature:buisson_3:near:1.5,-6.2,0,140;m2_nature:buisson_1:near:0.1,-6.4,0,60;m2_nature:buisson_0:near:-2.0,-6.9,0,10;m2_nature:buisson_3:near:3.3,-6.9,0,250;m2_nature:buisson_0:near:-4.6,-6.6,0,95;m2_nature:buisson_0:near:-2.9,-1.6,2.3,120;m2_nature:buisson_3:near:2.4,-1.2,2.5,250;m2_nature:buisson_1:near:0.4,0.6,2.8,300;m2_nature:buisson_3:near:-1.2,-2.0,2.7,20;m2_nature:buisson_0:near:1.1,-1.9,2.7,160" "2.5,-17,1.7>0,-2,1.6,56" 900 560 "-0.35,-0.75,0.55"
$V $D/essai/v_d.jpg "entrepot_qt_abri:entrepot_qt_abri:$N:0,0,0,0;entrepot_qt_abri:qt_porte_rouille:$N:-0.5,-1.85,0.02,100" "0.1,-1.45,1.62>-0.3,1.5,0.9,88" 900 560 "-0.35,-0.75,0.55"
$V $D/essai/v_e.jpg "entrepot_qt_coffre:entrepot_qt_coffre:$N:0,0,0,0;entrepot_qt_coffre:qt_porte_coffre:$N:-0.46,-0.42,0.12,0;entrepot_qt_coffre:entrepot_qt_coffre:$N:2.4,0,0,0;entrepot_qt_coffre:qt_porte_coffre:$N:1.94,-0.42,0.12,-115" "1.1,-3.2,1.5>1.1,0,0.7,58" 900 560 "-0.45,-0.75,0.5"
python3 - <<'Q'
import glob
from PIL import Image
F=sorted(glob.glob('essai/v_*_*.jpg'))+[f for f in sorted(glob.glob('essai/h_*.jpg'))];I=[Image.open(f).resize((720,448) if '/v_' in f else (720,405)) for f in F];n=len(I);W=Image.new('RGB',(720*2,448*((n+1)//2)))
for i,m in enumerate(I): W.paste(m,(720*(i%2),448*(i//2)))
W.save('essai/planche.jpg',quality=84);print([f[8:] for f in F])
Q
