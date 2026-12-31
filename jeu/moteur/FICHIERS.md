# Fichiers de « moteur »
Refait par `jeu/outils/index.py`. Les gros fichiers se lisent par morceaux (grep, sed -n).
- `carte3d.js` (20 Ko) The graphics card, seen from the page
- `charge_liste.js` (16 Ko) Made by charge_outils/lots.py
- `collision_formes.js` (272 Ko) Collision shapes that the drawn thing asks for and the file did not give (V2.6)
- `dort.js` (2 Ko) What nobody sees sleeps
- `econome.js` (3 Ko) What the screens and the shadows ask of the graphics card, without a point less in the picture.
- `economie.js` (3 Ko) Fewer draws
- `jeu.js` (176 Ko) The island, playable in a browser
- `presse.js` (23 Ko) Pictures squeezed for the graphics card while loading, by a few workers
- `presse_code.js` (40 Ko) Made by outils/presse.sh from outils/presse.c (our own coders)
- `reserve.js` (2 Ko) The raw shapes of the files (460 MB once opened)
- `secours.js` (1 Ko) The graphics card has let go of the page (memory full, driver started again, laptop asleep)
- `solide.js` (7 Ko) What one bumps into
