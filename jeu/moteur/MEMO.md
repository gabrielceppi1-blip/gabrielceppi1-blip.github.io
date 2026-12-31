# MOTEUR
`jeu.js` : le cœur (boucle, joueur, armes, sons, touches). three.js 0.170. Chargement : `charge_liste.js`, `presse.js` (images préparées pour la carte graphique), `reserve.js`. Mémoire et carte graphique : `carte3d.js`, `econome.js`, `economie.js`, `secours.js`. Collisions : `solide.js`, `collision_formes.js`.
## À savoir
- Les noms de fichiers sont uniques dans tout le jeu ; un import s'écrit `./nom.js` quel que soit le dossier.
- `m2.js` = ce programme. La page choisit `m2.js` aux adresses `#m2` et `#g2`, sinon l'ancien `jeu.js` (V2.6).
- `window.M2_OUVERTE` ouvre Montambre 2 au choix à tout le monde (`publier.py --normal`).
- Deux défauts de la V2.6 sont corrigés ici seulement : boucle sans fin de `sight` (temps négatif) et dessin de la LG6.
- Fluidité (F8, F9 : compteur) : dans `en-attente/`.
## Reste
Environ 3 700 objets recalculés à chaque image dont 2 600 cachés (12 % du travail ; risqué : les tirs se calculent sur les os).
**Mémoire (30 déc.)** : `reserve.js` rend les formes d'un paquet 15 s après la dernière lecture. Ne marchait plus depuis la nouvelle map (liste `CZ_PLIES` créée avant l'arrivée des fichiers, et noms `m2p_*` absents de la règle du chargeur, réécrite par `publier.py`). Mesuré : 599 → 249 Mo de formes ouvertes en jeu. Reste ouvert exprès : `m2p_objets` (196 Mo, lu sans arrêt ; à couper en morceaux pour le téléphone). Mesurer : étape `memoire` (LIEUX=, DOSSIER=) puis `outils/memoire.py`.
