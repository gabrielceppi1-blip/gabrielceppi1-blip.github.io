# L'île

Une seule page web à ouvrir : île d'environ 400 m, avion, parachute, pick-up, hélicoptères, grues, tyrolienne, 4 armes.
Pas encore dedans : règles du Battle Royale, autres joueurs, bots.

Fabrication, dans l'ordre :
1. `terrain.py` : relief, rivière, lac, plages, routes (à partir de `../Plan/plan.json`) ; `arbres.py` : arbres
2. `batiments.py` et `objets.py` : modèles 3D (Blender) ; `lumiere.py` : lumière dans les maisons
3. `placer.py` : place tout sur l'île
4. `ileweb.sh` : assemble `monde.js` (le monde), `jeu.js` (le jeu) et `page.html` en une page

Si les murs d'une maison changent, relancer `lumiere.py` pour cette maison.
Les ressources téléchargées et la page finale (27 Mo) ne sont pas dans le dépôt.
