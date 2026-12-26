# Grand saut graphique : passage de relais (26 déc., 03:45 UTC). S = /tmp/claude-0/s/676820219990/scratchpad
Lieu témoin : un vrai morceau de Montambre 2 (150 m) : allée pavée, 6 maisons, route, deux chemins, colline, bois, lac. Rien n'est branché dans le jeu.
**À regarder : `vues/PLANCHE.jpg` (8 vues), les mêmes en 1280 x 720 dans `vues/planche/`.**
## Faire une image
`cd $S/v26/saut && setsid nohup bash outils/passe.sh NOM rue@13 bois2@8@brume rue@15@pluie "q=w=960&h=540&niv=normal" >/dev/null 2>&1 </dev/null &` puis `bash outils/attends.sh NOM 300` (une seule attente). Images dans `vues/NOM/`, journal `outils/log/NOM.log` (dernière ligne : FIN). Passe par tour.sh, 4 Go. 30 s de préparation, 20 à 30 s par vue.
- Vue@heure@temps. Temps : clair nuages brume pluie neige, ou `{"nuages":0.95,"pluie":0.85,"mouille":1,"flaques":0.9}`. `lac@15@-talus` : sans les objets de ce nom, pour trouver un coupable. `rue@18@suite` : l'heure avance, écart entre images. `n=5` : temps par image. `niv=` telephone, normal, ultra.
- Vues : rue rue2 maison place colline sommet lac rive foret bois bois2 piece pied (lieu26.js). rue2 et rive regardent le couchant, rue et bois2 le levant.
- Ciel seul, 6 s : `cd outils && node labo.cjs labo_ciel.js sortie.jpg '[[13,{},120,18]]' 'w=2048&h=640&p=72&c=128'`.
- Version d'avant, pour comparer : `CODE=b PAGE=avant/morceau.cjs bash outils/passe.sh avant rue@13 n=5`.
## La commande de l'heure et du temps : `neuf/temps.js`
- Celui qui crée la partie : `const numero = tire()`, envoyé à tous avec la map (un entier). Chacun : `const c = ciel(numero, {duree: 900})`, puis `c.a(t)` = tout pour la seconde t de la partie (même pour qui arrive au milieu). `c.dit(t)` : « 17 h 19, clair ». `c.impose(19, 'pluie')` : partie privée, essais.
- `moment(19, 'pluie')` : une heure et un temps, sans partie. `portee(E)` (heure.js) : vue des bots.
- `neuf/horloge.js` applique : `regle(E)` d'un coup au début, puis `suit(c.a(t), t)` à chaque image. Ombres refaites quand le soleil a bougé (3,5 s au moins), lumière du ciel toutes les 7 s, nuages morceau par morceau.
- Essai `node outils/essai/essai.mjs` : 1 200 moments sans valeur fausse, même ciel pour le même numéro. Départs sur 4 000 parties : nuit 18 %, matin 13 %, journée 53 %, coucher 15 %. La neige ne sort jamais au tirage : elle s'impose.
## Fichiers de `neuf/`
- `temps.js` la commande ; `heure.js` couleurs et forces par heure (table M) et par temps ; `horloge.js` l'applique ; `niveaux.js` téléphone / normal / Ultra.
- `nuages.js` nuages en volume, calculés par la carte (rien à télécharger) ; `ciel.js` dôme, lune, étoiles, voile de brume ; `clarte.js` lumière indirecte, bas des murs salis, sol mouillé, neige posée ; `pieces.js` lumière des pièces selon l'heure, lampes, vitres.
- `foule.js` : `foule()` versions près / moyen / loin / image et ombres à part, `allege()` fabrique la version moyenne, `rangs()` ne dessine que l'herbe devant l'œil, `poids()` dit ce qui pèse. `prairie.js` herbe en trois cercles, marguerites. `eau.js`, `averse.js` (pluie, neige), `lieu26.js` le lieu.
- `outils/morceau.js` montre comment tout se branche.
- `data/nuees26_*` et `data/ciel26_*` : anciens nuages photographiés, seulement pour la version d'avant. NE PAS LIVRER.
- Corrigé aussi : `v26/voirie/neuf/voirie_scene.js` (talus : grain sur les pentes, trop de terre nue, roche trop noire).
## Pièges trouvés
- Dans une ombre : `count` est mis à 0 au dessin et rendu à la lampe (foule.js). Ne pas mettre `frustumCulled`.
- `sun.shadow.autoUpdate = false` obligatoire, sinon la grande ombre se refait à chaque image. Ne jamais refaire la grande et la petite dans la même image.
- Matières : 13 images au plus (au lieu de 16), compté dans le journal (LECTURES). `voirie_scene` prend une 14e image si on lui donne `ombre` : ne pas la donner, ou la réunir à une autre.
- La boue des routes est lue dans l'image du gravier (clarte.js, `relie`).
## Coût (rue à 13 h, 960 x 540, carte simulée par le processeur : seuls les rapports comptent)
| | avant | normal | Ultra | téléphone |
|---|---|---|---|---|
| triangles, image courante | (non compté) | 0,44 à 0,81 M | 1,4 à 1,5 M | 0,14 à 0,28 M |
| avec l'ombre proche | | 0,66 à 1,20 M | 1,8 à 2,0 M | 0,27 à 0,51 M |
| image où la grande ombre est refaite (toutes les 3,5 s au plus) | 6,78 M | 1,20 à 1,55 M | 1,8 à 2,4 M | 0,86 à 1,04 M |
| dessins, image courante / la plus chargée | 640 | 81 à 212 / 374 | 244 / 413 | 77 à 163 / 297 |
| temps par image | 3,77 s | 3,39 s | 4,94 s | 1,97 s |
- L'objectif de 1,5 M est tenu sur toutes les images courantes ; deux vues (rue2, bois2) montent à 1,52 et 1,55 M sur l'image, rare, où la grande ombre est refaite.
- Temps relevés sur machine partagée : à 10 % près. Le temps « normal » date d'avant les dernières retouches de sol et de roche (sans effet attendu sur la vitesse).
- Choix de ce qu'on dessine (foule, herbe) : 0,4 à 3 ms de processeur par image (machine chargée).
- Un pas de l'heure (soleil déplacé, ombres refaites) : 0,3 à 0,7 sur 255 d'écart moyen, à 18 h et à 20 h 06 : invisible à l'œil fixe.
- Images : 1,7 Go NON compressées pour toute la scène, matières du jeu comprises (environ 0,45 Go une fois compressées comme le fait le jeu : calculé, pas mesuré). Ajout de cette étape : environ 45 Mo (nuages 31, bruit 8, air 3). À télécharger en plus : moins de 100 Ko de code, aucune image.
## Vu en image (toutes regardées)
Rue 12 h 36, 13 h, 18 h, 22 h 30, 7 h, pluie, neige ; rue2 19 h ; maison jour, nuit, pluie ; sommet jour et brume ; lac jour, coucher, nuit, pluie, de près ; bois jour, matin, nuit ; pièce ; vitrine ; téléphone (rue, bois, nuit, lac) ; Ultra (rue, bois, pièce).
## Pas vu, pas prouvé
- Aucune vraie carte graphique : vitesse réelle, fluidité des nuages morceau par morceau et saut entre deux versions d'un arbre quand on marche (coupe nette, pas de fondu) à regarder sur un PC et un téléphone.
- Le vent (herbe, feuilles, feuilles qui tombent) existe dans le code mais n'a été vu qu'en images fixes.
- Rayons dans la brume : on voit la lueur entre les troncs, pas de traits nets. Pont, tunnels, passage à niveau : jamais regardés ici.
- Phares, armes, personnages dans cette lumière : pas essayés.
## Moins beau, à reprendre
1. Bout du chemin du lac (vue `onde`) : plaque noire et talus anguleux là où le chemin touche l'eau. Tracé à finir dans lieu26 / voirie. Un peu de grain vert au bord de la route d'en haut (vue `sommet4`).
2. Sapins de près : grosses palmes. Il faut un vrai modèle de sapin (Poly Haven, CC0).
3. Collines lointaines lisses, sans forêt dense. Neige trop uniforme sur la rue et les arbres.
4. Nuit sur téléphone : fenêtres un peu rouges. Pièces : plafond gris, papier peint simple.
## Suite
Brancher dans le jeu : horloge + temps (tirage par celui qui crée la partie), foule et rangs pour toutes les maps neuves, matières compressées, puis essai sur vraie carte. Ensuite sapins, bout du chemin, fondu entre versions, son de la pluie étouffé dedans.
## Crédits
Code et nuages : les nôtres (idées publiques : Schneider et Vos 2015, Hillaire 2016). Aucune matière nouvelle dans cette étape. Anciens nuages (non livrés) : Poly Haven, CC0.
