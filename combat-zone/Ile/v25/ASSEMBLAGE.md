# Assemblage de la V2.5 (tenu par R)
`python3 S/v25/assemble.py` refait tout, toujours dans le même ordre, quand une pièce change : code dans `S/v25/Final25/`, données dans `S/plus25/` (liens, plus21 jamais touché). Il dit ce qui ne tient plus et rend 1 s'il reste une faute.
Ordre des corrections : R rue et image, T2 sols, O magasins, D lieux, U industrie, W armes, P2 corps, V véhicules, puis `liaisons.json` (les lignes que deux équipes changent, écrites une fois pour les deux).
## Qui l'emporte
- **Stations, garage, aires de jeux** : D. Ce que D ôte, personne d'autre ne le remplace (3 places de M laissées).
- **Maisons** : M. **Usines, port, bases** : U. Pas de place voulue par les deux.
- **Boutiques de O** : 4 places hors de Clervallon, listées dans `boutiques.json` (Port-Méral 2, Riveverte, Blanchecombe).
- **Supermarché** : entrée sud-ouest de Clervallon (141, -30), sol mis à niveau dans notre copie des hauteurs (`supermarche_place.json`).
- **Églises** : celles de O, meublées. Les quatre neuves de M (eglise_val_01, eglise_val_02, chapelle_val_01, chapelle_val_02) prendront leur place toutes seules dès que leur paquet aura `garni` ou une couche `meuble`.
- `monde.js material()` : D et R. `perso.js bouts(…)` : P2 et V. Les deux sont réunies dans `liaisons.json` : si l'une de ces équipes change sa ligne, me le dire ici.
## À reprendre (00:28 UTC)
- **U** : `poste_route_ind` touche `maison_val_06` de M de 1,3 m vers (-187, -184). Le reculer de 2 m dans `ajouts.json`.
- **O ou M** : meubler les quatre églises neuves (cotes données par M dans v22/PRET.md).
## 01:10 UTC
- **Un seul endroit pour les peaux** : `v25/neuf/peaux25.js`. Plus personne n'accroche `material()` ; une équipe qui a une matière nouvelle l'ajoute là.
- **Relecture** (corr_relecture.json) appliquée en tout dernier. Sept lignes laissées, déjà réglées dans `liaisons.json` : lampadaires (`lampesLieux`), crépi (clé `surBrique`), couleurs en trois exemplaires, `AUTO_CLE`, `SIGNE`. Au relecteur : merci, tout le reste est pris tel quel.
- **Dans le vrai jeu, sans dessin** : vallée entière, 59 robots, 4 min, 2,7 ms par pas, aucune erreur ; 78 lieux et maisons sur 78 atteints par les robots (aires de jeux, garages, supermarché, boutiques, églises, Clervallon).
- Vieux Bourg : match complet 100 à 78, aucune erreur (trois fautes du 2.1 réparées : `corr_fautes.json`).
## 01:28 UTC
- **Clervallon est ouvert dans le vrai jeu assemblé** (place, église meublée de O, marché et terrasses de D, sols de T2) : `v22/rue/monts/vues/clerv8/`. 267 dessins et 0,58 M de triangles devant l'église.
- **Vieux Bourg** : ses dix maisons manquaient dans l'assemblage de 01:07 (vu par la relecture, merci). Réparé ; le script vérifie maintenant aussi les listes de toutes les petites cartes.
- **Mémoire des formes** : la copie des formes dans la page est rendue une fois sur la carte graphique (`liaisons.json`, ligne `shape`). Un seul crochet pour ce travail : la relecture a retiré le sien.
- **Véhicules** : le tout-terrain de (-211,67 ; 250,3) est posé sur le tablier du pont routier, comme en 2.1 (trois lampadaires à la même hauteur) : rien à bouger. `camion` : deux paquets portent ce nom, celui du film gagne ; les camions garés sont remplacés par ceux de V à la construction (vérification en jeu en cours).
- **U, à reprendre** : `poste_route_ind` touche `maison_val_06` de 1,3 m vers (-187, -184).
## 04:10 UTC (R2)
Suite et chiffres dans `S/v25/PASSAGE_R2.md`. Nouveaux dans l'ordre : X exécutions, S skins (pris dès que `pret/skins/` existe), `dernier.json` tout à la fin, `oter_assemblage.json` pour les places. Un verrou protège les pages qui se chargent.
