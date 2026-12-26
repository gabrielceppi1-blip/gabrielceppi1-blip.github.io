# the four shops, once the churches have had their light
cd /tmp/claude-0/s/676820219990/scratchpad/v25/objets; for i in $(seq 1 600); do [ -f log/egl_fini.log ] && break; sleep 6; done
for n in epicerie cafe boulangerie quincaillerie; do python3 outils/boutiques.py $n 48 > log/bout_$n.log 2>&1; python3 outils/marche.py boutique_$n garde >> log/bout_$n.log 2>&1; done; echo fini > log/bout_fini.log
