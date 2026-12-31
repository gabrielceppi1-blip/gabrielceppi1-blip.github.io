# VENT-DEBOUT, aérodrome : NOTE DE FIN (29 déc., 2e morceau : ce qui habite le lieu, et la pose)
1. VU dans la visionneuse (planche.jpg, 10 vues ; essai/dedans.jpg, 12 vues) : 8 bâtiments, piste, parking, 31 objets, clôture, portail.
2. Traînées noires parties. La cause : `claire` (bat29.py) renforçait l'ombre au lieu de la plafonner. Ordre des couches : humidité, coulures, ombre (1 = noir), teinte.
3. Vrais modèles : Nord 262 où l'on monte (escalier, porte, allée, sièges), biplan Stampe, Dragon Rapide dans le grand hangar, 2 petits avions, hélico Alouette, camion de pompiers, citerne, chariots à bagages, tracteur. Auteurs : donnees/CREDITS_AJOUT.txt.
4. Écartés : Junkers 52 (sorti d'un autre jeu), Il-14, An-26 et C-160 (déposés par quelqu'un qui n'est pas l'auteur).
5. À nous : clôture, portail coulissant et barrière, 2 manches à air, escalier de l'avion.
6. Contrôle hors jeu : pose lancée 2 fois sur une copie de la map nue, même résultat ; flotte.py : aucune ligne à nous.
7. Bots : 729 points en un seul groupe, dans les 8 bâtiments, en haut de la tour et à l'étage de l'aérogare. L'avion est accessible (grille de 25 cm).
8. PAS PROUVÉ : rien en jeu. Marches, portes, chocs, fluidité, raccord avec les routes, herbe au bord du béton : à voir en vrai. Versions de milieu et de loin jamais regardées.
9. JAMAIS VU DEDANS : caserne des pompiers. Sens du shop (84 ; 40,5) non vérifié.
10. RESTE LAID : intérieurs presque vides (hangars 2 et 3, atelier, aéroclub, étage) ; tour de porte de l'avion mal fini ; tracteur simple ; bord d'herbe un peu en dents ; murs intérieurs gris tachés.
11. REFAIRE (donnees/) : bash py.sh bat29.py ; bash py.sh fab_vd.py ; bash tout29.sh (copie, bots, 2 poses, contrôle) ; python3 planche29.py ; python3 dedans29.py.
12. FICHIERS : plan29.py (places), plan_vd29.py, lieu29.py (terrain), verifie29.py (bots, coffres), pose.py, marques_vd.py (marques effacées), outils/table_vd.py (modèles). Les anciens sont dans essai/avant29.
13. POSER : ajouter « aerodrome » juste avant « transport » dans la liste de final/pose_lieux.py. Le plan change = relancer verifie29.py avant pose.py.
14. Terrain mis à plat à 23,10 m ; la rue de service descend de 36 cm vers la route de l'ouest.
