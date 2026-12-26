# Montambre 2 jouable à l'adresse cachée …/#m2 (moteur). S = /tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v27/moteur
## L'idée
Le programme des joueurs normaux (jeu.js) ne change pas d'un octet. À côté de lui, le lien a un second programme, `m2.js` : le jeu entier + le rendu neuf. Seule la page index.html sait demander l'un ou l'autre selon la fin de l'adresse.
- **Pour l'assembleur, après chaque fabrication du lien :** `python3 S/v27/moteur/outils/lien.py <dossier du lien> <dossier des sources Final>` (1 s, refaisable ; pose m2.js, une image dans f/, et retouche index.html).
- Lien d'essai : `DEV=1 python3 outils/lien.py` → S/web/m2 (liens durs vers web/lien26). Page : http://127.0.0.1:8761/m2/#m2 ; `#m2verif` contrôle les programmes graphiques.
## Fabrication
code/ = Final26 + v26/beaute (neuf, corr) + v26/voirie/neuf + v26/saut/neuf + neuf/ d'ici, puis corr.json d'ici (22 retouches, chacune sans effet tant que RN.on / RN.ici est faux). Une retouche introuvable arrête tout et dit laquelle.
## Fichiers de neuf/
- `rendu.js` LE RENDU, pour n'importe quel lieu : `rendu({gl,scene,camera,sun,suit,nat,temps,oeil,niv})` puis `R.moment=t=>…` (temps.js), `R.monte(lieu)`, `R.mesure()`, à chaque image `R.image(dt,cam)`, `R.choisis(cam)`, `R.apres()`, `R.levels(q)`, `R.niveau('normal'|'ultra')`. `RN` = ce que le reste du jeu demande (RN.ici, RN.clair pour les fumées, RN.pluie pour le son, RN.portee pour la vue des bots).
- `kit.js` maisons, arbres, portes ouvertes mis dans la foule ; `lieu_m2.js` le lieu (relief, rues, collisions, lampes, limites) : modèle pour toute la map ; `m2.js` l'adresse cachée, les touches, le compteur.
- `foule.js` (fondu tramé entre versions d'arbres ; lunette = plus près), `horloge.js` (R.vif : journée rapide), `pieces.js` (lampes moins rouges), `lieu26.js` (eau à 0 comme le jeu, chemin du lac arrêté avant la rive) : copies retouchées de v26/saut/neuf.
## Pièges
- Toutes les matières du jeu lisent l'air du lieu par `T.UniformsUtils.clone` (rendu.js, avant) : rien à faire objet par objet.
- La grande ombre et la petite jamais dans la même image ; ce qui bouge ne va pas dans la grande (choisis / apres).
- Le ciel du jeu est caché, pas enlevé ; W.sea est cachée, le lac est `eau.js`, le niveau de nage reste 0.
- `cz.manual=true` arrête la boucle du jeu pour de bon : les robots ont leur propre boucle.
## Essais
`bash outils/lance.sh <nom> vues.cjs|robot.cjs [Go] [L H]` (passe par tour.sh), attendre avec `bash outils/attends.sh <nom> 580`, journal log/<nom>.log. VUES="nom|heure|temps|x,y|vers x,y,dz|arme|1 (vise) ou tir". RED=4 : images 4 fois plus petites ; VIDE=1 : rien de dessiné. Planche : `python3 outils/planche.py <sortie> <vues>`.
