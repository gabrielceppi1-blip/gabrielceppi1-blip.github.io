# Montambre 2 jouable à l'adresse cachée …/#m2 (moteur). S = /tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v27/moteur
## L'idée
Le programme des joueurs normaux (jeu.js) ne change pas d'un octet. À côté de lui, le lien a un second programme, `m2.js` : le jeu entier + le rendu neuf. Seule la page index.html sait demander l'un ou l'autre selon la fin de l'adresse.
- **Pour l'assembleur, après chaque fabrication du lien :** `python3 S/v27/moteur/outils/lien.py <dossier du lien> <dossier des sources Final>` (1 s, refaisable ; pose m2.js, une image dans f/, et retouche index.html).
- Lien d'essai : `DEV=1 python3 outils/lien.py` → S/web/m2 (liens durs vers web/lien26). Page : http://127.0.0.1:8761/m2/#m2 ; `#m2verif` contrôle les programmes graphiques.
## Fabrication
code/ = Final26 + v26/beaute (neuf, corr) + v26/voirie/neuf + v26/saut/neuf + neuf/ d'ici, puis corr.json d'ici (23 retouches, chacune sans effet tant que RN.on / RN.ici est faux). Une retouche introuvable arrête tout et dit laquelle.
## Fichiers de neuf/
- `rendu.js` LE RENDU, pour n'importe quel lieu : `rendu({gl,scene,camera,sun,suit,nat,temps,oeil,niv})` puis `R.moment=t=>…` (temps.js), `R.monte(lieu)`, `R.mesure()`, à chaque image `R.image(dt,cam)`, `R.choisis(cam)`, `R.apres()`, `R.levels(q)`, `R.niveau('normal'|'ultra')`. `RN` = ce que le reste du jeu demande (RN.ici, RN.clair pour les fumées, RN.pluie pour le son, RN.portee pour la vue des bots).
- `kit.js` maisons, arbres, portes ouvertes mis dans la foule ; `lieu_m2.js` le lieu (relief, rues, collisions, lampes, limites) : modèle pour toute la map ; `m2.js` l'adresse cachée, les touches, le compteur.
- `eau.js` (reflet du lac sans points noirs), `foule.js` (fondu tramé entre versions d'arbres ; lunette = plus près), `horloge.js` (R.vif : journée rapide), `pieces.js` (lampes moins rouges), `lieu26.js` (eau à 0 comme le jeu, chemin du lac arrêté avant la rive) : copies retouchées de v26/saut/neuf.
## Pièges
- Toutes les matières du jeu lisent l'air du lieu par `T.UniformsUtils.clone` (rendu.js, avant) : rien à faire objet par objet.
- La grande ombre et la petite jamais dans la même image ; ce qui bouge ne va pas dans la grande (choisis / apres).
- Le ciel du jeu est caché, pas enlevé ; W.sea est cachée, le lac est `eau.js`, le niveau de nage reste 0.
- `cz.manual=true` arrête la boucle du jeu pour de bon : les robots ont leur propre boucle.
## Essais
`bash outils/lance.sh <nom> vues.cjs|robot.cjs [Go] [L H]` (passe par tour.sh), attendre avec `bash outils/attends.sh <nom> 580`, journal log/<nom>.log. VUES="nom|heure|temps|x,y|vers x,y,dz|arme|1 (vise) ou tir". RED=4 : images 4 fois plus petites ; VIDE=1 : rien de dessiné. Planche : `python3 outils/planche.py <sortie> <vues>`.

# ÉTAT au passage de relais (26 déc.)
Le lien d'essai web/m2 est bâti avec le dernier code et marche. Aucune page ne tourne.
## Fini
- …/#m2 : écran de chargement, bouton Jouer, mêlée 6 contre 6 (11 bots, sans fin), M4A1 + M2010 ou M9 (touche 3), marcher, nager, entrer dans les maisons, portes ouvertes, mourir et revenir.
- Heure qui défile (un jour en 12 min), temps tiré au sort ; 7 midi, 8 coucher, 9 nuit, 0 pluie, U heure libre ; K Normal ou Ultra ; L tout mesurer (4 × 30 s) ; B ou bouton : copier la ligne de résultats.
- Images regardées, dans vues/ : PLANCHE_JEU.jpg (midi, coucher, nuit, pluie, maison, visée ; matières entières), _f.jpg (lac), _t.jpg (tirs, corps, jour et nuit), _v4.jpg (Ultra). La baisse du rouge des lampes, le chemin du lac et le reflet du lac y sont.
- Page normale : jeu.js pareil à l'octet, rien de m2 demandé, menu et Quai 7 joués (log/n1.log).
## Mesures (carte simulée par le processeur : aucune vitesse réelle connue)
- #m2verif : 262 à 278 programmes, 0 raté ; 13 images par matière au plus. Normal 1,0 à 1,3 M de triangles et 350 à 500 dessins par image ; Ultra 1,9 à 2,3 M.
- Robot 3 min (log/h2.log, r1.log), rien de dessiné : 0 erreur, 5 maisons sur 6 testées et ouvertes, allée, colline, rive, eau bonnes. Un pas de l'heure coûte 0,6 à 1,7 ms au processeur (pire 19,5). Pire arrêt relevé : 306 ms au premier saut d'heure par touche, 175 ms au changement Normal/Ultra, sinon moins de 200.
## Reste à faire, dans l'ordre
1. **Un robot a bloqué la page deux fois sur cinq** (log/f2.log, h1.log) : boucle sans fin dans `sight` de monde.js, appelée par le robot avec une place qui n'est pas un nombre. Garde posée (dernière retouche de corr.json) : la page ne peut plus se bloquer là et écrit « sight … » une fois avec les deux places. Le dernier passage (h2) n'a PAS montré ce message : la cause (qui n'a plus de place, bot ou joueur ?) n'est pas trouvée. Refaire `CHIEN=1 RED=8 VIDE=1 bash outils/lance.sh <nom> robot.cjs 5 480 270` 3 à 5 fois et lire « warning sight ».
2. Essai sur un vrai PC, ligne de résultats à recevoir. La mesure est dans neuf/m2.js ligne 34.
3. maison_cha_26 : porte jamais testée (perron haut) : outils/robot.cjs, filtre `b.z>2` (le champ `d` de la porte n'a que x et y).
4. Phares : aucune voiture dans le lieu, donc pas essayés. Poser une voiture (cars est vidé par trajet dans jeu.js) et la regarder la nuit.
5. Nouveau panneau de pause (en bas à droite) jamais vu en image : style `#m2e.jeu`, neuf/m2.js ligne 16.
6. Trous de balles : comptés (9 par rafale), trop petits pour être jugés sur l'image. Fondu entre versions d'arbres : jamais vu en marchant. Son de la pluie : jamais écouté. Bots dans les étages : ils ne montent pas (HOMES de ia.js ne connaît pas ces maisons).
7. Toute la map : refaire lieu_m2.js avec le vrai plan (neuf/lieu_m2.js ligne 20) ; `mesure` (neuf/rendu.js ligne 45) regarde un carré de 208 m : à découper ou à faire suivre le joueur ; la grande ombre couvre 210 m (neuf/rendu.js ligne 41). Puis multi et zombies : le numéro du ciel (temps.js, tire) doit partir avec la map.
## Encore laid
Sapins de près (grosses palmes) ; arme très claire sous un lampadaire ; pavés et briques très orangés la nuit ; plancher rouge vif dans les pièces ; plafond gris ; bout du chemin du lac coupé net avec un bloc de pierre (vue pluie_lac) ; à travers la lunette, herbe absente au loin ; grain vert de la route d'en haut : pas revu sous l'angle d'origine.
