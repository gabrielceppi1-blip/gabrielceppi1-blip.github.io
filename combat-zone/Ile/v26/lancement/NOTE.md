# lancement : chargements refaits (menu en quelques secondes, barre lisse, maps à la demande)
S=/tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v26/lancement.
## Fabriquer
- `bash monte.sh` : `Code/` = Final26 + `corr.json` (écrit par `fais_corr.py`) + `neuf/` ; `jeu.dev.js`, `jeu.min.js`.
- `LANCE=1 python3 lien26.py` : lien d'essai `S/web/lienlance` (http://127.0.0.1:8771/lienlance/, serveur `serveur.cjs`, gzip comme GitHub).
- `bash run.sh <journal> <étapes>` : une page (par tour.sh). `LIGNE=100` débit Mb/s, `PROFIL_D=dossier` navigateur gardé (deuxième visite), `VOIR=10` où on en est, `G=8 VIDE=` dessinée, `VITE=1` sans attendre « prête », `TEL=1`.
## Ce qui change
- `neuf/facade.js` : le menu s'affiche avant sa 3D, sur une image légère (dernière vue du joueur, sinon `menu_vite.webp`).
- `lisse.js` (posé dans page.html par corr.json) : la barre. Le programme donne sa cible (`#barre` largeur), l'œil voit `#lisse`.
- `lien26.py`, `lien26.js`, `paquets.py` : versions à poser dans S/v26. Fichiers groupés ; ce qui est à une map n'est demandé que par elle.
- Échauffement : 1 min 20, 15 s quand les 60 y sont ; salle des zombies sans map.
