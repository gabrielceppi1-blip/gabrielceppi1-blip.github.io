# vue3 (vue à la troisième personne) : reprise
Début : 14:49 UTC le 23/12. À rendre au plus tard à 16:39 UTC. **PRÊT À ASSEMBLER** (neuf/vue3.js + crochets.py + credits.txt ; rien dans f/).
## Comment c'est fait
- neuf/vue3.js (objet `V3`, aussi `cz.V3`) : corps = corps des matchs (perso.js, 1er niveau) monté sur un vrai squelette ; mouvements lus dans anim.bin ; jambes, buste, bras calculés à chaque image ; les bras suivent les gants invisibles de la 1re personne (GUNS.G) : recharges, plaques, bandage, grenade viennent de là. `hands` passe de `lens` à `epaule` en 3e personne, et revient exactement en place.
- V3.oeil(dt) = caméra ; V3.corps(dt,now) = corps ; V3.vise(1/0) = tirs partis du joueur vers le point sous la croix ; V3.matieres(L) = préparé derrière l'écran de chargement.
- Touches : H (vue), J (épaule) ; manette : Select appuyé longtemps, clic stick gauche en visant ; réglages Options > Jeu.
## Vu marcher
- Mini banc sans le jeu : `node banc/b.cjs banc/a1.json vues/b1.jpg` (a1 à a15 : toutes les poses, armes, dos, morts, transitions), `node banc/b.cjs glisse .014` (pieds), `node banc/b.cjs js "sauts()"` (à-coups).
- Vrai jeu, page aveugle : essais/t1, tirs, cam, lun, touche, temps, temps2, soin ; robots essais/rob.sh (solo, mme, rd, survie) : 0 erreur.
- Avec les morceaux des autres : outils/ensemble.sh puis essais/ens.js (nage, plongée, quad, viser et tirer) : 0 erreur.
- Vraies photos (vrai Chrome, outils/atelier6.cjs, essais/voir4.sh) : vues/p1.jpg, p2.jpg, hud.jpg ; options : vues/opt1.jpg, opt2.jpg.
- Vraies photos du jeu assemblé (essais/voir7.sh) : vues/p3.jpg (chute, voile, tyrolienne, nage, sous l'eau, mort), z1.jpg (zombies), z2.jpg (croix rouge d'obstacle). Coût mesuré au même endroit : 514 dessins / 450 000 triangles en 1re personne, 512 / 477 000 en 3e.
## Pas vu
- vraie manette, vraie carte graphique, partie à deux en 3e personne, corde et échelles sur l'île, point blanc du Hardcore, chien qui plaque au sol (prévu : retour à la 1re personne), films de fin avec la 3e personne allumée (prévu : le corps s'efface).
## Rendu à 16:26 UTC. Ateliers fermés.
