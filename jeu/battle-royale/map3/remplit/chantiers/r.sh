#!/bin/bash
# r.sh script args : attend le verrou (5 min), puis 58 s au plus
E=/tmp/claude-0/s/676820219990/scratchpad/equipes; cd $E/remplit/chantiers
exec flock -w 300 $E/calcul.lock timeout 58 $E/../blender/env/bin/python "$@"
