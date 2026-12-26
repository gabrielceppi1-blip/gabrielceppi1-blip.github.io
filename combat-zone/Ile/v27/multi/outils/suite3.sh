#!/bin/bash
cd /tmp/claude-0/s/676820219990/scratchpad/v27/multi; export DEV=1 LONG=1500
while ! grep -q FINI log/n2.log; do sleep 3; done
FOU=1 GARDE=1 VIDE=1 MAXS=1200 MAPS=moulin,moulin,moulin,moulin,moulin,moulin,moulin,moulin bash outils/lance.sh n3 partie.cjs 5
PRE=q0_ MAXS=1500 GW=960 GH=540 H=11 MAPS=cite,ruines,fonderie,valbrune bash outils/lance.sh q0 pres.cjs 6
