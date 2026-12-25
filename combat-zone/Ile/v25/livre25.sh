# bash livre25.sh : puts S/web/lien25 in combat/ on main (made by fin25.sh). Not run by the assembly team.
set -e
S=/tmp/claude-0/s/676820219990/scratchpad; REPO=/home/user/gabrielceppi1-blip.github.io
cd $REPO; git fetch -q origin main; git worktree prune; rm -rf $S/enligne; git worktree add -q --detach $S/enligne origin/main; cd $S/enligne
git rm -rq --cached combat; rm -r combat; cp -rl $S/web/lien25 combat; git add combat; git status --short | wc -l
git commit -q -F - <<'M'
Combat Zone v2.5 en ligne

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EBc86qQGF9on7F62rrVUPi
M
timeout 900 git push origin HEAD:main 2>&1 | tail -1; cd $REPO; git worktree remove --force $S/enligne; md5sum $S/web/lien25/jeu.js
