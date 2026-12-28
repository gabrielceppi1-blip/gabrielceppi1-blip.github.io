# VÉHICULES
Voitures `conduite2.js`, peau `autos2.js`, quad `quad.js`, voitures garées `autos_lieux.js`, piétons poussés `collision_gens.js`. Hélicos et bateau : `../moteur/code/jeu.js`. Train de Montambre 2 : `../battle-royale/code/m2j_train.js`.
## Décisions
Points de vie, fumée, explosion. Toutes les voitures ne se conduisent pas. 4 hélicos, un par côté, grand H sur la carte. Pas d'hélico pilotable en zombies.
## Montambre 2 (28 déc.)
12 quads (écrits deux fois dans `m2_placements.json`, comptés une fois par `garage()`), 12 voitures ou camions, 2 hélicos, tous au sol (étape `vehicules`). `neuve()` ne pose plus un véhicule sur un autre ; `pendu()` : un véhicule garé que plus rien ne porte retombe (à moins de 160 m du joueur). Pas de bateau sur l'île.
