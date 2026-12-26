# bash apres.sh <log of the build> <folder of pictures> <log> [args of the bench] : waits for the pack, then for the memory, then takes the pictures
O=/tmp/claude-0/s/676820219990/scratchpad/v25/objets; cd $O; L=$1; D=$2; G=$3; shift 3
for i in $(seq 1 360); do grep -q "total pres\|Error" $L && break; sleep 5; done
for i in $(seq 1 120); do [ "$(free -m | awk 'NR==2{print $7}')" -gt 3800 ] && break; sleep 5; done
grep -q "total pres" $L && timeout 560 node banc/banc.cjs supermarche $D "$@" > $G 2>&1
