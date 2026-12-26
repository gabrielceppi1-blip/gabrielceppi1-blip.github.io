# after the first run: the missing or outdated ones, then the lines
S=/tmp/claude-0/s/676820219990/scratchpad;C=$S/v25/corps;PY=$S/blender/env/bin/python; cd $C
while pgrep -f "outils/tout.sh" >/dev/null; do sleep 3; done
bash outils/tout.sh "$@"
