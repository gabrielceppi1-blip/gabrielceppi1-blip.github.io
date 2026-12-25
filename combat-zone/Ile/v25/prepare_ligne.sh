# the commit of the site, made ahead; nothing is pushed here
set -e
S=/tmp/claude-0/s/676820219990/scratchpad; REPO=/home/user/gabrielceppi1-blip.github.io
cd $REPO; git fetch -q origin main; git worktree prune; [ -d /tmp/claude-0/s/676820219990/scratchpad/enligne ] && git worktree remove --force $S/enligne || true; git worktree add -q --detach $S/enligne origin/main; cd $S/enligne
git rm -rq --cached combat; rm -r combat; cp -rl $S/web/lien25 combat; git -c core.compression=0 add combat; git status --short | wc -l
git commit -q -F - <<'M'
Combat Zone v2.5 en ligne

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01EBc86qQGF9on7F62rrVUPi
M
git diff --stat --name-status origin/main HEAD | awk '{print $1}' | sort | uniq -c; git diff --name-only origin/main HEAD | grep -v '^combat/' | head; du -sm combat; md5sum combat/jeu.js $S/web/lien25/jeu.js; echo PRET
