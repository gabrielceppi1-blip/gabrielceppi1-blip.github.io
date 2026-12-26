# bash suite.sh : the tests with the weightless friend, one after the other, as soon as the page is there
cd /tmp/claude-0/s/676820219990/scratchpad/v191/amis; . ./moi.sh; for i in $(seq 1 150); do bash $AT pages 2>/dev/null | grep -q -x a && break; sleep 1; done; echo "PAGE LÀ $(date -u +%H:%M:%S)" >> log/journal.log
bash s1.sh '{"L":[{"m":"inf","carte":"ruines","s":36,"chaque":8,"tire":0,"apres":6,"apres2":12}]}' 200 > log/r_inf.log 2>&1
bash s1.sh '{"L":[{"m":"esc","carte":"depot9","s":24,"chaque":8,"tire":14,"apres":5,"apres2":12}]}' 200 > log/r_esc.log 2>&1
bash s1.sh '{"L":[{"m":"conf","carte":"cale","s":20,"chaque":8,"tire":25,"apres":5,"apres2":8}]}' 160 > log/r_conf.log 2>&1
bash s1.sh '{"L":[{"m":"survie","carte":"ligne","s":30,"chaque":10,"tire":60,"vie":60,"apres":6,"apres2":8}]}' 160 > log/r_surv.log 2>&1
