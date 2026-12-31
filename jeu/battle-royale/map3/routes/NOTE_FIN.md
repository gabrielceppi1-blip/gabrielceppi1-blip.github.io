# ROUTES (29 dec.) : fini, vu a la visionneuse, PAS dans le jeu
1. Poser : `python3 pose_code.py <dossier jeu>` puis `python3 pose.py <pret>` APRES tous les lieux et TRANSPORT. Relancables (meme resultat au 2e passage). `pose_code.py` s'arrete sans rien ecrire si ile27.js a change.
2. Matiere : `donnees/bitume30.js` (`bitume30` remplace `goudron`, `marques30` = nids-de-poule, peinture, pneus). Images refaites par `donnees/images_rt.py` ; il lui faut les 2 photos ambientCG dans `src/acg/x_NOM` (effacees, 1K-JPG).
3. `pose.py` lit les voies et les voitures DU MOMENT : axes, carrefours, cases. Il bombe les rues des lieux de 3,5 cm (image seulement : terrain et marche inchanges) et note le trottoir dans la 2e valeur de `bord` (1 = caniveau, 0,8 = bord libre).
4. `places.json` : centre, angle (vers le trottoir), long, large, usage, voiture, parcmetre [x,y]. Il change si un lieu change : relancer pose.py AVANT le mobilier. `PLACES=fichier` pour l'ecrire ailleurs.
5. 5 images neuves dans pret (sol_bitume_*, rt_marques_*, 2,4 Mo) : verifier qu'elles partent avec l'envoi.
6. Reste : ecole sans case ni place handicape (ses 3 vehicules ne sont pas sur du bitume), peu de passages pietons, bords en dents aux carrefours de campagne (deja la avant), une seule rangee libre en ville (rues trop etroites).
7. gare30, fete29, stade29 : pas essayes, leurs copies n'existaient pas ; rue29 : oui.
