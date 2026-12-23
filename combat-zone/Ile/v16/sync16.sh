#!/bin/bash
# the sources of the finished V1.6 go into the repository, with the pieces and the scripts that made them
S=/tmp/claude-0/s/676820219990/scratchpad; R=/home/user/gabrielceppi1-blip.github.io/combat-zone/Ile; V=$S/v16
cp -r $V/final/Tout/. $R/; cp $V/fin100/neuf/finale*.js $V/boss50/neuf/behemoth.js $V/hud/hud.js $V/persos/neuf/sang.js $V/persos/neuf/perso.js $R/v16/ 2>/dev/null
cp $V/final/{moi6.py,pose6.py,faire6.sh,build6.sh,petit16.py,donnees6.sh,notes16.py,oter.txt,sync16.sh} $V/final/corr_*.json $R/v16/; cp $V/fin100/{filme.sh,filme4.sh,monte.sh} $R/v16/
mkdir -p $R/v17/tir $R/v17/robots; cp $S/v17/tir/crochets.py $S/v17/tir/essais/tir.js $R/v17/tir/; cp $S/v17/robots/{robot.js,robot_page.js,ensemble.js,singe.js,campagne.sh,lire.py} $R/v17/robots/; cp $S/v17/LISEZMOI.md $S/v17/wf/d.js $R/v17/; mkdir -p $R/v17/outils; cp $S/v17/outils/{at7.sh,dossier7b.sh} $R/v17/outils/
