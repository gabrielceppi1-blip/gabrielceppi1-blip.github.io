#!/bin/bash
# base.sh : takes Final26 and the link lien26 of this moment as my base
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/fluide; rm -rf base26 $S/web/lienfluide; mkdir base26; cp $S/v26/Final26/*.{js,html,css} base26/ 2>/dev/null
cp -rl $S/web/lien26 $S/web/lienfluide; for f in index.html jeu.js f/liste.json; do rm -f $S/web/lienfluide/$f; cp $S/web/lien26/$f $S/web/lienfluide/$f; done
bash outils/dev.sh $PWD/base26 $PWD/base.dev.js; OUT=nets.dev.js SRC=src_nets python3 outils/fab.py corr_nets.json; python3 corr_gels.py; python3 outils/fab.py corr_nets.json corr_gels.json
