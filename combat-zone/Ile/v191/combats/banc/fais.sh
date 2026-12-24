# bash fais.sh : bundles the bench twice, with the old heads (avant.mjs) and with the new ones (apres.mjs)
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v191/combats; cd $D/banc
for v in avant apres; do rm -rf $v; mkdir $v; cp monde.js pas.js nage.js iles.js noms.js banc.js $v/; cp $S/v191/Base/ia.js $S/v191/Base/humains.js $v/; done
cp $D/neuf/humains.js apres/; python3 $D/crochets.py $D/banc/apres/
for v in avant apres; do NODE_PATH=$S/view/node_modules $S/web/npm/node_modules/.bin/esbuild $v/banc.js --bundle --format=esm --platform=node --outfile=$v.mjs --log-level=error; done; ls -la *.mjs | cut -c20-
