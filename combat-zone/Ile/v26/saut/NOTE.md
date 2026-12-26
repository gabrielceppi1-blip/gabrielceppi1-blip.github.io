# Grand saut graphique : passage de relais (26 déc., 01:40 UTC). S = /tmp/claude-0/s/676820219990/scratchpad
Lieu témoin : un vrai morceau de Montambre 2 (150 m) : allée pavée, 6 maisons neuves, route, deux chemins, colline, bois, lac.
## Vu en image (passage t1, 640 x 360, planche `vues/_t1.jpg`)
- Midi (rue, maison, sommet, lac), coucher et nuit (rue). Saut net : herbe en brins, arbres colorés, nuages vrais, étoiles, lampadaires.
- Défauts vus alors : coucher rose-violet, midi trop sombre, joints de pavés trop noirs, fenêtres éteintes la nuit, sommet mal placé (caméra dans une tranchée), tapis de feuilles en points répétés sur les pentes, flaques trop grandes sur le chemin de terre.
## Corrigé après t1, PAS ENCORE VU
Tout ce qui précède (heure.js, ciel.js, lieu26.js, morceau.js, voirie_scene.js, et `bord:.6` au lieu de 1 dans `v26/beaute/neuf/beaute_image.js`). Le passage t2 a été arrêté : ce qu'il a pu écrire dans `vues/t2/` n'a pas été regardé.
Jamais vus du tout : pluie, neige, eau de près, reflets du lac, matin, brume, intérieurs, pont, tunnels et passage à niveau de v26/voirie.
## Arbres noirs : réglé
Les arbres du jeu lisent un attribut `nat` (2 nombres : 4e valeur des normales / 127, 4e valeur des positions / 65535) et une couleur par arbre `NAT.teinte(n,x,y)`. Le lieu témoin ne les donnait pas. C'est fait dans `geometry()` et `pose()` de morceau.js ; vu correct dans t1. Ce n'était pas un défaut du jeu. `vues/a1` (ancien rendu) a encore les arbres noirs : à refaire pour un avant / après juste.
## Faire une image (droit réservé sur lourd.lock, 10 min au plus, un passage à la fois)
`cd $S/v26/saut && setsid nohup bash outils/passe.sh NOM rue@13 sommet@19 maison@22.5 'rue@15@{"nuages":0.95,"pluie":0.85,"mouille":1,"flaques":0.9}' >/dev/null 2>&1 </dev/null &`
Images dans `vues/NOM/`, journal `outils/log/NOM.log` (fin : FINI). Environ 20 s de préparation, 30 s la première vue, 10 s les suivantes, 3 Go.
Options : `"q=w=640&h=360"` taille ; `"q=ancien=1"` avec des vues sans heure (`rue@`) et `CODE=b` devant : l'ancien rendu ; `n=5` temps par image.
Vues : rue rue2 maison place colline sommet lac rive foret pied.
## Fichiers de v26/saut
- `neuf/heure.js` : `etat(h, météo)` donne tout (soleil, lune, ciel, brume, étalonnage, lampes) ; `tirage(graine)` : départ et météo d'une partie, pareils pour tous ; `portee(E)` : vue des bots. Écrit, tirage et portee jamais essayés.
- `neuf/ciel.js` : le dôme (dégradé calculé, nuages photographiés rééclairés, lune, étoiles) et la lumière d'ambiance.
- `neuf/clarte.js` : lumière indirecte. `clarte()` avant les matières, `relie(scene)` avant la compilation, `mesure({...})` une fois : le lieu vu d'en haut donne la part de ciel et la couleur renvoyée. Ajoute 3 images par matière : `sol2` arrive à 16, le maximum de Direct3D, donc à vérifier sur une vraie carte.
- `neuf/prairie.js` herbe en brins ; `neuf/eau.js` lac ; `neuf/averse.js` pluie et neige.
- `neuf/lieu26.js` : terrain, voies, maisons, arbres, lampes, vues.
- `outils/morceau.js` la scène, `morceau.cjs` la page, `passe.sh` le lancement, `ciels.py` et `nuages.py` les nuages.
- `data/nuees26_*.webp` : nuages (1,3 Mo ; `_p` pour téléphone ; `gros` pas utilisé). `data/ciel26_c_*` : sources de nuages.py, à ne pas livrer. Crédits : Poly Haven, CC0 : kloofendal_48d_partly_cloudy_puresky, evening_road_01_puresky, wasteland_clouds_puresky, kloofendal_overcast_puresky.
## Fichiers de v26/voirie (détail dans sa NOTE.md)
`neuf/voirie.js` terrain et chaussées, `ouvrages.js` rails, ponts, tunnels, contrôle, `voirie_scene.js` matières, `essai_terrain.js` essai ; `node outils/essai.mjs` : contrôle à zéro défaut au dernier essai. Dans le lieu témoin : 0 bord décollé, 0 chaussée sur pente raide.
## Coût : pas mesuré, et trop lourd aujourd'hui
6,8 millions de triangles et 640 dessins par image au premier dessin (ombres comprises) : pas de version lointaine pour les maisons ni les arbres proches dans cette scène. Aucun temps comparé avec l'ancien rendu. Le +15 % demandé n'est donc pas prouvé. Pas de version téléphone.
## Suite prévue
1. Relancer t2, regarder, corriger, puis planche midi / coucher / nuit / pluie, avec l'ancien rendu à côté (a1 refait).
2. Heure : avancer par petits pas (ombres et ambiance refaites toutes les quelques secondes), vérifier qu'aucun saut ne se voit entre deux moments, fenêtres et lampes le soir.
3. Météo : pluie (ronds, toits mouillés, son étouffé dedans), neige, brume ; brancher `tirage` sur celui qui crée la partie.
4. Lumière : régler la force du retour de couleur ; pièces des maisons (couches `in` et `meuble` posées, jamais regardées).
5. Herbe et arbres : versions lointaines, moins de brins sur PC normal, rien de plus sur téléphone.
6. Eau : regarder de près, écume, reflets. 7. Matières 2K / 4K et modèles plus riches (Poly Haven répond), dans un dossier à part.
8. Brancher dans le jeu (rien ne l'est), puis multijoueur, puis zombies.
## Beauté V2.6 (v26/beaute, 46 textes)
Le ciel n'a pas été revu en image dans le jeu depuis sa dernière règle : condition posée pour l'envoi, à faire avant.
