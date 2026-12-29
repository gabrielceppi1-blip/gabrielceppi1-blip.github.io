# MOBILIER DE RUE (29 déc.) : posé sur une copie, pas en ligne, pas essayé dans le jeu
1. **Poser** : `mobilier` dans la liste de `final/pose_lieux.py`, après tous les lieux et juste avant `transport`. Seul : `bash ../../rue29/donnees/py.sh pose.py <pret> <data>` depuis `donnees/`. Il ôte d'abord ses objets (`mo_*`) : relançable.
2. **Si VERTIGE ou les routes changent** : `bash etat.sh` (refait la copie d'essai, 8 min) puis `bash suite.sh` (5 min) : murs des affiches, poteaux, fils et panneaux de direction sont calculés d'avance par `prepare.py` et dessinés par `fab_mo.py`.
3. **Fichiers** : `table_mo.py` (modèle, taille), `convertit_mo.py` (allège ; demande `prend.py`, les gros téléchargements sont effacés), `images_mo.py` (couleurs, textes effacés, panneaux, affiches), `textes_mo.py` (tous les noms), `commun_mo.py` (lit sols, murs, portes, bots), `pose.py` (combien et où : table `LX`), `voir_mo.py` (photos d'un lieu posé).
4. **Règles codées** : 0,35 m de la bordure, 1,9 m d'une porte, écart propre à chaque objet, plafond de 16 objets pour 100 m de rue (`plein`), rien sur un chemin de bot. Le compte est dans `compte.txt`.
5. **Feux** : trois matières `ind_feu_rouge`, `ind_feu_orange`, `ind_feu_vert`, communes à TOUS les feux : ils changeront ensemble tant qu'on n'en fait pas deux jeux.
6. **Panneaux à l'entrée des lieux** : pas refaits, le jeu en dessine déjà 94 au même style (`panneaux` dans ile27.js).
7. **VERTIGE n'a aucun passage piéton peint** : pas de panneau de passage là-bas. Dès qu'ils sont peints en `sol_bordure`, `pose.py` les signale tout seul.
8. **Pas essayés** : CENT-MARCHES, GARE-MINUIT, COUP-FRANC, GRAND-FRISSON (en travaux, leurs copies posées avaient disparu). Les règles sont écrites ; lire la ligne de chacun dans la sortie de `pose.py`. Un lieu absent est passé sans erreur.
9. **Au-dessus de 16 pour 100 m** : voir `compte.txt` ; la cause est surtout les 48 lanternes déjà posées par VERTIGE.
10. **Parcmètres** : devant les voitures garées ; `routes/places.json` n'est pas encore lu. Cônes et barrières : non posés.
11. **Pied caché** de 32 cm sous les poteaux : flotte.py lit le terrain nu, plus bas que le trottoir au bord des rues.
12. Après la dernière photo : terrasses rapprochées de la place, vélos de BONNE-AFFAIRE sortis du pré, 2e colonne. Vérifié par le calcul, pas revu à l'œil.
