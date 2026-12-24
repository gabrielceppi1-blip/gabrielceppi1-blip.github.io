# bash nouveau.sh <part> <port> : a workshop folder of the 1.9.1
S=/tmp/claude-0/s/676820219990/scratchpad; N=$S/v191; P=$1; D=$N/$P; mkdir -p $D/neuf $D/log $D/vues; cp -r $S/v19/ensemble/essais $D/essais; cp -al $S/plus19 $D/f
for l in Plan Essai; do ln -sfn $(readlink -f $S/v19/ensemble/$l) $D/$l; done; echo '[]' > $D/corr.json; cp $S/v19/ensemble/crochets.py $D/
echo "export DOSSIER=$D PORT=$2 BASE=$N/Base; AT=$S/v17/outils/m2/at_libre.sh" > $D/moi.sh
for f in un_essai.sh deux.sh; do sed -e "s#$S/v19/ensemble#$D#g" -e 's/ export PRIO=1;//' $S/v19/ensemble/$f > $D/$f; done
echo "$P $(ls $D/f | wc -l) $(cat $D/moi.sh | cut -c1-120)"
