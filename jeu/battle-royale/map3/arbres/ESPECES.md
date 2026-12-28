# ESPÈCES (arbres3.js) : noms à employer par l'équipe terrain
`inst: {nom: [[x, y, z, tour en degrés, taille, 0]…]}` comme avant, deux façons :
- **Garder les anciens noms** (ce que fait terrain3 ; c'est ce qui a été vu dans le jeu) : rien à changer, `remplace()` met les neufs aux mêmes places, 1 arbre sur 50 devient mort.
- **Écrire les nouveaux noms** : ils passent tels quels, taille exacte, aucun arbre mort ajouté. Vérifié par calcul seulement, pas dans le jeu.

| Nom neuf | Ce que c'est | Haut (m, taille 1) | Rayon du feuillage | Tronc (choc) | Taille conseillée | Anciens noms qui y mènent |
|---|---|---|---|---|---|---|
| sapin_e1 | sapin moyen, nu jusqu'à 2 m | 14,1 | 3,4 | 0,23 | 0,85 à 1,25 | sapin_n1 (62 %), sapin_n3, sapin_n2 (30 %) |
| sapin_e2 | grand sapin | 17,7 | 3,5 | 0,29 | 0,8 à 1,05 | sapin_n2 (70 %), sapin_n1 (38 %) |
| arbre_p1 | grand pin, tronc nu sur la moitié | 19,3 | 5,5 | 0,28 | 0,85 à 1,05 | sapin_pin (55 %), arbre_peuplier (30 %) |
| arbre_p2 | pin penché, plus bas | 16,2 | 5,1 | 0,25 | 0,9 à 1,2 | sapin_pin (45 %), arbre_bouleau (14 %) |
| arbre_r1 | grand feuillu rond | 13,0 | 5,2 | 0,31 | 0,8 à 1,05 | arbre_chene, arbre_hetre (72 %), arbre_erable (34 %) |
| arbre_r2 | petit feuillu rond | 10,9 | 4,6 | 0,25 | 0,85 à 1,2 | arbre_erable (66 %), arbre_hetre (28 %), arbre_bouleau (20 %) |
| arbre_b1 | bouleau | 13,3 | 4,1 | 0,16 | 0,85 à 1,15 | arbre_bouleau (66 %), arbre_peuplier (70 %) |
| arbre_m1 | arbre mort (rare) | 10,0 | 5,3 | 0,27 | 0,8 à 1,1 | 2 % de tous les arbres |
| buisson_f1 | buisson dense | 1,45 | 1,2 environ | aucun | 0,8 à 1,2 | buisson_0 (70 %), buisson_1 (45 %) |
| buisson_a1 | arbuste | 2,5 | 1,4 environ | aucun | 0,8 à 1,1 | buisson_3 (60 %), buisson_0 (30 %) |
| buisson_g1 | fougères | 0,95 | 1 environ | aucun | 0,8 à 1,2 | buisson_or (50 %), buisson_1 (35 %) |
| buisson_r1 | ronces basses | 0,95 | 1,4 environ | aucun | 0,8 à 1,2 | buisson_roux (60 %), buisson_or (30 %) |

`souche_1` et `rocher_0` à `rocher_3` : inchangés. Table complète : `ALIAS` dans arbres3.js.
- Conseils (pas des mesures) : 5,5 m entre deux sapins, 8 m dès qu'il y a un feuillu ou un pin ; mur ou toit : rayon du feuillage + 0,5 m ; bouquets sapins (e2, e1), pins (p1, p2, un e1), feuillus (r1, r2, un b1), bord de l'eau (b1, r2).
- Roux : 4 % des feuillus et bouleaux, tirés tout seuls. Rien à semer.
- Racines : elles descendent à 0,55 m, les 10 à 45 cm d'enfoncement actuels conviennent.
