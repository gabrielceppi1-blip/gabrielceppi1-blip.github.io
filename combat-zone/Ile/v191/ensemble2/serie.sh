# bash serie.sh : page a again, then the whole series for two players
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v191/ensemble2; . ./moi.sh; echo "return await ouvre('a',{ile:2,w:900,h:520}).then(()=>'a prête',e=>'a '+e.message.slice(0,300))" > essais/_ouvre.js; timeout 120 bash $AT script essais/_ouvre.js s=110 page=constructor > log/ouvre.log 2>&1; bash $AT pages >> log/ouvre.log; echo "OUVERT $(date -u +%H:%M:%S)" >> log/ouvre.log
bash s.sh dz.js '{"carte":"ligne","manches":5,"ms":80000,"vie":55,"mem":1,"part":"a"}' 170 dz > log/r_dz.log 2>&1
bash s.sh dm.js '{"L":[{"m":"inf","carte":"ruines","ms":45000,"part":"a","at":45},{"m":"esc","carte":"depot9","ms":45000,"part":"a","at":45,"quand":"jeu"}]}' 200 dm1 > log/r_dm1.log 2>&1
bash s.sh dm.js '{"L":[{"m":"conf","carte":"cale","ms":40000,"part":"a","at":35},{"m":"tournoi","carte":"usine","ms":50000,"part":"a","at":40,"quand":"jeu"}]}' 200 dm2 > log/r_dm2.log 2>&1
bash s.sh dbr.js '{}' 270 dbr > log/r_dbr.log 2>&1
echo "TOUT FAIT $(date -u +%H:%M:%S)" >> log/ouvre.log
