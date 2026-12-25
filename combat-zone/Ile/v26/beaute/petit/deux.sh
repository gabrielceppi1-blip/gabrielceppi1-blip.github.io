cd /tmp/claude-0/s/676820219990/scratchpad/v26/beaute/petit; for v in ${V:-avant apres}; do nice -n 10 timeout 400 node petit.cjs $v ${1:-rue,mur,ombre} "$2" ${3:-0}; done
