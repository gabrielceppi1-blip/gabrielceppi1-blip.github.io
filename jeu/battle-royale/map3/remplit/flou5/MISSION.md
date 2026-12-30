# FLOU 5 : plus rien de flou quand on s'approche, et cinq petits défauts connus
Ses mots : « des belles images 3D », « textures ; finition ». Règles communes : `../SOIR.md`, `../JOUR.md`. Lire `../dessin4/MEMO.md` et `RAPPORT.md` (l'équipe d'avant : mesure, méthode, pièges).
## 1. Les ~200 pièces encore floues (15 à 55 points par mètre)
Cabanons, station, camions, phare, cuves, conteneur bleu de TÔLE-FROIDE, éolienne, péniche… Liste et mesure : `../dessin4/mesure.sh`, `choix.py`.
Deux voies, au choix ou ensemble, la plus petite qui règle le plus :
- **un grain fin commun** ajouté par le programme sur les matières trop peu fines, visible seulement de près (moins de 8 m), en se servant d'une image déjà chargée (`usure_a.webp`, `usure_b.webp` ou un grain de sol) : regarder d'abord comment `K.skin` / `skin` (`battle-royale/code/monde.js`) et `graphismes/code/` fabriquent les matières, s'il existe déjà un tel grain, et ce que ça coûte en programmes (pas plus de 3 nouveaux programmes de carte graphique, aucun sampler au-delà de 16) ;
- **de vraies tôles / bois / béton répétés** à la place d'une image étirée, comme pour le cargo (`uv.py`, `uv.json`), quand la pièce est unie.
Les couleurs et les inscriptions restent. Rien de violet, sombre, néon.
## 2. Petits défauts
- GRAND-FRISSON : fine fente claire dans la toile du chapiteau aux gradins ; pots de fleurs posés sur les gradins, à enlever.
- BRAISE-NOIRE : une lanterne accrochée devant la porte coulissante ouverte de la halle, à déplacer sur le mur.
- Quatre éviers les uns sur les autres vers (90, 181).
- Tout ce que tu vois de laid en passant dans ces lieux.
## Règles
`final/etat` en LECTURE SEULE (copie en liens dans `flou5/essai/`). Rendre UNE commande `flou5/pose_flou.sh <pret> <data>`, relançable, à brancher juste après `dessin4/pose_dessin.sh`, moins d'une minute, et la liste des fichiers du dépôt changés (`graphismes/code/*`, `battle-royale/code/monde.js` seulement ; `node --check` ; aucun commit). Aucun essai dans le navigateur sans l'accord du chef : images de contrôle avec l'outil de rendu de `../dessin4/vue4.py`. Un seul calcul lourd à la fois (`calcul.lock`). Contexte : 200 000 au plus, puis mémo et arrêt. Rendre avant 15 h 45 (Paris), même incomplet : ce qui est sûr d'abord.
Fin : `MEMO.md` (10 lignes), `RAPPORT.md` (tableau avant / après) et un compte rendu de 10 lignes.
