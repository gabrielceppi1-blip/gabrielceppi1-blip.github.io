# bash tout.sh : the whole series on the two open pages, one after the other
cd /tmp/claude-0/s/676820219990/scratchpad/v191/amis; for i in $(seq 1 60); do tail -1 log/ouvre.log | grep -q OUVERT && break; sleep 2; done
bash s.sh dz.js '{"carte":"ligne","manches":5,"ms":95000,"vie":55,"mem":1,"part":"a"}' 200 dz > log/r_dz.log 2>&1
bash s.sh dm.js '{"L":[{"m":"inf","carte":"ruines","ms":75000,"part":"a","at":45},{"m":"esc","carte":"depot9","ms":70000,"part":"a","at":45,"quand":"jeu"}]}' 270 dm1 > log/r_dm1.log 2>&1
bash s.sh dm.js '{"L":[{"m":"conf","carte":"cale","ms":40000,"part":"a","at":35},{"m":"tournoi","carte":"usine","ms":60000,"part":"a","at":40,"quand":"jeu"},{"m":"inf","carte":"quai7","ms":50000,"part":"b","at":30}]}' 270 dm2 > log/r_dm2.log 2>&1
bash s.sh dbr.js '{}' 270 dbr > log/r_dbr.log 2>&1
bash s.sh dsec.js '{"duo":1}' 150 dsec > log/r_dsec.log 2>&1; echo TOUT FAIT $(date -u +%H:%M:%S) >> log/journal.log
