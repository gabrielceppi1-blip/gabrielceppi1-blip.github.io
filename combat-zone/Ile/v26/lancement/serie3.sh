#!/bin/bash
S=/tmp/claude-0/s/676820219990/scratchpad; cd $S/v26/lancement; L=$PWD; rm -rf /tmp/claude-0/pl_*
bash $S/v25/tour.sh 9 bash duo/amis.sh d2 'n_avant.js={"m":"duo","k":1,"s":14}'
sed -i "s/say('ÉTAPES'/say('POIDS',await p.evaluate(()=>{const o={};for(const n of window.CZ_VOULUS??[]){const k=n.replace(\/\\\\d+\/g,'#').slice(0,10)+n.slice(-5);(o[k]??=[0,0])[0]++;o[k][1]+=Math.round((CZ_POIDS.get(n)??0)\/1e3)}return JSON.stringify(Object.entries(o).sort((a,b)=>b[1][1]-a[1][1]).slice(0,40)).slice(0,1500)}));say('ÉTAPES'/" etapes/br1.cjs
LIGNE=100 PROFIL_D=/tmp/claude-0/pl_g MAXS=700 TICS=1 bash run.sh g1 br1
LIGNE=100 PROFIL_D=/tmp/claude-0/pl_g MAXS=900 TICS=1 MODES_L=mme,survie,esc bash run.sh g2 mesure,br1,modes
rm -rf /tmp/claude-0/pl_g; LIGNE=100 PROFIL_D=/tmp/claude-0/pl_h MAXS=900 MODES_L=mme,survie,esc bash run.sh g3 modes
rm -rf /tmp/claude-0/pl_*; touch journal/serie3.fini
