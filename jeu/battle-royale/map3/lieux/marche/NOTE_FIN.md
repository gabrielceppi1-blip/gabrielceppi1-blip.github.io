# BONNE-AFFAIRE, le marché couvert : NOTE DE FIN (29 déc.) : fini, prêt à poser
1. BÂTI : halle de 34 x 20 m (fer vert, brique, toit de tuiles, lanterneau vitré, 2 pignons vitrés avec horloge et nom, 4 entrées, galerie et 2 escaliers, 10 étals) ; café d'angle (tourelle, combles) ; boucherie-épicerie (marquise) ; place pavée, fontaine ronde, 4 bancs, 4 grilles d'arbre, 4 lampadaires, 2 camionnettes.
2. SENS : le soleil vient de l'ouest, donc la place et les façades regardent l'ouest (u négatif) ; la rue de livraison est au sud et rejoint la vraie route (v = -41). z = 0 local = 6,05 m.
3. UN SEUL SOL : pavé d'un morceau, coupé au pied des murs, planchers à la même hauteur (5 à 6 cm), murs qui descendent sous le sol.
4. MARCHE : 16 endroits sur 16 atteints, aussi avec marche de 0,25 m (`bash py.sh ../essai/strict.py ../essai/etat/pret`, après tout_ba.sh). Bots : 345 points, un seul groupe.
5. POSE : 2 fois sur une copie, 6 sommes identiques ; flotte.py 0 ligne à nous. Triangles : 90 600 de près, 29 300 au milieu, 4 100 de loin.
6. PIÈGE RÉGLÉ : pose.py doublait « fourgon » à la deuxième pose (nom absent de la liste des objets à ôter).
7. PAS PROUVÉ : rien essayé dans le jeu. Les 4 arbres (arbre_bouleau) ne se voient pas dans la visionneuse : seules les grilles sont vues. portes_libres.py répond « PORTES 0 » : il ne reconnaît pas nos portes. L'eau (la rivière, à environ 105 m au nord) n'a pas été touchée.
8. RESTE LAID : enseignes du café et de la boucherie peu lisibles de loin ; tuiles un peu roses au soleil ; café assez vide au milieu ; feuillage des fleurs en boules lisses ; étage du café fermé (fausses pièces).
9. POSER : « marche » avant « transport » dans les arguments de `final/pose_lieux.py` (déjà dans la liste PYB).
10. REFAIRE (donnees/) : `python3 images_ba.py` ; `bash py.sh terrain_ba.py` ; `bash py.sh bat_ba.py [halle cafe boucherie sol kit herbe]` ; `bash tout_ba.sh && bash py.sh controle_ba.py`, puis effacer essai/etat et donnees/avant_ba.npz ; `python3 vue_ba.py NOM "vues"`.
