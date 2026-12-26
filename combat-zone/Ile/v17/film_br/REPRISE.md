# film_br : film de victoire du Battle Royale. Début 14:04 UTC, rendu au plus tard 15:54 UTC (23/12).
## Pour tourner la vidéo (celui qui assemble la lance)
- `bash /tmp/claude-0/s/676820219990/scratchpad/v17/film_br/tourne.sh` : 968 images 1280x720 à 24 par seconde dans film/ (10 morceaux qui commencent aux coupes, reprend où il s'est arrêté). Une deuxième page en même temps : `PORT_FILM=8648 bash …/tourne.sh`. Dit TERMINE à la fin.
- puis `bash /tmp/claude-0/s/676820219990/scratchpad/v17/film_br/monte.sh /chemin/sortie.mp4` (fait le son avec son.py puis assemble).
- Essai : `LONG=2 MILIEU=60 bash …/tourne.sh` (2 images par plan, prises à 60 % du plan) ; vider film/ avant le vrai tournage : `rm -rf film`.
## (15:46 UTC) Pour améliorer la vidéo déjà tournée dans v17/tournage (facultatif)
Ma version finale (neuf/sacre.js) pose l'hélico quelques mètres à côté de ta copie figée (place mieux choisie : arbres et queue) : NE PAS mélanger ses images avec les tiennes. J'ai donc fait `essais/sacre_tournage.js` = TA copie + les seules retouches visibles, mêmes positions, même hasard :
 plan 0 : la chute a commencé à la première image, l'œil descend avec le corps, « 1er » avec un petit « er » ; plans 1 et 2 : le titre n'est plus grisé (le voile passe dessous, plus léger) ; plans 6 à 8 : lampes et fenêtres plus visibles ; plan 9 : la phrase du pilote n'est plus grisée.
Pour ne refaire que des morceaux : copier ce fichier à la place de tournage/neuf/sacre.js ET de tournage/Ile/sacre.js, effacer film/prises/N.fini et les images du morceau N (bornes dans film/prises/bornes : 0 58 168 245 334 392 492 588 689 785 968), relancer tourne.sh. Le plus utile : 0, 1, 2.
## Fait et vu marcher
- neuf/sacre.js (le film), neuf/plus_film.py (fabrique le pack de l'hélico → f/plus_film.*), crochets.py (regles, jeu, heros), f/musique_sacre.mp3, f/fumi.mp3, f/voix_sb_*.mp3, credits.txt.
- À l'aveugle : film entier 0 erreur ; 120 fins de zone sur 120 avec un terrain (île) ; sauter (appui long après 4 s), quitter, relancer, rejouer : tout est remis en place (essais/passe.js) ; à deux (essais/deux.js) : duo (les deux le voient à la même image), duo avec un ami déjà éliminé, chacun pour soi (seul le gagnant le voit) ; partie entière du robot jusqu'au film ; deuxième map (ile2/ = commun + carte2 + moi) : 3 lieux, 0 erreur.
- Images : vues/planche_*.jpg, v.jpg (réglages de lumière), tournage.jpg.
## Reste
- rien d'obligatoire. Vu aussi : la deuxième map en images (vues/planche_m2_.jpg), 40 atterrissages contrôlés (essais/partout.js : pales, hommes, œil), préparation en petits morceaux (28 ms au pire sur cette machine chargée).
## Réglages à la main (en tête de sacre.js)
PLANS (durées), LENT (ralenti), ORANGE (fumée), SOIR (lumière), OEIL (exposition par plan), DIT/MOTS (paroles), LIEUX (noms de l'île).
