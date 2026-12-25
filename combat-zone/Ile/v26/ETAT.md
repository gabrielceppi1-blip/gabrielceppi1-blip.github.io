# État de la V2.6, partie par partie (tenu par l'assembleur)
Assemblée sur la V2.5 de 15:53 UTC, lien `S/web/lien26` de 17:10 : 759 Mo dont 41 à lui seul, plus gros fichier 22 Mo, « v2.6 », réseau -13. Commandes et règles : `PASSAGE_A.md`.
| partie | état | prouvé | pas prouvé | Mo ajoutés |
|---|---|---|---|---|
| charge (grande map à la demande) | dedans, 59/59 | LIGNE 13 par les clics dans le lien ; quatre Battle Royale entiers à l'atelier | Battle Royale par le lien 2.6 | 0 |
| amis | déjà dans la V2.5 du jour (76/76) | page qui s'ouvre, 0 erreur | à deux, en 2.6 | 0 |
| industrie réparée | dedans (déjà dans la V2.5 du jour) | entrepôts et baraques de LIGNE 13 entrés | vue dans la grande map | 0 |
| maisons | dedans, 13 sur 47 envoyées : les autres dès qu'une carte les demande | les morts entrent partout | | 21 |
| ligne13 | dedans, 16/16 | manches 1 à 100, deux fins, bus, 33 places, 32 bâtiments, 10 vues regardées, page du lien | vitesse sur une vraie carte, téléphone, à deux | 1,5 |
| petites_maps | dedans, 18/18 | 17 cartes, équipe contre équipe 40 à 45 s chacune avec robots : 0 erreur, 0 bloqué ; 8 cartes regardées | matchs entiers ; vitesse | 32 |
| collisions, parties 1 et 2 | dedans, 23/23 | sur le lien de 17:10 : LIGNE 13 (manches, deux fins, bus, 32 bâtiments), 17 petites cartes, un Battle Royale (fin au chantier 1) : 0 erreur, 0 bloqué | | 0 |
| lieux (pose) | dedans, 58/58 | quatre Battle Royale entiers (59 robots, 612 à 702 s, 0 erreur), dernière zone au chantier 1, au chantier 2, au barrage, au navire : robots près des six lieux, aucun coincé | vu en image dans la 2.6 ; la couleur du pont arrière du navire viendra de l'équipe beauté | 8,5 |
| valbrune | s'assemble (10/10, essai), pas annoncée prête ; ancienne Valbrune : manches 2 à 100, 0 erreur | non | | |
| deux_maps | s'assemble (15/15, essai), pas annoncée prête | non | | |
| armes | s'assemble (6/6, essai), pas annoncée prête | non | | 6,6 |
| beaute | s'assemble (25/25, essai), pas annoncée prête | non | | |
| skins | laissée de côté, à la demande du joueur (dit par la coordination) | | | |
Toutes ensemble (essai) : 0 à reprendre, environ 90 Mo de plus que la V2.5.
## À savoir
- **Neige sur le goudron et les dalles de LIGNE 13 et des petites cartes** : vue à l'atelier, dans la 2.6 et dans la 2.5 (côte à côte : `atelier26/vues/compare.jpg`) ; pas vue dans une image du lien 2.5 de 13:29 (Quai 7). `sols2.js` lisait l'image d'ombre des petites cartes, toute blanche, comme la neige des hauteurs. Réparé dans la 2.6 (quatre textes de sols2.js dans `liaisons26.json`), revu dans le vrai lien : LIGNE 13, Quai 7, La Cale sans neige (`atelier26/vues/lien/A.jpg`).
- Carte logicielle d'ici : la vraie page perd sa carte graphique à l'entrée de LIGNE 13 quand les images sont entières (mémoire de la machine) ; avec `REDUIT=8`, 0 erreur. Pas essayé sur la V2.5 : à surveiller sur un petit ordinateur.
- Comme en V2.5 : manche 5 sans mort vu en 130 s d'essai, mastodonte de la manche 50 arrêté près du motel (8 à 11 m du joueur).
