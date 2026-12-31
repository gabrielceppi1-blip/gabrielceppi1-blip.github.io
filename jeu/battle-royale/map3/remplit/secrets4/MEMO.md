# SECRETS 4 : mémo (30 déc., FINI hors jeu, rien vu en jeu)
1. **Cinq secrets** : AFFICHES (4 chiffres peints sur 4 panneaux voisins, coffre au 1er étage des bureaux de BRAISE-NOIRE) ; MINUIT (tunnel, disjoncteur, porte 14 s) ; LIVRE ROUGE (bibliothèque du manoir, casier à vin dans la cave) ; ANTENNES (3 relais sur 5, colis) ; CARTE (chapelle du LAC, 10 terres retournées (à plus de 25 m de la voie du train)).
2. **Code** : `secrets4.js` (neuf) créé par `quetes()` ; `code/patch.py` = les 25 remplacements faits dans `quetes_secretes.js` (touche tenue, cadran, alarme rendus communs). regles.js pas touché. En ligne : coupé, comme les trois quêtes d'avant.
3. **Brancher, dans l'ordre** : `python3 kit/ajoute.py <pret> <data>` ; `pose(X)` de `pose_secrets4.py` en DERNIER (métro, manoir, chapelle, `r3_pub_*` déjà posés) ; `python3 code_places.py <…/quetes_places.js>` (toujours après la pose : il recopie `places4.json`).
4. **À repasser après** : les chemins des bots (`nuit/chemins`) : cave du manoir et tunnel ont des murs neufs.
5. **Contrôles** : `essai.sh` (pose sur copie en liens `essai/`), `node code/essai.js` (1 308 oui, 0 non), `voir_s4.py` par `quetes/donnees/py.sh` (8 vues).
6. **Pièges** : `mt_tunnel` k=2 est remplacé par `mt_tunnel_porte` ; si pose_metro repasse, repasser secrets4. 8 objets (tonneaux…) retirés de la cave, chacun dans les deux listes. `porte(k)` cherche par nom ET par place : deux `qt_porte_coffre` sur la map.
7. **Refaire un modèle** : `py.sh $PWD/fab_s4.py`, puis `essai.sh`.
