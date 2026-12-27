# EN ATTENTE : travail du 27 décembre au soir, PAS encore en ligne
Deux lots séparés. `construire.sh --attente` pose le lot 1 par-dessus sans toucher aux dossiers ; `--attente --interieurs` pose les deux.
| Lot | Contenu | État |
|---|---|---|
| **1. `code/`** (20 fichiers) | Fluidité de l'île (saccades, chargement, réglage qui s'adapte seul, compteur F8 et F9) ; multi (murs jamais noirs, dalles de La Fonderie, grande ombre par morceaux) | fluidité essayée seule, 0 erreur ; ensemble : Le Moulin et La Fonderie joués jusqu’au bout par des bots, 0 erreur (28 déc.) ; île et images pas encore essayées |
| **2. `interieurs/`** | 55 bâtiments meublés, château, stade, sapins | essayé seul, 0 erreur. **Ne marche qu'avec ses photos et modèles** (`fichiers/atelier/S/v27/v27/dedans/`) : sans eux, « Error: fichier dd_plancher.webp » |
`horloge.js` réunit deux versions à la main (multi et île) : à regarder en premier si une ombre est fausse.
## Première tâche conseillée (une seule équipe)
1. Lot 1 : `construire.sh --attente`, essais `partie` (`HASH=#g2 MAPS=cite,ruines,quai7 VIDE=1`) et `br59` (`HASH=#m2 VIDE=1`), quelques images des ombres. 0 erreur : copier `code/*.js` dans leurs dossiers, `index.py`, `publier.py`, mettre en ligne aux adresses cachées, vider `code/`.
2. Lot 2 ensuite : « Atelier de l'île » dans `../outils/MEMO.md` (murs, portes et coffres à remesurer ; environ 12 Mo de plus, le site a 986 Mo sur 1000 : faire de la place avant).
