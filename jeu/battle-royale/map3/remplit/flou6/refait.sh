#!/bin/bash
# refait.sh : copie neuve de la map dans essai/ puis pose (a lancer avant planche.sh ; effacer essai/ apres : 80 Mo)
cd $(dirname $(realpath $0)); mkdir -p essai/pret essai/data; A=../../final/etat/pret
cp -L $A/{idm,rpm,num,vd}_kit.{json,bin} $A/m2_paquets.json $A/{idm_phare,rpm_cuve_gaz,num_distrib,vd_citerne}_{col,arm}.webp /home/user/gabrielceppi1-blip.github.io/fichiers/photos/batiments/ind_{peint,larmee}_{col,nor,arm}.webp essai/pret/; ./pose_flou6.sh essai/pret essai/data
