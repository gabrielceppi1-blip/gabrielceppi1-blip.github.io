#!/bin/bash
# fait.sh : refaire les modeles et les images (prend.py et arbustes.py d'abord si sk/ est vide)
cd $(dirname $0);bash py.sh conv.py;python3 teintes.py;python3 affiches.py;bash py.sh cuit_buisson.py;bash py.sh fab_ca.py | grep "RATE\|^kit"
