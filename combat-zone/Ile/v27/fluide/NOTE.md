# FLUIDE : Montambre 2 plus vite et sans saccade (27 déc.). S = /tmp/claude-0/s/676820219990/scratchpad ; F = S/v27/fluide
Tout est dans `corr.json` (aucun fichier neuf à copier) ; il s'applique sur S/v27/v27/code (vérifié : 0 ratée sur le code du jour). Source lisible : `outils/fais_corr.py` + `outils/a_foule.js`, `a_m2.js`, `a_compteur.js`. `SANS=souple,... python3 outils/fais_corr.py` retire un groupe (chacun s'enlève seul ; lots entraîne ombres, soude a besoin de lots).
Essais : `python3 outils/monte.py`, puis `NOM=b6 FIL=1 AVANT="$(cat outils/gpu.js)" bash outils/page.sh b6 bilan 5` (chiffres, rien n'est dessiné) ; `NOM=x VIDE= PHOTO=$F/vues LARGE=800 HAUT=450 bash outils/page.sh x vues 5` (images) ; `HASH='#g2' … petite` (petite map).
## État : preuves b3, b4 (chiffres), av1 / ap2 (images, vues/P2.jpg), 0 erreur partout
FINI ET PROUVÉ (dans la vraie page) : pas, tiede, lots, soude, souple + F8/F9, cadence, charge, rend, vus, arrive, ombres.
Version finale (tmp/v5.dev.js : maisons à leur distance d'origine, ombre moyenne des maisons après 12 m) : EN COURS D'ESSAI, b5 et g2.
## Les groupes
pas = clarté calculée en plusieurs images ; tiede = programmes et premiers dessins faits dans l'avion ; lots = une matière, un dessin ; soude = voies et câbles ; souple = réglage qui s'adapte + F8/F9 ; cadence = grande ombre moins souvent ; charge = tout demandé d'un coup ; rend = images rendues à la carte puis refaites ; vus = coffres et voitures derrière l'œil non dessinés, terrain fin jusqu'à 85 m ; arrive = herbe et rails posés en plusieurs images ; ombres = ce qui ne fait que de l'ombre ne passe plus dans l'image.
## Reste
- 3 700 objets recalculés à chaque image dont 2 600 cachés (corps, armes) : environ 12 % du travail ; risqué (tirs sur les os), pas touché.
- Un tronçon de rails (48 m) coûte 20 ms d'un coup ici ; index.html range ses paquets dans le coffre par 70 ms.
- Coude-à-Coude : cadres et fenêtres qui flottent dans le ciel, tache blanche au sol : déjà là avant (vues/P3.jpg).
