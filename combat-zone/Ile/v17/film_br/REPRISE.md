# film_br : film de victoire du Battle Royale. Début 14:04 UTC, rendu au plus tard 15:54 UTC (23/12).
## Pour tourner la vidéo (celui qui assemble la lance)
- `bash /tmp/claude-0/s/676820219990/scratchpad/v17/film_br/tourne.sh` : 968 images 1280x720 à 24 par seconde dans film/ (10 morceaux qui commencent aux coupes, reprend où il s'est arrêté). Une deuxième page en même temps : `PORT_FILM=8648 bash …/tourne.sh`. Dit TERMINE à la fin.
- puis `bash /tmp/claude-0/s/676820219990/scratchpad/v17/film_br/monte.sh /chemin/sortie.mp4` (fait le son avec son.py puis assemble).
- Essai : `LONG=2 MILIEU=60 bash …/tourne.sh` (2 images par plan, prises à 60 % du plan) ; vider film/ avant le vrai tournage : `rm -rf film`.
## (15:22 UTC) Mon dossier est EN AVANCE sur la copie figée v17/tournage : trois retouches qu'on voit dans la vidéo
1. plan 0 « dernier » : personne n'est rouge et la chute a déjà commencé à la première image ; 2. plans 1 et 2 : le voile sombre passait SUR le titre, il est maintenant dessous (pareil pour la phrase du pilote dans le plan 9) ; « 1er » avec un petit « er » ; 3. plans 6 à 8 : lampes et fenêtres plus visibles.
Pour ne refaire que ces morceaux : copier neuf/sacre.js (et refaire Ile), effacer film/prises/{0,1,2,9}.fini et les images 00000 à 00244 et 00785 à 00967, puis `SEUL="0 1 2 9" bash tourne.sh`. Le reste du film est identique (mêmes positions, même hasard).
## Fait et vu marcher
- neuf/sacre.js (le film), neuf/plus_film.py (fabrique le pack de l'hélico → f/plus_film.*), crochets.py (regles, jeu, heros), f/musique_sacre.mp3, f/fumi.mp3, f/voix_sb_*.mp3, credits.txt.
- À l'aveugle : film entier 0 erreur ; 120 fins de zone sur 120 avec un terrain (île) ; sauter (appui long après 4 s), quitter, relancer, rejouer : tout est remis en place (essais/passe.js) ; à deux (essais/deux.js) : duo (les deux le voient à la même image), duo avec un ami déjà éliminé, chacun pour soi (seul le gagnant le voit) ; partie entière du robot jusqu'au film ; deuxième map (ile2/ = commun + carte2 + moi) : 3 lieux, 0 erreur.
- Images : vues/planche_*.jpg, v.jpg (réglages de lumière), tournage.jpg.
## Reste
- images sur la deuxième map ; images de vraie qualité au milieu des plans ; dernières retouches.
## Réglages à la main (en tête de sacre.js)
PLANS (durées), LENT (ralenti), ORANGE (fumée), SOIR (lumière), OEIL (exposition par plan), DIT/MOTS (paroles), LIEUX (noms de l'île).
