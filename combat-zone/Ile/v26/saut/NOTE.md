# Grand saut graphique : passage de relais (26 déc., 03:10 UTC). S = /tmp/claude-0/s/676820219990/scratchpad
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
- `bou` / `gra` : la boue des routes est lue dans l'image du gravier (clarte.js, `relie`).
