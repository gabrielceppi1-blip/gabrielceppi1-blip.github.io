#!/bin/bash
# marie.sh <équipes…> : pose le travail de chaque équipe par-dessus le dépôt R, dans S/equipes/final/jeu ; dit les conflits. Base = la copie de départ (commit c9d473a).
S=/tmp/claude-0/s/676820219990/scratchpad; R=/home/user/gabrielceppi1-blip.github.io; F=$S/equipes/final; mkdir -p $F/jeu/sortie; (cd $R/jeu && tar cf - --exclude=./sortie .) | tar xf - -C $F/jeu; [ -e $F/jeu/sortie/cache ] || ln -s $S/equipes/gpu/jeu/sortie/cache $F/jeu/sortie/cache
for e in "$@"; do T=$S/equipes/$e/jeu; (cd $T; find . \( -path ./sortie -o -path ./outils \) -prune -o -name '*.js' -print) | while read f; do f=${f#./}
 if ! git -C $R show ${BASE:-c9d473a}:jeu/$f > $F/base.tmp 2>/dev/null; then cmp -s $T/$f $F/jeu/$f || { mkdir -p $(dirname $F/jeu/$f); cp $T/$f $F/jeu/$f; echo "$e NEUF $f"; }; continue; fi
 cmp -s $F/base.tmp $T/$f && continue; git merge-file -p $F/jeu/$f $F/base.tmp $T/$f > $F/m.tmp; c=$?; cp $F/m.tmp $F/jeu/$f; [ $c = 0 ] && echo "$e $f" || echo "$e $f CONFLIT $c"; done; done; unlink $F/base.tmp; unlink $F/m.tmp 2>/dev/null
