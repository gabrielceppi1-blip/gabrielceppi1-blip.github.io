# L'île

Une seule page web à ouvrir : île d'environ 850 m, 60 joueurs (59 bots), mode Survie zombies, avion, parachute, pick-up, hélicoptères, grues, tyrolienne, 4 armes.
`ia.js` : bots ; `survie.js` : zombies ; `perso.js` et `personnages.py` : personnages ; `vie.js` : fumées, feux, mouettes.

Fabrication, dans l'ordre :
1. `terrain.py` : relief, rivière, lac, plages, routes (à partir de `../Plan/plan3.json`) ; `arbres.py` : arbres
2. `batiments.py` et `objets.py` : modèles 3D (Blender) ; `lumiere.py` : lumière dans les maisons
3. `train.py` : voie, passages à niveau, pont, train (formes décidées dans `voie.py`)
4. `placer.py` : place tout sur l'île, puis `retouches.py` écarte ce qui gêne (routes, voie, fils, murs, pentes) et ajuste le relief ; `controle.py` mesure les défauts restants
5. `ileweb.sh` : assemble `monde.js` (le monde), `jeu.js` (le jeu) et `page.html` en une page

La deuxième map, Montambre (choisie dans le menu, voir `iles.js`) : `plan_2.py` (dessin) ; `terrain_2.py nu`, puis `plan_2.py` encore (les maisons sur un sol connu) et `terrain_2.py` ; `objets_2.py` (barrage, viaduc, grues, voie : `formes_2.py`, `voie_2.py`) ; `placer_2.py` ; `horizon.py` (montagnes du fond, lues par `horizon.js`). Ses fichiers finissent par `_2`.

Si les murs d'une maison changent, relancer `lumiere.py` pour cette maison.
Les ressources téléchargées et la page finale (27 Mo) ne sont pas dans le dépôt.
