#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v17/chasse; . ./moi.sh; : > pieges.log
for c in base gare cite chantier marche casse port ferme usine depot9 bourg hameau quai7 ruines scierie lilas cale ligne valbrune; do m=mme; case $c in ligne|valbrune) m=survie;; esac; echo "$c : $(timeout 60 bash $AT run essais/va.js s=55 "args={\"m\":\"$m\",\"carte\":\"$c\"}" | head -1) $(timeout 60 bash $AT run essais/pieges.js s=55 'args={"ms":40000}' | cut -c1-900 | tr '\n' ' ')" >> pieges.log; done; echo FINI >> pieges.log
