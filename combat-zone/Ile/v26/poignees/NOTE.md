# poignees : ce qui se fixe sur les armes (26 déc., 01:30 UTC)
À poser après `armes`. S = /tmp/claude-0/s/676820219990/scratchpad. 20 textes, chacun trouvé une fois dans Final26 et dans v25/Final25.
- `corr.json`, `neuf/montures.js` (places mesurées, vrai bout des canons, morceaux ramenés, chargeurs allongés).
- `data/plus_armes_montures.*` (rails et brides taillés sur chaque arme, poignée inclinée et bipied refaits), `data/plus_armes_loin26.*` (armes dans les mains des autres).
- `armes/data` et `armes/neuf/neuves_d.js` ont changé aussi (VSS, MG42, AKS-74U) : à reprendre avec.
- assemble26.py, ligne « demande » : ajouter 'poignees' à côté de 'armes', pour que ces deux paquets ne soient pas lus à la demande.
## Fini et prouvé
- Pièces posées sur l'arme en main (706 montages, 43 armes) : 217 volaient, 0 après. AK-47 : 9, puis 0 (poignées 9 mm sous le bois).
- Morceaux du modèle et chargeurs (244 états) : 42 détachés, 1 après (M249, petit chargeur, en boutique : 2 mm).
- Armes dans les mains des autres : 49 morceaux détachés de plus de 3 mm, 19 après, petits. Le canon du M4A1 et la crosse du M1014 sont revenus.
- Page aveugle : 859 réglages, 0 nombre faux, 0 erreur pendant l'essai ; AK-47, M4A1, M249 et deux Glock tirent et rechargent. Un 404 au chargement, déjà là avant.
- Sans page : 1926 montages et 23675 images de recharge, 0 faux, 0 pièce absente ; pareil sans les dix armes (1488 montages).
## Reste un défaut visible, vu mais PAS corrigé (il existait avant)
- Boutique, atelier et sol : la M249 n'a pas son couvercle, son viseur flotte d'environ 4 cm ; le M1014 y perd son porte-cartouches. Les pièces de ces endroits n'ont pas été comptées : les 217 / 0 ne valent que pour l'arme en main.
- Correction écrite ici, jamais essayée, dans `fais_corr.py`, ligne recharges.js : remplacer dans le texte neuf `coupe(){}` par `coupe(a){for(const k of a.autour??[])a.o.add(single(k))}`, puis `python3 fais_corr.py`.
## Pas prouvé
- Assemblage à blanc jamais lancé. Vraie page dessinée du jeu, boutique, atelier, téléphone, en ligne : pas vus.
## Planches regardées (vues/)
- `jeu.jpg` (AK-47 avec chaque poignée, visée, côté ; matières du jeu), `mains.jpg`, `laser.jpg`, `droite.jpg`, `gauche.jpg`, `autres.jpg`, `loin.jpg`, `loin2.jpg`, `boutique.jpg` (le défaut M249).
## Derniers essais
- `python3 $S/v26/assemble26.py essai=1 avec=poignees`
- après la correction : `cd $S/v26/poignees && node outils/monte.cjs marche.js && bash $S/v25/tour.sh 5 bash essai/lance.sh fin 'tout.js={}'`
