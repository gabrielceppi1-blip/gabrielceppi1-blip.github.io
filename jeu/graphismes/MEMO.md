# GRAPHISMES
Nouvelle image : `rendu.js` (tout passe par là), ciel `ciel.js`, nuages, heure `heure.js` et `horloge.js`, pluie `averse.js`, clarté dans les coins `clarte.js`, pièces `pieces.js`. Objets en nombre : `foule.js`. Netteté et vitesse : `nettete.js`. Niveaux d'image : `niveaux.js`. Murs `murs*.js`, sols `sols2.js`, arbres `nature.js`, herbe `prairie.js`, eau `eau.js`.
Photos et modèles : `fichiers/photos/…` et `fichiers/modeles-3d/…` (armes, personnages, bâtiments, intérieurs, nature, véhicules, montambre-2, multi, zombies, menus, objets).
## Décisions
- « Le pas doit être **exceptionnel**. » Clair, coloré, vivant, net. Il déteste le noir, le violet, le vide, le flou, le répété.
- Ordre : Battle Royale, multi, puis zombies. Rien sur l'ancienne Montambre.
- Heure qui avance, pluie parfois, pareil pour tous. Nuit toujours lisible.
- Poids libre sur PC, mais **le site est limité à environ 1 Go et il est à 986 Mo ; environ 75 Mo y sont en double (petits fichiers présents seuls ET dans les paquets `p…`), piste pour faire de la place, à prouver** : pour ajouter, il faut remplacer, mieux compresser ou trouver un deuxième hébergement.
- Une maison ne change jamais d'un coup.
## Pièges connus
- Ombres figées : redessiner avec `ombre=1` (`horloge.js`). Un ciel réglé derrière l'écran de chargement donne des ombres noires.
- `foule.js` : garder `moyen` et `oa` (ombre moyenne des maisons après 12 m), une ancienne copie ne les a pas.
- Machine d'essai sans carte graphique : ses vitesses ne disent rien d'un vrai PC ; compter triangles et dessins (repère : 1,5 M et 600 par image).
## Lumière de l'île (28 déc.)
`RN.haut` .42 et `RN.ombres` .62 (`rendu.js`, île seulement) : l'œil se ferme un peu au plein soleil. Neige presque blanche : 25 % → 12 %. Reste moche : façades sombres de la rue du village à 13 h, haies en gros blocs verts lisses, dalles ternes du port, dessous gris des nuages près de la gare. Pas vu : nuit, pluie, mur clair au soleil. Réglage plus clair possible : .50 / .80, jamais regardé.
