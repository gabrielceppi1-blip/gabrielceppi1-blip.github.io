#!/bin/bash
# partie_seule.sh NOM : la partie entière du chef, seule sur la machine (aucune autre page ; Blender peut tourner)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/equipes/final
exec flock $S/v25/lourd.lock flock $S/v25/lourd2.lock env CHEF=1 HASH= VIDE=1 PORT=8791 EQUIPE=v26/tout27 bash jeu/outils/essai.sh $1 br59
