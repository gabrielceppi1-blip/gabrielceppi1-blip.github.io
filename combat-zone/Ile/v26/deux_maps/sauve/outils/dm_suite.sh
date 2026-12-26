#!/bin/bash
# the moving-things test (blind page), then the true pictures (drawn page): one after the other
SEC=200 bash /tmp/claude-0/s/676820219990/scratchpad/v25/tour.sh 5 nice bash /tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps/outils/dm_essai.sh bouge 'dm_bouge.js={}'
bash /tmp/claude-0/s/676820219990/scratchpad/v25/tour.sh 8 bash /tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps/outils/dm_vues.sh
cat /tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps/atelier/log/bouge.log | cut -c1-900; cut -c1-300 /tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps/atelier/log/vues.log; ls /tmp/claude-0/s/676820219990/scratchpad/v26/deux_maps/vues/
