cd /tmp/claude-0/s/676820219990/scratchpad/v192/mur/banc; timeout 80 node mur.cjs '[{"nom":"loin","r":300,"p":[60,0],"yaw":-1.5708},{"nom":"moyen","r":200,"p":[150,20],"yaw":-1.45},{"nom":"pres","r":180,"p":[165,30],"yaw":-1.3},{"nom":"dos","r":180,"p":[160,20],"yaw":1.2},{"nom":"dedans","r":150,"p":[185,20],"yaw":1.4,"dans":1},{"nom":"petit","r":28,"p":[8,6],"yaw":-0.9,"n":0}]' 2>&1 | cut -c1-600; python3 - <<'P'
from PIL import Image
V='/tmp/claude-0/s/676820219990/scratchpad/v192/mur/vues/';o=Image.new('RGB',(1928,1628))
for k,f in enumerate(['loin','moyen','pres','dos','dedans','petit']): o.paste(Image.open(V+f+'.jpg').convert('RGB').resize((960,540)),((k%2)*968,(k//2)*544))
o.save(V+'pl.jpg',quality=86)
P
echo FAIT
