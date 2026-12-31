# VERTIGE (centre-ville), copie rue29 : UN SEUL SOL (29 déc.). Pas en ligne, pas essayé dans le jeu. (Ancienne note : S/equipes/rue/NOTE_FIN.md)
1. CONSTAT : les 24 bâtiments n'apportaient déjà plus de trottoir (dessous.py : seulement les premières marches) ; le défaut venait du sol de la ville. Aucun bâtiment n'a été refait, façades intactes.
2. FAIT : rue, trottoir, place et pelouses partagent toute la ville (un_sol.py), une bordure le long des rues, une basse autour des pelouses et au bord du pré ; bords d'herbe nets ; quatre arbres de la place dans un rond de terre bordé ; camion de glaces remis sur la chaussée ; rue du marché décalée de 2 m (elle mordait l'angle).
3. HAUTEURS : sol à 5 cm sous les seuils (plancher à +0,13), plat sur 2,2 m, sauf vers la route du tour. Réglées à la main dans plan_vt.py (ZFIX) ; SERRE, RUES au même endroit.
4. CHIFFRES : trous 0, recouvrement 0 ; seuil-sol 0,18 m au pire à 2 m d'un mur (marché, parking, r4, m1) ; pente médiane 2 %, 77 m² au-dessus de 33 % ; sol libre d'un seul tenant ; 1193 points de bots, un groupe ; 60 places de coffres ; deux poses identiques.
5. CORRIGÉ dans pose.py : une seconde pose doublait les voitures et les meubles.
6. MODIFIER : lieu_vt.py se refait par patch_lieu.py (depuis lieu_vt.py.rue), jamais à la main.
7. REFAIRE : `cd donnees && bash ../../place.sh bash suite29.sh`, puis `bash vues.sh ../essai/x.jpg` (12 vues) ou `vues2.sh` (8 vues).
8. POSER : dans final/pose_lieux.py, DOS : 'vertige':'rue' -> 'vertige':'rue29' ; dans final/enligne29.sh, le `rm -f …/rue/donnees/avant_vt.npz` -> rue29. Seul : `cd donnees && rm -f avant_vt.npz && bash py.sh pose.py <pret> <data>`.
9. RESTE : talus raide à la sortie est du parking (41 %) et rue du marché vers le sud (jusqu'à 51 % par endroits) ; beaucoup de dalle nue derrière les maisons de l'est ; voir dans le jeu.
10. OBJETS QUI FLOTTENT : réglé par le chef (ET1 = hauteur du plan : loft 4,2, hôtel 4,0) ; hôtel contrôlé par flotte.py ; loft redescendu de 0,2 m, à recontrôler à la prochaine pose entière.
