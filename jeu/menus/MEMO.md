# MENUS
Style « affiche de film » (`affiche.js`, `style.js`), piste d'avion au couchant derrière (`piste.js`, `vitrine.js`). Pages : Jouer, Passe de combat, Arsenal, Opérateurs, Boutique, Collection. Échap en partie : `halte.js` avec un vrai bouton CLASSES (on choisit, on ne modifie pas). Écran de jeu : `hud.js`, `ecrans.js`. Chargement : `avant.js`, `facade.js`, `film.js`, `entree.js`.
## Décisions
- Aucun mot géant. Pas de bouton « Lancer la partie » : on clique sur le mode et ça part. Colonne de Jouer courte.
- Pas trop carré, pas « trop IA » : il a refusé ce style. « Tout le reste, j'adore » : ne pas refaire ce qui marche.
- « Quitter le jeu » seulement au menu principal par Échap. « Escouade 1/4 » en haut ; « Inviter un ami » et « J'ai un code » en haut à droite ; joueurs en ligne en jaune, vrai chiffre.
- Le menu s'ouvre en 1 s ; barre de progression lisse ; les maps se chargent au lancement d'une partie, 20 s au maximum.
- 10 classes au plus. Dans chaque case, la vraie arme en couleur, jamais une silhouette.
- Numéro de version dans l'onglet, au lancement et au menu. Nouveautés : « Ajouts » et « Corrections ».
