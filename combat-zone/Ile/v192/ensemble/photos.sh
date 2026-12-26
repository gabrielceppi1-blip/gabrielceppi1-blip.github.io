S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v192/ensemble; . ./moi.sh; O=log/photos.log; : > $O; bash $AT fermer >/dev/null; bash $AT ouvrir >> $O; bash $AT neuf mode=rien ile=2 w=1280 h=720 2>&1 | tail -1 | cut -c1-400 >> $O; date -u +%H:%M:%S >> $O
timeout 200 bash $AT run essais/zone_vue.js s=190 'args={"d":38}' 2>&1 | cut -c1-600 >> $O; r=$(grep -o '"x":[-0-9.]*,"z":[-0-9.]*' $O | tail -1); x=$(echo $r | sed 's/.*"x":\([-0-9.]*\).*/\1/'); z=$(echo $r | sed 's/.*"z":\([-0-9.]*\).*/\1/'); y=$(python3 -c "print(0)")
bash $AT ecran vues/zone_ecran.jpg >> $O; for q in "15 1" "38 2"; do set -- $q; cat > essais/.v.js <<J
const p=cz.body.start;return [p.x,p.y+1.25,p.z,p.x+40,p.y+6,p.z+$2,70].map(v=>+v.toFixed(2)).join(',')
J
v=$(bash $AT run essais/.v.js s=20 | head -1); echo "vue $v" >> $O; bash $AT photo vues/zone_$2.jpg vue=$v >> $O; break; done
timeout 170 bash $AT run essais/tour.js s=160 'args=[["esc","theatre"]]' 2>&1 | cut -c1-500 >> $O; bash $AT ecran vues/esc_ecran.jpg >> $O; bash $AT fermer >> $O; echo "FAIT $(date -u +%H:%M:%S)" >> $O
