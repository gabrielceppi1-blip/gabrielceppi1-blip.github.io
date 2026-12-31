#!/bin/bash
# vue.sh <pret> <sortie> : les six vues de controle
cd $(dirname $(realpath $0)); export L=600 HT=440 COL=3 E=12
V=${V:-"rp_camion_citerne:-55:8:4.2:0,-2.4,1.2:30 rp_camion_citerne:125:12:5:0,2.6,1.5:30 rp_camion_citerne:0:4:8:0,0,1.4:34 rp_camion_bache:-35:10:8:0,0,1.6:34 rp_camion_fret:125:10:8:0,.5,1.8:34 gu_camion_b:-55:8:8:0,0,1.6:34"}
/tmp/claude-0/s/676820219990/scratchpad/blender/env/bin/python -W ignore rendu6.py $1 $2 $V 2>&1 | grep -E "Error|^img" | tail -3
