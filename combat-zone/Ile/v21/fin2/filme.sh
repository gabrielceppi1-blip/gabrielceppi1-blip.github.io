#!/bin/bash
# bash filme.sh [w=1280 h=720 carte=ligne plans=debout,armee de=0 a=240 n=24 textures=1 lisse=2 …] : records the film (see FILM.md). Can be stopped and started again; two or three at once share the shots.
cd /tmp/claude-0/s/676820219990/scratchpad/v21/fin2; bash monte.sh >/dev/null; for i in $(seq 1 60); do node banc/banc.cjs film fin=2 textures=1 ombre=4096 pres=2048 lisse=2 "$@" > log/filme_$$.log 2>&1; R=$?; tail -2 log/filme_$$.log; [ $R = 0 ] && break; echo "$(date -u +%H:%M:%S) la page s'est fermée, on recommence"; sleep 5; done
