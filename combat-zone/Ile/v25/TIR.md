# Le tir, les coups, les déplacements (V2.6 du ressenti)

Références : vidéos du joueur, regardées comme mesure du ressenti seulement. Celles d'escarmouche ne restent qu'en une image par seconde (v192/ref) : la taille des choses et ce qui répond à un tir s'y lisent, pas le millième de seconde. Rien n'en est repris (ni image, ni son, ni signe, ni texte, ni mouvement).

## Ce qui était faible (lu dans le code et calculé)
1. Clic → flamme, son, recul : la même image (bon). Mais la flamme restait allumée figée 45 ms (automatique), 80 ms (pompe) et 135 ms (sniper) : une étoile collée, qui s'éteignait d'un coup.
2. Recul de l'arme : un seul chiffre qui redescend en ligne droite, le même pour toutes les armes automatiques (2,4 cm, 1°), aucun rebond, aucun roulis. L'arme glissait, elle ne tapait pas.
3. Caméra : la visée monte (bien) ; rien d'autre ne répond au coup.
4. Croix de touche : un « + » de texte tourné, 40 px, blanc / jaune / rouge, 0,25 s, sans mouvement ; aucune différence pour une plaque ni une plaque qui casse.
5. Son de touche : une note de cloche de 0,5 s, la même pour tout, écrasée par le limiteur que le tir venait de pousser.
6. L’ennemi penchait de 0,05 rad vers 140 ms (balle de fusil) : on ne voyait pas la balle arriver. Chute : la même poussée pour un pistolet et un sniper.
7. Élimination : trois choses à la fois (« ÉLIMINÉ · nom » en haut, « +100 » au milieu, une note), et ce « +100 » n'était pas l'XP gagnée (60).
8. Snipers : le geste de la culasse existait déjà, mais lunette tenue l'arme est cachée : on ne voyait jamais rien, un écran fixe pendant 0,9 à 1,5 s. Douille à 0,62 s pour tous, donc presque au coup suivant sur la Ballista (0,88 s).
9. Tourner la vue, partir, s'arrêter, retomber : l'arme était vissée à l'écran.
10. Viser : un quart du chemin fait dès la première image (à-coup), et l'arrivée ne finissait jamais tout à fait ; la lunette apparaissait d'un coup.

## Ce qui change
- Arme : neuf familles (fusil, pistolet-mitrailleur, mitrailleuse, pistolet, gros calibre, pompe, précision automatique, verrou, lance-grenades). Moitié du recul dans l'image du tir, pic entre 16 et 50 ms, retour par ressort. En rafale l'arme se cale dans l'épaule. En visant elle tourne autour du viseur : le point rouge reste sur la cible (moins de 0,15° au pire, moins de 0,02° au coup suivant, 0,05° pour le Minigun).
- Caméra : un peu de roulis et d'ouverture, jamais de déplacement du centre : la visée n'est pas dérangée. « Tremblement de l'écran » la règle, zéro l'éteint ; mouvements réduits du système respectés.
- Flamme : 34 à 60 ms, différente à chaque tir, elle meurt au lieu de s'éteindre. Fumée fine. Traceur plus épais pour les fusils longs.
- Son : sous l'enregistrement, un coup grave et un claquement par famille ; la fin de rafale et les gros calibres ont un écho (plus court sous un toit). Calculés une fois pendant le chargement.
- Marque : quatre lames, à nous. Blanc le corps, bleu creux la plaque, bleu éclaté la plaque qui casse, jaune avec une pointe la tête, rouge avec des arcs l'élimination. Un son court pour chacune, à côté du limiteur.
- Ennemi : il part en arrière en 75 ms au lieu de 140, plus fort, brume de sang du côté de la balle ou étincelles sur la plaque ; un sniper ou une pompe le jettent plus loin.
- Élimination : un petit mot sous le centre, nom, +60 XP (le vrai chiffre), et ce qui était spécial. Pas en zombies : seulement la marque et un son sourd.
- Sniper à verrou : la lunette descend, la main ouvre, la douille saute, la balle entre, la lunette remonte seule si on vise encore, 0,17 à 0,39 s avant que le coup suivant soit possible. Option pour rester dans la lunette.
- Déplacements : l'arme pèse (elle suit la vue avec un petit retard, penche de côté, recule en courant, s'enfonce à la retombée, roule à chaque pas). Vitesses inchangées.
- Viser : départ doux, arrivée nette, même durée qu'avant (90 % en 100 à 180 ms).

## Vu dans les vidéos, pour V2.6 (rien n'est fait ici)
- Lumière : le soleil entre par les ouvertures et rebondit : le bas des murs à l'ombre reste clair et chaud. Chez nous l'ombre des intérieurs est plate et grise.
- Air : une légère brume claire dans les passages, qui sépare les plans ; de la poussière dans les rayons.
- Murs : deux échelles de relief (gros blocs ébréchés, puis grain fin), bords usés plus clairs, salissures sous les corniches. Chez nous un seul grain, des arêtes trop droites.
- Sols : la terre mord sur les dalles, herbes et gravats au pied des murs : jamais de ligne nette entre deux matières.
- Matières brillantes (train) : bois verni, cuir, inox avec un reflet flou qui bouge avec la vue ; vitres avec un voile et un dehors plus lumineux que le dedans.
- Couleurs : chaud au soleil, un peu froid à l'ombre, peu de noir pur.

## Preuves (vraie page, 640 x 360, sans dessin, 25 déc.)
- 35 armes tirées et rechargées, cadence mesurée = réglage à une image près. Snipers : coup suivant à 1,37 / 1,03 / 0,90 / 1,53 s pour 1,35 / 1,02 / 0,88 / 1,50.
- 60 s de jeu en équipe, escarmouche, Battle Royale, zombies : 0 erreur. 40 s de touches au hasard, deux vues, sans tremblement, armes changées en plein geste : 0 défaut.
- Coût ajouté : 1 à 3 µs par image, 18 à 28 µs par tir. Images vues sur un banc (armes, mains, ciel du jeu, décor de boîtes) : v25/tir/p1.jpg, p2.jpg.
- Pas prouvé : l'oreille (sons mesurés, pas écoutés), une partie dessinée en entier (mémoire de la machine), l'essai avec un ami en ligne.
