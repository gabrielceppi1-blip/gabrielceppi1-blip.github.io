#!/bin/bash
# tout29.sh : fabrique tout, nettoie les bots, pose et controle
cd /tmp/claude-0/s/676820219990/scratchpad/equipes/temoin29/donnees;bash py.sh bat31.py entrepot_tf_eau entrepot_tf_a entrepot_tf_b entrepot_tf_atelier cheminee_tf entrepot_tf_dalle entrepot_tf_sol_a entrepot_tf_sol_b entrepot_tf_sol_c entrepot_tf_sol_d | grep -a "FAIT\|RATE" | grep -v tf_porte | cut -c1-150;bash py.sh bots_net.py | tail -30 | cut -c1-600;bash ../../place.sh bash suite.sh;bash v.sh v5
