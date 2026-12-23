# bash range18.sh "message" : keeps the work of the 1.8 in the repository
S=/tmp/claude-0/s/676820219990/scratchpad/v18; R=/home/user/gabrielceppi1-blip.github.io/combat-zone/Ile/v18; mkdir -p $R/{outils,plans,portes,largages,meubles,matieres}
cp $S/LISEZMOI.md $R/; cp $S/outils/*.py $S/outils/*.sh $S/outils/*.cjs $S/outils/*.js $R/outils/; cp $S/credits18.py $S/photo_maisons.cjs $S/corr_fin.json $R/ 2>/dev/null; mkdir -p $R/essais; cp $S/ensemble/essais/*.js $S/portes/*.sh $S/largages/essais/*.js $S/largages/essais/*.cjs $R/essais/ 2>/dev/null; cp $S/plans/*.py $R/plans/; cp $S/portes/{faire_portes.py,corr_portes.json} $S/portes/neuf/*.js $S/portes/essais/*.js $R/portes/ 2>/dev/null; cp $S/largages/{corr_largages.json,crochets.py} $S/largages/neuf/*.js $R/largages/ 2>/dev/null; cp $S/meubles/{prendre.py,sk.py,emballer.py,pieces.py,tout.sh,credits_sk.txt} $R/meubles/; cp $S/matieres/{prendre.py,papiers.py} $R/matieres/
cd /home/user/gabrielceppi1-blip.github.io; git add combat-zone; git commit -q -F - <<M
$1

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EBc86qQGF9on7F62rrVUPi
M
git push -q origin HEAD:claude/nice-goldberg-sjvjoy 2>&1 | tail -1; git log --oneline -1
