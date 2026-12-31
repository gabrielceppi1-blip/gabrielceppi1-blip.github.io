#!/bin/bash
# fait.sh : tous les modeles des trois lieux
cd $(dirname $0);PT=kiosque bash py.sh bat_pt.py kit kiosque buvette sol herbe;PT=moulin bash py.sh bat_pt.py tour meunier sol;PT=bergerie bash py.sh bat_pt.py bergerie sol
