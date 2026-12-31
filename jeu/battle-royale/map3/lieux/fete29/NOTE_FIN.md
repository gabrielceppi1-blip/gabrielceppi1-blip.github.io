# GRAND-FRISSON (fête foraine), UN SEUL SOL : fini le 29 déc. Copie de `fete`, qui n'a pas bougé.
1. **Sol** : bitume (rue des forains, cour des roulottes, parking), un seul pavé partout ailleurs, 4 pelouses. Ils partagent tout le terrain clos : aucun recouvrement, aucun trou. Une bordure de rue, une bordure de pelouse. Zones dans `plan_gf.py` (`CLOS`, `LOTS` = bitume, `COURS` = pavé) et `formes` de `lieu_gf.py`.
2. **Bâtiments** : `trottoir` ne fait plus rien (`lib_vt.py`). Dalles de la grande roue, de la tour de chute et du phare enlevées : le pavé passe dessous. Manège : trois marches de 0,17 m. Quai de la roue : une marche de 0,2 m en plus.
3. **Hauteurs** (`ZB.update` dans `lieu_gf.py`) : une seule pente de l'entrée (3,6) à la place (0). Changés : direction 3,7, autos 2,5, glaces 2,1, gaufrerie 1,1, maison hantée 0,95, roue 1,05, chute 0,85, phare 0,65.
4. **Palissade** : elle suit le terrain sans marches (`mur_pal` dans `bat_gf.py`, 9 morceaux `entrepot_gf_mur0…8` écrits d'après `enceinte.json`). Si le terrain change, les refaire : la suite le fait.
5. **Déplacés, rien d'ajouté** : baraques de l'allée espacées, râtelier à vélos sur le pavé. Roulottes et camions sont sur le bitume.
6. **Refaire** : `cd S/equipes/fete29/donnees && bash fin29.sh` (4 à 10 min) : sol, palissade, marche, bots, deux poses sur une copie, flotte, vues dans `planche.jpg`. Un bâtiment seul : `bash py.sh bat_gf.py NOM`. Plan des zones : `essai/plan.png`.
7. **Chiffres** : à 0,2 m et 1 m de chaque porte, 0,10 m d'écart au plus. À 2 m, 0,17 devant cantine, autos et atelier. 99 % du sol libre atteint à pied, 872 points de bots gardés en un groupe (8 coupés, laissés de côté), deux poses identiques, FLOTTE 0, les 5 VIDE sont les mêmes qu'avant (hors du lieu).
8. **Reste laid** : talus d'herbe raide entre la route et le dos de la direction et de la gaufrerie (la route passe plus haut) ; 49 m² de sol dur à plus de 33 % ; toits plats gris vus du ciel.
9. **Pas prouvé** : pas vu dans le vrai jeu ; arbres et vraie herbe invisibles dans la visionneuse ; coffres pas contrôlés sur ce nouveau sol.
10. **Pour poser** : dans `final/pose_lieux.py`, ligne 3, ajouter `'fete':'fete29'` à `DOS`, puis la commande habituelle avec `fete`.
11. **Crédits** : `donnees/CREDITS_AJOUT.txt`, les mêmes 27 auteurs.
