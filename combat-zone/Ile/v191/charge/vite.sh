# bash vite.sh : Base + neuf + corr.json -> the program and the page of web/legercharge191 (20 s, pictures untouched)
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v191/charge; . ./moi.sh; rm -rf neuf/__pycache__; python3 fais_corr.py || exit 1; bash ../../v15/outils/refaire.sh $DOSSIER | tail -3; cd $S
NODE_PATH=$PWD/view/node_modules:$PWD/net/node_modules web/npm/node_modules/.bin/esbuild v191/charge/Ile/jeu.js --bundle --minify --format=iife --outfile=ile/jeucharge191.min.js --log-level=warning || exit 1
python3 v191/charge/outils/vite.py $S/v191/charge/Ile $S/web/legercharge191 $S/ile/jeucharge191.min.js; date -u +%H:%M:%S
