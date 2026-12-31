#!/bin/bash
# r.sh script args : attend le verrou, puis 58 s au plus
E=/tmp/claude-0/s/676820219990/scratchpad/equipes; cd $E/remplit/lieux3
exec flock -w 400 $E/calcul.lock timeout 58 $E/../blender/env/bin/python "$@"
