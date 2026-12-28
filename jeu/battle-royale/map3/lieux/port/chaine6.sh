S=/tmp/claude-0/s/676820219990/scratchpad;D=$S/equipes/port;cd $D/donnees
bash monte.sh neuf > ../monte.log 2>&1; echo "code $?" >> ../monte.log; grep -q "code 0" ../monte.log && bash bots.sh b3 > ../b3.out 2>&1
