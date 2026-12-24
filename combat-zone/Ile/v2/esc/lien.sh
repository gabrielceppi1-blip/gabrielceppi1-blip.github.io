# bash lien.sh : the new files of the places into f2 (links of plusv2, never written in place), f → f2
cd /tmp/claude-0/s/676820219990/scratchpad/v2/esc; for x in neuf_f/*; do n=$(basename $x); cmp -s $x f2/$n || { cp $x f2/.n && mv -f f2/.n f2/$n; echo "$n"; }; done | wc -l; rm -f f; ln -s $PWD/f2 f; ls -la f | cut -c1-120
