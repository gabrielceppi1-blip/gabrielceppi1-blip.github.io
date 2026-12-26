# bash tout2.sh : two blind pages of the assembled game that play together, then the series
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v191/ensemble2; bash leger.sh 2 a b > log/ouvre.log 2>&1; rm -f log/r_*.log
bash s.sh dz.js '{"carte":"ligne","manches":5,"ms":80000,"vie":55,"mem":1,"part":"a"}' 170 dz > log/r_dz.log 2>&1
bash s.sh dm.js '{"L":[{"m":"inf","carte":"ruines","ms":40000,"part":"a","at":45},{"m":"esc","carte":"depot9","ms":40000,"part":"a","at":45,"quand":"jeu"}]}' 180 dm1 > log/r_dm1.log 2>&1
bash s.sh dm.js '{"L":[{"m":"conf","carte":"cale","ms":35000,"part":"a","at":35},{"m":"tournoi","carte":"usine","ms":40000,"part":"a","at":40,"quand":"jeu"}]}' 180 dm2 > log/r_dm2.log 2>&1
bash s.sh dbr.js '{}' 220 dbr > log/r_dbr.log 2>&1
echo "TOUT FAIT $(date -u +%H:%M:%S)" >> log/ouvre.log
