#!/bin/bash
# tout_d.sh "<pieces>" "<lieux a controler>" : construction finale dans ../modeles, puis controles (essai/ctl = liens vers nos pieces, sinon celles de lieux2) ; temoin essai/tout_d.fini
O=$(cd "$(dirname "$0")" && pwd); cd $O; export SORTIE27=$O/../modeles; E=$O/../essai; echo "en cours" > $E/tout_d.fini; : > $E/tout_d.bat; : > $E/tout_d.ctl
for q in $1; do ./py.sh batir27.py $q >> $E/tout_d.bat 2>&1; done; echo batis > $E/tout_d.fini
mkdir -p $E/ctl; for d in $O/../../lieux2/modeles $O/../modeles; do for f in $d/*.json $d/*.bin; do ln -sfn "$f" "$E/ctl/$(basename "$f")"; done; done; export SORTIE27=$E/ctl
for q in $2; do ./py.sh controle27.py $q >> $E/tout_d.ctl 2>&1; done; echo ok > $E/tout_d.fini
