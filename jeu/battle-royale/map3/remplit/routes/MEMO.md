# ROUTES : mémo de reprise (29 déc., 22 h 50)
1. **Fait** : `pose_routes.py` (def pose(X)), 1139 objets, 86 lampadaires, détail dans `compte.json`, dessin `carte.jpg` (`carte.py`). Commande : `bash essai.sh` depuis ce dossier (repart de `base/`, copie propre de la map).
2. **Partage** : PAS de stations ni les vides 9, 10, 12, 13, 15, 18, 20 (équipe scenes) ; montagnes et forêt exclues aussi (`AUTRES` dans le code).
3. **Sens vérifié dans les tables et sur la map** : l'avant des modèles mo_, ca_, gu_ regarde -y (tour = angle vers la route + 90). Bras de `mo_potence` = -x (angle + 180). Voitures : nez jamais vérifié.
4. **Fils électriques** : liste `fils` de m2_placements.json = [[a,b,k]], a=[x,y,z,tour], dessinés par le jeu à z+5,75 (monde.js) ; pour `mo_poteau`, z = pied + 0,45. Jamais vus dans le jeu.
5. `mo_dir_NN` : flèches dans `mobilier/donnees/poteaux.json` (L=[lieu,(km/100)-1,angle]) ; le code ne garde qu'un poteau dont les flèches tombent juste au nouvel endroit.
6. `ok()` refuse : objet, route + 0,8 m, eau, point de bot, lieu, pente. `strict` = pas non plus sur un lien de bot. Les liens encore touchés sont comptés dans la sortie : à recalculer ou couper.
7. `scenes_routes.py` : 25 scènes et 11 abris ; `verif_scenes.py` dit ce qui se touche. Une scène jamais à moins de 365 m d'elle-même.
8. **Pas prouvé** : rien vu dans le jeu, `carte.jpg` pas regardée, `flotte.py` pas lancé, vitesse pas mesurée.
9. **Pièges** : `arbre_*` absents de dims.json (X.scene les refuse) ; pas de moto dans les modèles ; ne jamais laisser un int64 dans les listes (json casse) ; un seul calcul à la fois (`calcul.lock`).
10. **Prochaine commande** : `bash essai.sh`, puis regarder `carte.jpg`, puis `flotte.py` sur `essai/pret`.
