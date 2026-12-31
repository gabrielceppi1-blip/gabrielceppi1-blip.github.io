S=/tmp/claude-0/s/676820219990/scratchpad; D=$S/equipes/fort; cd $D/donnees
python3 matieres_fs.py > ../mat.log 2>&1; ./py.sh bat_fs.py entrepot_fs_porte entrepot_fs_couloir_o entrepot_fs_couloir_n entrepot_fs_ronde > ../bat2.log 2>&1
PYTHONDONTWRITEBYTECODE=1 $S/blender/env/bin/python verifie_fs.py $S/equipes/terrain3/pret pose > ../verif.log 2>&1
cd $S/equipes/terrain3; cp pret/m2_carte.json pret/m2_jeu.json pret/m2_paquets.json pret/m2_loin.json pret/m2_sol.bin.gz pret/m2_loin.bin.gz pret/m2_mini.webp $D/essai/pret/; cp data/m2_plan.webp $D/essai/data/; rm -f $D/donnees/avant_fs.npz $D/essai/pret/fs_loin_marque.json; cd $D/donnees; python3 pose.py ../essai/pret ../essai/data > ../pose.log 2>&1
grep '^\./py.sh rendu' ../suite.sh | bash
