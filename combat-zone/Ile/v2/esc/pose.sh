# bash pose.sh <data folder> : puts the sixteen repaired files of the eight places into a data folder (a new file renamed over the old name: the hard links stay whole)
for x in /tmp/claude-0/s/676820219990/scratchpad/v2/esc/neuf_f/plus_esc_*; do n=$(basename $x); cp "$x" "$1/.$n.n" && mv -f "$1/.$n.n" "$1/$n"; done; echo "$(ls $1/plus_esc_* | wc -l) fichiers"
