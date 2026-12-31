# MENUS
Style « affiche de film » (`affiche.js`, `style.js`), piste d'avion au couchant derrière (`piste.js`, `vitrine.js`). **Accueil (30 déc.) = `liste.js`** : l'opérateur debout dans le décor vivant, carte du mode et Solo/Duo/Trio à gauche, défis, nouveautés et escouade à droite. En-tête et petites fenêtres : `jouer.js`. Recherche : `cherche_br.js` (bandeau, puis « Partie trouvée »), ouvert par `avant.js` et `echauffe.js`. Bêta, avis, résultats, texte des nouveautés : `beta.js`. Échap en partie : `halte.js`. Écran de jeu : `hud.js`, `ecrans.js`.
## Décisions
- Aucun mot géant. Pas de « Lancer la partie » : on clique sur le mode et ça part. Pas trop carré, pas « trop IA ». Coins doux : `border-radius` avec `!important` (affiche.js met tout à 0).
- Onglets : JOUER, ARMES, OPÉRATEURS, PASSE, BOUTIQUE, COLLECTION, RÉGLAGES ; les défis s'ouvrent depuis l'accueil. « Quitter » par Échap. Joueurs en ligne en jaune, vrai chiffre.
- Recherche : le nombre suit la vraie barre de chargement, 3 s d'attente ajoutée au plus ; on dit « combattants » et « places libres : bots ». `window.CZ_QUETE` coupe le clavier du menu pendant ce temps.
- Avis : `localStorage.cz_avis`, 50 au plus, jamais envoyés ; bienvenue une fois (`cz_beta`).
- **À chaque version : refaire `NOUVEAU` en haut de `beta.js`.** Images de l'accueil : `br_solo`, `br_duo`, `br_trio.webp` (fichiers/photos/menus).
- 10 classes au plus, la vraie arme en couleur. Menu ouvert en 1 s, barre lisse.
- **Aides (30 déc.)** : tout est dans `entree.js` (`lecons`, et `UNE` pour celles dites une seule fois : pote tombé, soin, plaque, couleur des armes, contrat, descendre, shop, repère). Aucune partie jouée : l'accueil montre `PREMIERE` (beta.js, le but et les touches) à la place des nouveautés. Essai : étape `nouveau` (`PHOTO=` pour voir chaque écran). La colonne de droite de l'accueil ne doit jamais pousser « Escouade / Inviter » hors de l'écran (les nouveautés cèdent la place). Aides coupées par le réglage `aides`. Aide à la visée (`armes/code/aide_visee.js`, manette et doigt, jamais la souris) : réglage `aideVise`.
## Reste
Pages Opérateurs et Passe : seul leur en-tête est neuf. Boutons de l'ancienne recherche (`entree.js`, `attente.js`) : seulement pour le multi à venir.
