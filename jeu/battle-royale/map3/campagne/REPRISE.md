# LA CAMPAGNE HABITEE (29 dec.)
1. FAIT : 34 scenes (places.json, noms dans donnees/scenes.py), 3 affiches en ville (donnees/murs.json, a donner a l'equipe mobilier). Un seul paquet ca_kit, images ca_*.
2. POSER : « campagne » apres tous les lieux et avant « transport » dans final/pose_lieux.py (deja dans la liste PYB). A la main : bash donnees/py.sh donnees/pose.py <pret> <data>. Ne pas effacer donnees/avant_ca.npz entre deux poses sur les memes donnees.
3. PROUVE hors jeu, sur une copie : deux poses, memes sommes ; on entre a pied dans 13 endroits (essai/pose.log, controle.py), coffres atteints ; toutes les scenes reliees aux points de bots.
4. flotte.py : 37 endroits passes sur 44 ; noms encore signales : ca_affiche_duo_0, ca_affiche_duo_1, ca_affiche_duo_2, ca_affiche_duo_3, ca_affiche_duo_4, ca_affiche_duo_5, ca_affiche_duo_6, ca_affiche_duo_7, ca_affiche_mur_0, ca_affiche_mur_1, ca_affiche_mur_2, ca_barriere, ca_muret_3, ca_pont. Les affiches collees (ca_affiche_*) sont en l'air exprès, sur leur mur ou leur panneau.
5. PAS PROUVE : rien en jeu ; places calculees sur final/etat_lieux d'aujourd'hui (si des lieux ou des routes bougent : bash donnees/tout.sh).
6. PAS REVU en image apres la derniere retouche : pont ou puits, murs d'affiches, abribus (publicite effacee), panneau a vendre (floute), bois des poteaux. Les regarder dans scenes.jpg.
7. PIEGES : le petit cabanon n'a pas de plancher epais (sol a +3 cm) ; la cabane en rondins garde ses collisions fines (sinon la porte se bouche) ; objets dont le sol est aplani : donnees/nivelle.json.
8. REFAIRE : prend.py et arbustes.py (telecharger), fait.sh (modeles, images), tout.sh (places, murs, deux poses, marche), carte.py, planche_objets.py, vue_scenes.py.
