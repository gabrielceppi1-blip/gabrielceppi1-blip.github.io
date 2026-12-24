# bash attend.sh <Mo libres> commande… : waits (25 min at most) for the memory, then does it
n=$1; shift; f(){ bash -c "$(sed -n '/^libre()/p' /tmp/claude-0/s/676820219990/scratchpad/v15/outils/at.sh); libre"; }; for i in $(seq 1 300); do m=$(f); [ "$m" -gt $n ] && break; sleep 5; done; echo "libre $m $(date -u +%H:%M:%S)"; "$@"
