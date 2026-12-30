# Bugs vus par l'équipe ménage (30 déc.)
- `monde.js` 220 (ancienne île) : `seul()` n'existait pas, erreur dès qu'un modèle de loin était posé. Parti avec l'ancienne île.
- Avertissement esbuild `lasts=k=>false&&…` : normal (code des zombies éteint), rendu muet dans `construire.sh`.
- À regarder : `regles.js` lignes 290, 307, 313 et `reseau.js` 81 : eslint signale des « else if » impossibles à atteindre une fois les zombies éteints ; sans effet en Battle Royale.
- À nettoyer (rien ne casse) : environ 290 variables jamais lues, surtout `jeu.js`, `regles.js`, `recharges.js`, `sacre.js`, `etabli.js`, `piste.js`. `purge.cjs` les enlève fichier par fichier.
