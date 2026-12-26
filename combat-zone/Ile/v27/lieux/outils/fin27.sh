#!/bin/bash
# fin27.sh : the whole pack with full shade, controls, contact sheets
O=$(cd "$(dirname "$0")" && pwd); cd $O; export SORTIE27=$O/../modeles; L=$O/../essai; V=$O/../vues; mkdir -p $V $L; rm -f $L/fin.*
for q in chateau_cour chateau_sud chateau_est chateau_logis chateau_ouest cimetiere stade_terrain stade_sud stade_nord stade_ouest stade_est stade_parking immeuble_arcades immeuble_vollaire immeuble_belvedere; do ./py.sh batir27.py $q; done > $L/fin.bat 2>&1; echo ok > $L/fin.1
./py.sh controle27.py chateau cimetiere stade immeuble_arcades immeuble_vollaire immeuble_belvedere > $L/fin.ctl 2>&1; ./py.sh cable27.py >> $L/fin.ctl 2>&1; echo ok > $L/fin.2
CH="chateau_cour chateau_sud chateau_est chateau_logis chateau_ouest"; ST="stade_terrain stade_sud stade_nord stade_ouest stade_est stade_parking"; IM="immeuble_arcades immeuble_vollaire@32,0,0,0 immeuble_belvedere@66,0,0,0"
r(){ ./py.sh rendu27.py "$@" > $L/fin.r 2>&1; }
r $V/chateau.jpg 3 760 500 $CH sol=-4.5 spp=10 -- "1.5,-14.2,1.7>-5,9,4.2,75" "-7.0,13.4,1.75>6,10,2.4,80" "13.6,8.8,6.7>8,13.5,6.0,82" "17.5,9.2,-2.2>5,9.2,-2.6,80" "-5,17.2,6.7>-19.7,16.6,9.5,72" "-15,-6.2,1.8>-15,4,2.6,78"; echo ok > $L/fin.3
r $V/chateau_ensemble.jpg 2 1000 640 $CH cimetiere@-52,-14,-4.5,0 sol=-4.5 spp=10 -- "-48,-56,24>-8,-4,2,56" "48,-34,22>0,0,2,52"; echo ok > $L/fin.4
r $V/cimetiere.jpg 3 760 500 cimetiere chateau_ouest@52,14,4.5,0:far chateau_sud@52,14,4.5,0:far chateau_cour@52,14,4.5,0:far sol=0 spp=10 -- "0,-17,1.7>0,0,1.9,65" "-12.6,-9.4,1.7>4,5,1.0,75" "-9.7,.2,1.7>-10.3,5,1.2,72" "2.3,11.0,1.75>-2.2,8.9,1.1,92" "4.2,-6.6,1.7>13,5,1.9,72" "-20,-20,11>1,1,0,56"; echo ok > $L/fin.5
r $V/stade.jpg 3 760 500 $ST sol=-.1 spp=10 -- "-6,9,1.7>4,-30,3,72" "14,-35.4,6.2>-10,6,1,75" "-5.4,-35,1.7>-12,-38.4,1.2,85" "-31,-42.6,1.7>-19,-38.9,1.8,75" "-17,36.4,1.7>4,32.4,1.4,78" "-67,-8,1.7>-54,2,2.6,75"; echo ok > $L/fin.6
r $V/stade_ensemble.jpg 2 1000 640 $ST sol=-.1 spp=10 -- "-88,-66,36>-6,0,0,52" "70,48,30>4,0,0,56"; echo ok > $L/fin.7
r $V/immeubles_1.jpg 3 760 500 $IM sol=0 spp=10 -- "-3,-16,1.7>1.5,-4,4,80" "-3.6,-1.6,9.2>-1.5,-5.5,8.3,85" "-2.6,-1.6,1.8>-8,-5.4,1.2,85" "25.4,-1.2,9.2>31,-6,8.4,82" "35.2,-1.4,1.8>41,-6,1.2,85" "24.2,2.6,32.4>38,-5,31.6,78"; echo ok > $L/fin.8
r $V/immeubles_2.jpg 3 760 500 $IM sol=0 spp=10 -- "66.2,-9,1.8>66,0,1.9,80" "56.4,-1.0,12.5>58.4,-6.2,11.6,85" "76,.3,12.5>56,.3,12.0,75" "65.3,1.7,12.6>65.2,6,12.0,88" "64.2,-5.8,43.4>56.5,-1.5,41.6,80" "79.6,-3.4,12.4>78,6,11.9,80"; echo ok > $L/fin.9
r $V/immeubles_ensemble.jpg 2 1000 640 $IM sol=0 spp=10 -- "-26,-56,12>34,0,17,62" "112,46,46>40,0,16,52"; echo ok > $L/fin.fini
