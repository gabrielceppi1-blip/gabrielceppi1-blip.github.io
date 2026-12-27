# EN ATTENTE : travail du 27 décembre au soir, fini par morceaux, PAS prouvé ensemble
`code/` = les fichiers qui changent (22 modifiés, 3 nouveaux). `construire.sh --attente` les pose par-dessus sans toucher aux dossiers. **Le jeu en ligne ne les contient pas.**
| Morceau | État | Fichiers |
|---|---|---|
| **Fluidité de l'île** : saccades, chargement, réglage qui s'adapte seul, compteur F8 et F9 | essayé seul : 0 erreur | clarte, ile_m2, ile27, terrain27, presse, rendu, foule, lots, economie, coffres, conduite2, m2j_tyro, m2, jeu |
| **Intérieurs** : 55 bâtiments meublés, château, stade, sapins | essayé seul : 0 erreur ; ses modèles sont dans `fichiers/atelier/S/v27/v27/dedans/` | dedans27, garnir27, meubles27 (nouveaux), nature, industrie, monde, ile_m2 |
| **Multi** : murs jamais noirs, dalles de La Fonderie, grande ombre par morceaux | jamais prouvé | g2, lieux_g2, matieres_g2, lots, horloge, murs |
`horloge.js` réunit deux versions à la main (multi + île) : à regarder en premier si une ombre est fausse.
## Première tâche conseillée (une équipe, une soirée)
1. `construire.sh --attente`, puis essais `menu`, `partie` (MAPS=moulin,fonderie, HASH=#g2), `br59` (#m2) : 0 erreur attendue. **Sans** les intérieurs, il suffit de ne pas publier leurs modèles.
2. Si tout passe : copier `code/*.js` dans leurs dossiers, `index.py`, `publier.py`, mettre en ligne aux adresses cachées, puis vider ce dossier.
3. Ensuite seulement les modèles meublés : « Atelier de l'île » dans `../outils/MEMO.md` (les murs et les coffres sont à remesurer ; ajoute environ 12 Mo au plus).
