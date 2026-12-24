# the sources of the tests without a page: their own copy, so that an open page is never disturbed
S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/v192/pose/hors/Ile; rm -rf $D; mkdir -p $D; cp $S/v191/Tout/*.js $D/; cp $S/v192/pose/neuf/* $D/; python3 $S/v192/pose/crochets.py $D/
