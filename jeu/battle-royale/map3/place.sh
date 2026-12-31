#!/bin/bash
# place.sh commande… : 3 calculs a la fois au plus sur la machine, et jamais avec moins de 4 Go libres (le chef prend 2 places quand il photographie le jeu)
S=/tmp/claude-0/s/676820219990/scratchpad
while :; do
  if [ "$(awk '/MemAvailable/{print int($2/1048576)}' /proc/meminfo)" -ge 4 ]; then
    for i in 1 2 3; do exec 9>>$S/v16/calcul$i.lock; if flock -n 9; then "$@"; exit $?; fi; exec 9>&-; done
  fi; sleep 2
done
