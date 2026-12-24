# bash construit.sh : the real page with the clean-up, web/Ilev2m.html and web/legerv2m
S=/tmp/claude-0/s/676820219990/scratchpad; M=$S/v2/menage; rm -rf $M/Tout $M/plusm; cp -r $S/v2/Tout192 $M/Tout; cp $M/neuf/* $M/Tout/; (cd $M && VU= python3 crochets.py $M/Tout/) || exit 1
cp -rl $S/plus192 $M/plusm; for f in $M/f/*; do rm -f $M/plusm/$(basename $f); cp $f $M/plusm/; done
cd $S; LEGER=1 PLUS=$M/plusm bash v18/outils/build18.sh v2/menage/Tout v2m
