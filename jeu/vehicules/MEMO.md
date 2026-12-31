# VÉHICULES
Voitures `conduite2.js`, peau `autos2.js`, quad `quad.js`, voitures garées `autos_lieux.js`, piétons poussés `collision_gens.js`. Hélicos et bateau : `../moteur/code/jeu.js`. Train de Montambre 2 : `../battle-royale/code/m2j_train.js`.
## Décisions
Points de vie, fumée, explosion. Toutes les voitures ne se conduisent pas. 2 hélicos (pas un de plus), grand H sur la carte. Pas d'hélico pilotable en zombies.
## Montambre 2 (28 déc.)
12 quads (écrits deux fois dans `m2_placements.json`, comptés une fois par `garage()`), 12 voitures ou camions, 2 hélicos, tous au sol (étape `vehicules`). `neuve()` ne pose plus un véhicule sur un autre ; `pendu()` : un véhicule garé que plus rien ne porte retombe (à moins de 160 m du joueur). Pas de bateau sur l'île.
## Vie des véhicules (nuit du 29 au 30 déc.) : `vie_auto.js`
Vie : quad 420, pick-up 650, camion 1100, blindé 1500, hélico 900. Sous 40 % le moteur faiblit (`force`), sous 20 % feu puis explosion ; chute de plus de 3 m : dégâts (`chute`). Réparer (`atelier`) : 3 s à côté avec la touche des plaques (une plaque = 40 %), ou 3 s à l'arrêt dans une station (`PL.stations`). Carcasse 70 s, puis un neuf à sa place si personne n'est près.
Places : 40 véhicules, posés APRÈS la map par `place.py` (équipe `nuit/vehicules/`, chaque place revérifiée). Un pick-up dont le numéro finit par 3 est un blindé, par 8 un camion : il lui faut 7 m de place.
Tyroliennes et suspentes de parachute : formes dans `../battle-royale/code/ferraille.js` (une seule forme par pièce, couleurs dans les sommets).
