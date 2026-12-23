# film_br : film de victoire du Battle Royale. Début 14:04 UTC, rendu au plus tard 15:54 UTC (23/12).
## Compris (lecture faite)
- Victoire : regles.js tick() -> `finish('VICTOIRE',true)` (une seule fois dans le fichier). Le film se met là, puis finish() à la fin.
- CINE.play({plans,textes,chaque(dt,t),fin}) (cinema.js) ; exemples exfil.js film() et finale.js (préparation par petits morceaux TODO, passer avec appui long, net 'grande').
- hôte absent/éliminé : reseau.js 'fini' -> BR.over(...) couperait le film d'un invité : à protéger.
## Fait
(rien encore)
## Reste
1. hélico à portes ouvertes (Sketchfab CC-BY ?) 2. neuf/victoire.js 3. crochets 4. images 5. essai à 2 joueurs 6. tournage MP4
- 14:10 : hélico choisi = dl/854bf0fe.glb (UH-60M de WTigerTw, Sketchfab, CC-BY 4.0, https://sketchfab.com/3d-models/854bf0feee5b42dc92ac5329976f7942), portes grandes ouvertes, 12 600 triangles, déjà en mètres. À mettre en paquet plus_film (sortie/ puis f/).
- 14:28 : neuf/sacre.js (le film entier, 10 plans, 40 s), neuf/plus_film.py (fabrique l'hélico, sortie déjà dans f/plus_film.*), crochets.py (regles, jeu, heros), f/musique_sacre.mp3 (608813 CC0, 38,0→76,4 s), f/fumi.mp3 : tourne de bout en bout à l'aveugle, 0 erreur (essais/base.js puis essais/film.js). 120 fins de zone sur 120 ont un terrain où se poser (essais/lieux.js).
- voix : voix/tout.sh (fini : brut/sb_*_1.wav et _2.wav), reste à choisir et monter (src/monte_fin.py -> f/voix_sb_*.mp3).
- Reste : images (essais/photos.js), corriger, essai à 2 pages, tournage MP4.
- 14:55 : lumière du soir réglée (SOIR et OEIL en tête de neuf/sacre.js), corrections demandées dans MESSAGE.txt faites (fumée légère, île éclairée, noms cachés derrière les hommes et l'hélico, texte à gauche). Tournage prêt et en essai :
  * `bash /tmp/claude-0/s/676820219990/scratchpad/v17/film_br/tourne.sh` (une page ; une 2e en même temps : `PORT_FILM=8648 bash …/tourne.sh`) -> film/00000.jpg… ; `LONG=2` = essai de 20 images ; puis `bash …/monte.sh [sortie.mp4]` (fait aussi le son, son.py).
