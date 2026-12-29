# BOIS-DEBOUT, la scierie : NOTE DE FIN (29 déc.)
1. BÂTI : 4 bâtiments, tous faits par nous. Halle de sciage 36 x 16 m (5 travées ouvertes au sud, lanterneau, pignon d'atelier avec balcon, étage, passerelle, 3 escaliers) ; maison du patron (galerie, balcon, cheminée, étage, meublée) ; hangar de séchage à claire-voie ; bureau d'entrée avec enseigne BOIS-DEBOUT.
2. AUTOUR : cour de terre claire avec traces de roues, 3 tas de troncs, piles de planches en lignes, 1 camion, 1 voiture, 1 chariot élévateur, 2 piles de pierre à l'entrée. Scie, chariot et rails faits par nous. 50 objets et 11 arbres.
3. VU dans la visionneuse : planche.jpg et essai/v34.jpg (ciel, cour, entrée, maison, dos de la halle, balcon, intérieurs, modèles de moyenne distance).
4. CONTRÔLE hors jeu, sur une copie de la map nue : on marche dans les 4 bâtiments, à l'étage de la halle et de la maison ; 426 points de bots en un seul groupe ; flotte.py : aucune ligne à nous. Pose lancée 2 fois : résultat écrit en dernière ligne.
5. PAS PROUVÉ : rien en jeu. Raccord du chemin avec la vraie route, talus autour, arbres, herbe, coffres, fluidité : jamais vus (la visionneuse n'a ni terrain ni arbres).
6. HAUTEUR : z local 0 = 49,50 (0,9 m au-dessus du z du plan) ; la route passe au nord, v = 34,5 ; le chemin descend de 0,42 m vers elle.
7. RESTE LAID : dos de la halle long et sage côté route ; murs blancs très clairs au rez-de-chaussée de la maison et au bureau ; étages peu meublés ; la cour paraît grande et claire vue de loin.
8. IMAGES non copiées par pose.py, absentes de nos dossiers (ind_peint, ind_toile, kit_ardoise) : elles doivent déjà être au jeu, comme pour l'école.
9. POIDS : environ 32 000 triangles de près pour les 4 bâtiments et le sol, 13 000 au milieu, 1 700 de loin.
10. REFAIRE (donnees/) : `bash py.sh images_bd.py` a besoin des photos Poly Haven, effacées pour la place (noms dans CREDITS_AJOUT.txt, à remettre dans essai/ph/) ; `bash py.sh bat_bd.py [halle maison sechoir bureau sol kit herbe]` ; `bash tout_bd.sh` (copie, bots, 2 poses, contrôle ; effacer ensuite essai/etat) ; `python3 vue_bd.py NOM "vues"`.
11. FICHIERS : plan_bd.py (places), lieu_bd.py (terrain), bat_bd.py (modèles), verifie_bd.py (bots, coffres), pose.py. prep.py a servi une fois : ne pas le relancer. marche_bd.py n'a pas été adapté.
12. POSER : pose_lieux.py prend les lieux en arguments : y mettre « scierie » avant « transport », ET ajouter « scierie » aux noms lancés avec le python de Blender (ligne 14, PYB if e in(…)). Plan changé = relancer verifie_bd.py avant.
13. DEUX POSES : sommes identiques sur les 6 fichiers comparés (carte, jeu, loin, paquets, sol, formes de loin).
