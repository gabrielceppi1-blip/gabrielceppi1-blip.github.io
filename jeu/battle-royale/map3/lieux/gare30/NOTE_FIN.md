# GARE-MINUIT, copie gare30 : UN SEUL SOL (29 dec.). gare29 reste en ligne et n'a pas ete touchee. Pas encore pose.
1. **Poser** : dans `final/pose_lieux.py` et `final/suite_pose.py`, `DOS` : `'gare':'gare30'`, puis la chaine habituelle. Seul : `cd /tmp/claude-0/s/676820219990/scratchpad/equipes/gare30/donnees && bash py.sh pose.py <pret> <data>`.
2. **Fait** : plus aucun trottoir porte par un batiment (`trottoir` vide dans lib0_gm.py). Rue avec places de bus et de taxis, trottoir et parvis d'un seul morceau jusqu'aux murs (recouvrement 0, trou 0) ; une bordure le long de la rue, une basse vers l'herbe ; plus de touffes dans les paves ; rue est prolongee jusqu'a la vraie route.
3. **Pas touche** : rails, quais, trains, plaque tournante, facades, interieurs. `preuve_rail.py` : 0 objet gene le train.
4. **Seuils** : sol 5 a 6 cm sous chaque porte, sauf la rotonde (12 cm au plus au mur, puis pente vers la plaque) et le depot (quai de chargement a 1,24 m, comme avant). Portes cote quais : non mesurees, elles donnent sur le quai.
5. **A pied et bots** : ATTEINT a pied : 15668 m2 au sol, 95 % du sol libre ; BOTS 727 points 943 liens, plus grand groupe 727.
6. **Deux poses sur une copie de la map nue** : identiques. flotte.py : FLOTTE 7, VIDE 17, comme gare29.
7. **Refaire** : `bash tout30.sh` (tout) ou `bash tout30.sh sol` (sol seul) ; chiffres dans sol.log, dessous.log, verif.log, rail.log.
8. **Reste laid** : nord de l'atelier, la berge de la vraie route tombe juste derriere (sa bordure a ete ajoutee APRES la derniere image regardee : controles bons, pas revue) ; pentes jusqu'a 46 % a la sortie ouest de la rue ; beaucoup de murs, haies et panneaux poses de travers dans la cour (d'avant).
9. **Pas prouve** : rien vu en jeu ; coffres non essayes avec butin_lieux.py ; depot, maison, cantine, lampisterie et rotonde pas regardes a pied.
