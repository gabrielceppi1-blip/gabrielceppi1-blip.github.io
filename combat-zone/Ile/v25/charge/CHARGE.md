# CHARGE : la grande map (Montambre) seulement quand on la demande. 25 déc., pour S/v25/Final25
## Coupe retenue : A
Au lancement : le menu, les petites cartes, l’escarmouche, les zombies. De la grande map il ne reste que des nombres (hauteurs, routes et places dans `placements.json`). Au premier clic sur une bataille royale (ou au chargement lancé par un ami) : fichiers, sol, maisons, routes, rues, villages, montagnes, chemins des combattants, échelles, véhicules posés. Gardée ensuite jusqu’à la fin de la page : jamais construite deux fois.
## Ce qui n’est qu’à elle
- Fichiers : 116 Mo entiers, 81 Mo à la première visite (petites images). Formes 70 Mo (155 fichiers, une maison = un fichier), images 44 Mo (8,7 petites), lumières 1,9.
- Des petites cartes et des zombies seulement : 107 Mo d’images (22,5 petites) : elles arrivent derrière, la partie n’attend que celles de sa carte.
- Images que personne ne porte plus : 7 Mo, sur demande.
## Ce que les petites cartes et les zombies lui empruntent
Matières communes (briques, bois, tôles, sols), meubles (`plus_dedans*`), véhicules, corps, armes, ciel, herbes, usure : lus au lancement comme avant.
## Ce que le code croyait déjà construit (relevé dans une vraie page : tous les appels aux murs avant « prête »)
Chemins des combattants (`ia.js`, `iles.js` sentiers), places des quads et véhicules (`jeu.js`, `quad.js`), échelles des quais (`nage.js`), battants des portes de toutes les maisons (`portes.js`), bacs et boîtes aux façades (`rue.js` accroche), formes pour les balles (`peaux()`, 430 Mo).
## Comment
- `monde.js` : `vallee()` fait tout ce qui était à la grande map ; `W.bati`, `W.amorce()` (fichiers seulement), `W.renonce()`, `W.suivi`, `besoin(inst)` (fichiers d’une carte), `arrive()` (les attend, avec les Mo). Une image dont le téléchargement a raté peut être redemandée.
- `jeu.js` : `trajet(null)` appelle `grande()` ; le délai « trop long » compte depuis le dernier progrès ; messages en français.
- `neuf/charge_liste.js` : choses qui ne sont jamais que posées sur une carte. Une chose absente de la liste est lue au lancement, comme avant. `charge_lots.json` : fichiers à remettre à plus tard. Les deux sont faits par `charge_outils/lots.py` ; à refaire si les cartes changent (une liste vieille ne casse rien : `build()` attend toujours ses fichiers).
- `lien25.charge.js` et `.py` : faits par `charge_outils/lien.py` à partir de `lien25.js` et `.py` du moment.
## Mesures (première visite, rien dessiné, petites images pour la carte logicielle, machine partagée : les secondes bougent beaucoup d’une page à l’autre)
| | avant | après |
|---|---|---|
| Mo avant le menu, ordinateur / téléphone | 104 / 64 | 104 / 64 |
| Mo avant la première petite carte | 387 / 274 | 289 / 188 (plus 1 à 6 pour sa carte) |
| Mo avant la première bataille royale | 387 / 274 | 369 / 266 |
| Du menu à « prête » | 80 et 101 s | 27 à 52 s |
| Travail de la page entre les deux | 63 et 81 s | 17 à 39 s |
| Clic bataille royale → échauffement, première fois | 3 s | 24 à 55 s |
| La même, les fois suivantes | | 1,5 s |
| Tampons, « prête » | 2 060 à 2 100 Mo | 810 à 1 020 Mo |
| Tampons, première petite carte | 1 850 Mo | 1 000 Mo |
| Tampons, bataille royale | 1 590 Mo | 1 470 à 1 590 Mo |
| Programmes / images sur la carte, « prête » | 491 / 2 019 | 280 / 1 203 |
| Formes envoyées à la carte, « prête » | 121 Mo | 26 Mo |
Mo des images sur la carte : pas mesurés, seulement leur nombre.
Qui ouvre le jeu pour la bataille royale n’y gagne presque rien en temps total : le travail est après le clic, plus derrière le menu.
## Même grande map
Relevé avant / après : 353 portes, 37 véhicules, 140 158 cases où l’on marche (mêmes), hauteur du sol et des toits à 5 041 points : pareil (les battants ouverts changent d’une partie à l’autre).
## Pièges
- Une erreur dans `grande()` ne se voit pas : l’échauffement part quand même, sans la préparation des programmes. Regarder les avertissements (`échauffement …`).
- `charge_outils/` : `tout.sh` refait tout dans `S/web/liencharge`, `run.sh` essaie une page (par `tour.sh`), étapes dans `etapes/`.
