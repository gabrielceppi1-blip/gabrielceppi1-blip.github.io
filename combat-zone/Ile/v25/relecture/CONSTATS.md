# Relecture du code de la V2.5
**`corr_relecture.json` s'applique en dernier**, après la copie des modules. Chaque ligne : [fichier, ancien, nouveau, pourquoi]. À 01:34 : 32 corrections ; les 27 premières sont dans Final25 de 01:26, les 5 dernières (points 13 et 14) attendent le prochain assemblage.

## Première passe (25 déc., 01:28 UTC)
### Grave
1. **Téléphone et version légère : maisons, usines, gares invisibles.** `murs2.js` et `decors2.js` (zinc) lisent la carte de rugosité, que monde.js ne charge pas sur téléphone : 71 fautes de compilation sur 146 matières avant, 0 après. Sur ordinateur : 0 sur 212.
2. **Vieux Bourg sans maisons** (assemblage de 01:07) : les dix `maison_kit_*` n'étaient pas dans les données. Réparé par R dans assemble.py.
3. **Lampadaires** : deux fonctions du même nom dans world(). Liste vide, puis erreur à chaque image dès que la lumière baisse dans la vallée. Après : 151 lampes, soir forcé sans erreur.
4. **Échelles du port disparues** (nage.js cherchait l'ancien nom `quai`) : un nageur ne pouvait plus remonter. Après : 4 échelles.
### Vitesse et mémoire
5. **Véhicules lointains** (economie.js) : 32 véhicules, 119 dessins avant, 10 après.
6. **Formes des voitures** (conduite2.js) : 38,9 Mo avant, 3,5 Mo après.
7. **Choses immobiles** (monde.js, portes.js) : 1,60 ms par image avant, 0,44 ms après, pour 8 000 objets.
8. **Images des anciens bâtiments** : 183 matières (280 images, environ 257 Mo sur la carte) que la vallée ne porte plus étaient chargées au départ. Elles viennent maintenant en entrant dans la petite carte qui les porte. Essayé sur les 27 petites cartes : aucune erreur, aucune matière manquante.
9. Sur une petite carte, les voitures de la vallée étaient encore calculées à chaque image.
### Aspect et règles
10. **Crépi tombé** : la première maison posée décidait pour toutes (brique ou pierre).
11. Contrat du téléphone : les deux cabines nouvelles n'étaient plus reconnues.
### Propreté
12. Ligne en trois exemplaires dans geometry(), restes d'essai, condition toujours fausse.

13. **Vieux téléphones** : l'image des mouvements compte maintenant 4 206 lignes et dépasse 4 096 ; ces téléphones ne montreraient plus aucun personnage. Sur téléphone, elle est rangée en deux colonnes (essayé avec une vraie carte logicielle, 0 faute).
14. **Camions blindés entre amis** : le blindage comptait deux fois quand un ami invité tirait, il fallait 2,3 fois trop de balles.

## À surveiller (pas de correction prête)
- **Mémoire** : images sur la carte 1,9 Go en 2.1, 2,5 Go en 2.5 si tout est chargé (compté à un octet par point) ; formes 3,6 puis 8,5 millions de points. Une page aveugle occupe 3,2 Go. Une vraie mesure sur téléphone manque.
- `objets_vie` (83 objets, 2,8 Mo et `mag_vie_col.webp`) n'est posé nulle part.
