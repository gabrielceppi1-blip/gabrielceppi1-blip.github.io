#!/bin/bash
cd "$(dirname "$0")"
python3 -u -I prend2.py 868964 871671 568834 104954 320345 725402 65290 > dl2.log 2>&1
sleep 30
python3 -u -I cherche.py "helicopter alarm:1:20:5" "cockpit warning:1:20:5" "glass shatter window:0.5:6:5" "switch click heavy:0.1:3:5" "nuclear explosion:3:40:6" "wind high altitude:6:60:4" "metal groan stress:2:20:5" "engine convoy military:4:60:5" "tank:3:60:7" "bulldozer:4:60:4" "cannon:1:12:5" "shock wave wind trees:3:30:4" "crowd army shouting:3:30:4" > cherche2.txt 2>&1
