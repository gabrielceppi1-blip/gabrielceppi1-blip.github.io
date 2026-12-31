# ARMES
Modèles et mains : `fusils.js` ; listes : `armes_neuves.js`, `neuves_a` à `neuves_d` ; rechargements arme par arme `recharges.js` ; munitions visibles `munitions.js` ; points de fixation `montures.js`, `prises26.js`. Arsenal et établi : `arsenal.js`, `etabli.js`. Stand de tir : `stand*.js`. Atouts : `atouts.js` (24, vrais effets).
**Impacts** (28 déc.) : `impacts.js` : six matières reconnues au nom (`deNom`), chacune son bruit, sa poussière, ses éclats, son trou ; rien ne se dessine à moins de 1,5 m de l'œil (une étincelle faisait un carré blanc dans la lunette). Images : étape `rafale`.
**Sensations** : `tir_main.js` (recul, poids), `tir_recul.js` (table `VIF` par famille), `tir_marque.js` (touché, tué), sons dans `../sons/`. Mesurées sur ses vidéos ; la cadence ne dépend plus de l'écran.
## Décisions
- Toujours en couleur, jamais noires. Très réalistes. Tirer et tuer doit donner envie, surtout au sniper.
- Mitraillettes et fusils à pompe : **petits viseurs seulement**.
- Chaque accessoire a un plus et un moins. Couleurs de rareté : Battle Royale seulement.
- Noms d'armes et d'atouts réels pour l'instant, **à changer avant la vente ou le Play Store**.
- **Armes en service (30 déc.)** : une seule liste, `ARMES_BR` dans `armes_neuves.js` (23 + minigun, MGL, RPG) ; les 19 autres gardent leur modèle, `VOISINE` dit qui les remplace dans les classes enregistrées.
- **Dégâts (30 déc.)** : tout est dans `degats.js` (tête ×1,6, pompe ×1,4, niveaux ×1 à ×1,2, baisse avec la distance), lu par le joueur ET les bots. **V3.7 : balles du joueur ×1,35 (`JOUEUR`, sauf pompe et sniper) : M4 10 balles au lieu de 13 sur plaques pleines.** Bots inchangés. Plaques pleines : 0,6 à 0,8 s en automatique de près, sniper 2 balles au corps, 1 à la tête.
- Après chaque changement : `node jeu/armes/essai_degats.mjs table.md` (temps pour tuer, 10 000 coffres) puis `jeu/robots/essai_tirs.mjs`. Zombies et multi lisent les mêmes tables : à régler quand on les refera.
## Reste
Son avis sur les sons et le recul de la V2.7 (**personne n'a écouté les nouveaux sons**, seulement mesurés ; le recul n'a pas changé). Dans les maps `esc_*` et sur les murs `m2_mur` de l'île, tout sonne comme de la pierre. Vérifier les poignées de toutes les armes avec tous les accessoires (l'AK-47 avait des poignées qui volent, corrigé en V2.6).
