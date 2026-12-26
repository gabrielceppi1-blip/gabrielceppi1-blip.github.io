# bash livre.sh : puts everything in S/v25/pret/ by rename
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v25/decors; P=$S/v25/pret; pose(){ cp "$1" "$P/.d_$$" && mv -f "$P/.d_$$" "$P/$2"; }
for f in $D/sortie/plus_*.bin $D/sortie/plus_*.json $D/tex/dec_*.webp $D/neuf/decors2.js; do pose $f $(basename $f); done
pose $D/neuf/train.js train.js; pose $D/corr.json decors_corr.json; pose $D/pose.json decors_pose.json; pose $D/outils/applique.py decors_applique.py; pose $D/log/butin.json decors_butin.json; pose $D/credits.txt credits_decors.txt; ls $P | grep -c .
