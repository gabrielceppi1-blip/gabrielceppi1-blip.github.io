# Ménage du programme (30 déc.) : 6,56 Mo → 3,71 Mo, 2,55 → 1,41 Mo compressé
- `python3 applique.py --essai` fabrique dans `pose/` sans toucher au dépôt ; `python3 applique.py` pose. Il part des fichiers actuels et s'arrête, dépôt intact, si un texte manque.
- `jeu/outils/sans_modes.py` (lancé par `construire.sh`) : G.survie et G.arene deviennent faux sur la copie de fabrication ; `jeu/outils/sans/*.js` remplacent finales, survie, modes, modes_plus, manche, vote, salon, g2, cartes, lieux_esc, collision_formes. Remettre un mode : enlever son fichier de `sans/` et sa condition.
- Un membre non prévu d'un remplacement écrit « mode absent : … » dans la console : à chercher après la partie entière. Une VALEUR non prévue rend une fonction (NaN possible) : l'ajouter dans `sans/`.
- Piège trouvé : `AM.X.vite` (modes_plus) règle la marche du Battle Royale (plaque 0,78, couteau 1,04) ; gardé dans `sans/modes.js`.
- Outils : `poids.sh`, `dom.py` (poids retenu par fichier), `lint.sh` (noms non définis), `purge.cjs` (déclarations mortes).
- Reste possible : contrats_img en vrais fichiers (113 Ko), collision_formes (75 Ko), exfil, bus, courant, forge, cendres, quêtes des zombies (environ 100 Ko).
