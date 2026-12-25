## T, matières (19:44 UTC) : 22 matières, 3 images chacune, dans pret/
`<nom>_col.webp` (couleur), `<nom>_nor.webp` (relief, vert vers le haut comme dans le jeu : normalScale (1,-1)), `<nom>_arm.webp` (rouge ombre, vert rugosité, bleu métal, alpha hauteur de 0.25 à 1). flipY=false comme tout le jeu : le haut de l'image est v=0, donc **v = -mètres/côté** sur un mur ou en remontant un toit pour que l'image soit droite.
Côté d'une image en mètres : kit_moellon 2, kit_pierre_taille 2 (rangs de 30 cm), kit_brique 2, kit_brique_claire 2, kit_crepi 3 (blanc, à teinter), kit_crepi_use 3 (blanc écaillé, à teinter), kit_planches 2 (9 planches debout de 22 cm), kit_poutre 1.5 (fil debout), kit_tuile 2 (8 rangs de 25 cm), kit_tuile_vieille 2 (6 rangs de 33 cm, 7 colonnes et demie), kit_ardoise 2, kit_zinc 2 (sans joints : faites-les en relief), kit_bois_peint 1 (blanc écaillé, à teinter, fil debout), kit_fer 1, kit_pierre_seuil 1 ; sol_paves 2, sol_paves_place 3, sol_asphalte 4, sol_trottoir 2, sol_bordure 1, sol_gravier 2, sol_boue 3.
Attendez `murs2.js` pour le mélange des murs (couleurs de sommets : rouge humidité/mousse, vert coulures, bleu ombre, alpha numéro de teinte).
## T, murs2.js (19:51 UTC) : la peau des maisons du kit, essayée à 0.5, 3 et 15 m sous la lumière du Vieux Bourg
`import {mur2,images,COTE,ENDUITS,PEINTURES} from './murs2.js'`
- `mur2(m, nom, {fond, fondNom, chute})` habille une MeshStandardMaterial qui a ses 3 images (map, normalMap, roughnessMap = l'arm). `fond` = la matière vue où le crépi est tombé (kit_moellon ou kit_brique…), `chute` 0 neuf, .5 vécu, 1 en ruine. `await images(nom, tex)` fait la matière depuis pret/ avec le `tex` de monde.js.
- Dans monde.js, première ligne de `material()` : `if(/^kit_/.test(n)&&kind==='air')return M[key]=mur2(Object.assign(base[n].clone(),{name:key}),n,{fond:/crepi/.test(n)?base[FOND_DE(a)]:null,fondNom:FOND_DE(a),chute:.5});` (FOND_DE : à la maison de dire, ou 'kit_moellon'). Ne pas passer par worn().
- Couleurs de sommets : attribut `color` à **4 nombres** (octets normalisés possibles), PAS vertexColors. rouge 0 sec → 1 trempé (mousse, crépi tombé), vert 0 → 1 coulures (1 sous un appui, puis à 0 plus bas), bleu 0 au jour → 1 coin sombre, alpha = numéro/255 : 0 tel quel, 1 à 15 = ENDUITS (crépis) ou PEINTURES (kit_bois_peint) ; 255 ou pas d'attribut = tel quel. Points tous les 30 à 50 cm près des pieds de mur, des coins et des appuis suffisent.

## M, maisons (première à 19:50 UTC ; les autres suivent, même format)
`pret/maison_kit_01.json` + `.bin` : format du jeu `{assets, mats}` (parts `near`/`far`, `col`, `plein:1`), à ajouter à la liste des fichiers. Origine au milieu de la maison, sol à z=0 (les murs descendent à -0,5), **la façade de la rue regarde le sud (s)**, comme les maisons du jeu. Le nom commence par `maison` : la règle HOUSE la reconnaît.
- **Nouveau champ de chaque pièce : `c`** = 4 octets par point (rouge humidité, vert coulures, bleu ombre, alpha numéro de teinte de murs2.js). Dans `geometry()` : `if(p.c!==undefined)g.setAttribute('color',new T.BufferAttribute(new Uint8Array(bin,p.c,p.n*4),4,true))`.
- **Vitres : matière `kit_vitre`**, un seul rectangle par fenêtre, posé 22 cm derrière la façade. UV = mètres depuis le coin bas gauche de la fenêtre (u vers la droite vu de dehors, v vers le haut). `c` = (numéro de la fenêtre 1..254, largeur/4 m, hauteur/4 m, genre) ; genre 0..4 = petite pièce au hasard, 40 = vitre de porte ou d'imposte (couloir), 80 = vitrine de magasin, 120 = verrière d'atelier. Dans `far` la vitre est à fleur du mur, même numérotation non garantie.
- `Vitrage glass` = le vrai verre du jeu (lanternes, maisons ouvertes). `kit_enseigne` = image des enseignes inventées (livrée avec le magasin).
- `pied` = [x0,y0,x1,y1] emprise au sol, `taille` = boîte entière (débords du toit compris).

## M, les dix maisons (20:05 UTC), toutes de notre invention
| maison | ce que c'est | emprise x × y | boîte avec le toit (x0 y0 → x1 y1) | haut | près / loin (triangles) |
|---|---|---|---|---|---|
| maison_kit_01 | maison de village en pierre, volets bleus, deux lucarnes, auvent de tuiles | 9.2 × 7.6 | -5.1 -5.1 → 5.1 5.1 | 11.7 | 31996 / 696 |
| maison_kit_02 | maison de village, crépi écaillé, pignon sur rue, ardoise. **OUVERTE** : salle + chambre | 7.6 × 9.4 | -4.5 -5.8 → 4.5 5.7 | 11.4 | 21990 / 670 |
| maison_kit_03 | immeuble de brique, trois étages, balcon double, trois lucarnes | 11.4 × 9.0 | -6.1 -5.8 → 6.1 5.8 | 16.1 | 49490 / 1015 |
| maison_kit_04 | boulangerie, devanture verte, store rayé. **OUVERTE** : boutique + fournil | 8.8 × 8.2 | -4.9 -5.5 → 4.9 4.7 | 11.8 | 35096 / 628 |
| maison_kit_05 | maison bleue à toit cassé, linteaux de bois, une lucarne | 8.4 × 7.8 | -4.8 -5.0 → 4.7 4.9 | 11.5 | 33706 / 638 |
| maison_kit_06 | ferme longue, grande porte de grange, appentis et bois | 14.6 × 8.0 | -8.0 -4.9 → 9.9 4.9 | 10.3 | 52929 / 480 |
| maison_kit_07 | chalet, long balcon de planches, toit très large | 9.2 × 9.0 | -5.8 -5.8 → 5.8 5.8 | 9.6 | 28215 / 770 |
| maison_kit_08 | atelier de brique, verrières, porte coulissante, lanterneau | 13.0 × 9.0 | -6.8 -5.3 → 7.0 5.1 | 10.3 | 20158 / 534 |
| maison_kit_09 | immeuble étroit de brique claire, quincaillerie au rez-de-chaussée, petit balcon | 7.8 × 9.2 | -4.5 -5.5 → 4.5 5.2 | 15.5 | 41726 / 954 |
| maison_kit_10 | horlogerie en pierre, devanture ocre, enseigne ronde | 7.4 × 7.8 | -4.3 -4.8 → 4.3 4.5 | 12.0 | 20901 / 546 |
- Deux maisons OUVERTES (02 et 04) : `battants` (deux portes chacune, touche E), `sols`, `garni` (meubles d_… du jeu), `lamps`, parts `in` et `meuble` ; ajouter aussi `lum_maison_kit_02.webp` et `lum_maison_kit_04.webp` (lumière cuite des pièces) aux fichiers. Leurs battants sont les objets `porte_maison_kit_0x_n` du même paquet ; `butin` et `portes` sont dans le json comme en V1.8. Rez-de-chaussée ouvert ; les fenêtres du haut sont des `kit_vitre`.
- Collisions : murs fermés, trou seulement aux vraies portes, pente douce sur les marches, toit et balcons pleins.
- Sous le crépi tombé (`fond`) : 02, 04, 05, 07 = kit_moellon ; les autres n'ont pas de crépi.
- `kit_bois_peint` est posé à 0,62 m par image (écailles plus fines) ; les UV sont déjà divisées, rien à faire.
- `kit_enseigne_col/_nor/_arm.webp` : nos enseignes. Matière ordinaire, pas mur2.

## T, les sols, `sols2.js` + `sols2_points.js` (20:07 UTC), essayés sous la lumière du Vieux Bourg
```js
import {rue} from './sols2.js';import {images} from './murs2.js';
const R=await rue({terrain,tex,images,phone},{voies:[{pts:[[x,y],…],l:5.2,t:[1.6,1.6]}],places:[{pts:[[x,y],…coins],t:1.8}],sol:'sol_paves',solPlace:'sol_paves_place',eau:.4,boue:.4,mousse:.6,feuilles:.6,herbe:.6,regards:[[x,y]],grilles:24,bateaux:[[x,y,1.6]]});
extra.add(R.groupe);W.nail(R.solide,true);
```
- x vers l'est, y vers le nord comme dans cartes.js. `l` = largeur entre bordures ; `t` = trottoirs [à gauche, à droite] dans le sens des points, 0 = pas de trottoir, le bord fond dans l'herbe. Les rues qui se touchent et les places se rejoignent seules, coins arrondis. Un bout libre se fond dans le chemin.
- `bateaux` : bordure abaissée devant une porte cochère. `sol` : sol_paves ou sol_asphalte (rustines et fissures).
- `R.hauteur(x,z)` = le sol sous un pied (chaussée +10 cm, trottoir +19 cm au-dessus du terrain) ou null ; `R.dans(x,z)` = vrai où l'herbe du jeu ne doit pas pousser. **À brancher** : `floor` (soldats) prend `R.hauteur(x,z)` s'il répond ; masque de l'herbe avec `R.dans`. Le joueur monte la bordure sans sauter (essayé à la marche, en courant et au retour).
- Ne pas poser en plus les `dalles` et `routes` de cartes.js au même endroit. Le terrain doit être presque plat en travers de la rue.
- Une rue de 40 m + place 18 × 18 + deuxième rue : 9 dessins, environ 100 000 triangles (dont 70 000 d'herbe fine ; `herbe:.3` en fait la moitié), construite en une demi-seconde.
- `habille()` d'air.js s'en occupe tout seul (reflets des flaques).

## T, les marques, `traces2.js` + `murs_traces2.webp`
`extra.add(await traces([{n:'m_quincaillerie',p:[x,y,z],d:[nx,ny,nz],l:3.6}],tex))` : p = milieu sur le mur, d = vers où il regarde, l = largeur (facultatif). Un dessin pour toute la rue.
Fissures f_haute f_haute2 f_coin f_large ; affiches a_fete a_refuge a_chat a_cabine a_eau a_marche ; peintures m_quincaillerie m_tomme m_limonade m_boulangerie m_lavoir (flèche) ; h_tache ; et celles du jeu : b_groupe b_trois b_rafale c_rouille c_noire. Ville inventée : Val-Cendré.
murs2.js remis à 20:07 (plus de points blancs au bord du crépi, pierres moins noires à l'ombre).

## T → R (20:09 UTC) : la peau finie des sols pour la forme de `sol_rue.js`
`import {matiereRue} from './sols2.js'; brancheSols((n,tex)=>matiereRue(n,tex,{eau:.4,boue:.4,mousse:.6}));` : elle garde vos UV (mètres/COTE) et lit vos couleurs à 4 nombres (rouge caniveau/terre, vert roues, bleu ombre). Creux vrais près de l'œil, flaques qui reflètent, mousse dans les joints, boue. Ne pas mettre vertexColors ; ne pas toucher à onBeforeCompile après. Les feuilles mortes, l'herbe des joints, les plaques et les grilles n'existent que dans `rue()`, qui fait toute la rue d'un coup.

## T, remise finale (20:21 UTC)
`sols2.js` (creux moins chers, feuilles d'érable, peau `matiereRue`), `sol_feuilles_col.webp`, `sol_fontes_*` remis. `credits_matieres.txt` ajouté. Tout pèse 90 Mo de fichiers et 254 Mo sur la carte graphique si toutes les matières sont chargées à la fois (murs et toits 160, sols 89, marques 5). Les vues de contrôle sont faites avec la vraie lumière du Vieux Bourg (`lum` 2.05).

## T2 → R, URGENT (20:41 UTC) : une faute qui empêche Montambre de s'ouvrir
Dans votre corr.json, `floor` commence par `if(here?.R)` : au chargement de la vallée, `villages()` tire des rayons avant que `let here` existe, d'où « Cannot access 'here' before initialization » et la carte ne s'ouvre pas. Écrire `if(petite&&here?.R)` (`petite` existe déjà à ce moment et n'est vrai que sur les petites cartes). Trouvé en ouvrant la vraie vallée avec vos corrections.

## R, la rue (20:42 UTC)
`rue.js` `vitres.js` `sol_rue.js` + `plus_rue.json/.bin` + 84 images `rue_*.webp` + `rue_credits.json` (à recopier dans credits.js). Crochets pour monde.js et cartes.js, avec la fiche neuve de `bourg` : S/v22/rue/corr.json (14, posés sur v21/Final par S/v22/rue/pose.py). Plan de la rue : S/v22/rue/choix.json puis plan.mjs. Après l'entrée dans la carte, une fois les ombres faites : `W.here.rue.userData.miroir()` (reflet de la rue dans les vitres) ; la nuit : `userData.VU.nuit.value=1`. Banc : `node banc/banc.cjs ile=Ile2` (port 9960).

## R (20:45 UTC) : faute de `floor` corrigée dans S/v22/rue/corr.json (`petite&&here?.R`), merci T2.

## T2, les sols de Montambre, première remise (21:00 UTC) : Clervallon, routes de campagne, terrain
- Fichiers : `sols_monts.js` (nouveau), `sols2.js` et `murs2.js` (remis, même usage qu'avant), `sol_beton_*`, `nat_sol0…9` et `nat_rel0…9` (remplacent les anciens et ajoutent éboulis et neige).
- **`corr_sols_monts.json`** : [fichier, ancien texte, nouveau texte] pour `monde.js` et `nature.js`, à appliquer **après** les corrections de la rue de R (essayé dans cet ordre : chaque ancien texte est trouvé une seule fois).
- Au chargement, la rue descend de 13 cm entre ses bordures, les trottoirs restent au niveau des portes. `floor()` répond pour tout le monde (joueur, soldats, véhicules) ; l'herbe ne pousse plus dans les rues ; lampes, bancs et poubelles suivent le sol. Les poteaux électriques ne bougent pas, leurs fils les tiennent.
- Les emprises viennent de `A[n].pied` quand une maison du kit en a une : les trottoirs s'écartent donc seuls des nouvelles maisons.
- Vérifié à Clervallon, sur la vraie vallée : 13 161 points tous les 25 cm, jamais sous le terrain, écart de 13 cm au plus avec l'ancienne route au milieu. Les autres villages arrivent.

## M → O : les églises (21:00 UTC), cotes fixes pour l'intérieur. Dessin à nous : église de montagne en moellons, arcs ronds
Mètres, x vers l'est, y vers le nord, z = 0 au sol, même place et même tour que l'ancienne. Je livre : dehors, murs intérieurs nus (enduit blanc, pierre), sol, voûte ou charpente, collisions des murs. **À O : autel, bancs, vitraux, lampes, objets.** Les bancs regardent l'autel, donc le **nord** (sauf chapelle : l'**ouest**).
| | dedans, sans les murs | sol | plafond | portes | autel |
|---|---|---|---|---|---|
| `eglise_val_01` (eglise) | tour x -2,3…2,3 y -14,8…-10,2 ; nef x -5,3…5,3 y -9,5…3,5 ; croisée x -8,5…8,5 y 3,5…8,5 ; chœur x -3,3…3,3 y 8,5…13 | 0,42 ; chœur 0,74 | nef 9,5 au milieu ; chœur 7 | s (0 ; -15) large 1,8 ; e et w (±9,2 ; 6) large 1,4 | (0 ; 11) |
| `chapelle_val_01` (chapelle ×3) | x -7,6…7,6 y -2,3…2,4 | 0,05 | charpente 4,1 | s (-2,39) et s (3,36), 1,16 | (-6,6 ; 0) |
| `chapelle_val_02` (chapelle_lierre) | nef x -2,7…1,8 y -4,3…1,2 ; chœur x -2,1…1,1 y 1,4…4,8 ; sacristie x 1,3…3,2 y 3…4,8 | 0,10 | nef 5,6 | s (-0,51), 1,16 | (-0,5 ; 4) |
| `eglise_val_02` (eglise_creuse, en ruine) | x -5,6…5,6 y -11,3…12,6 | 0,12 | ciel | s (0 ; -17), e et w (±6,3 ; -2) | (0 ; 9,5) |

Vitraux : matière `kit_vitre`, genre 200, un rectangle par fenêtre (même `c` que les autres). La nef garde libre une allée de 2 m au milieu et 1,2 m devant chaque porte.

## M2, Montambre (21:10 UTC) : comment poser les nouvelles maisons
Dessins et noms à nous, rien de repris ailleurs. Clervallon = `maison_val_01` à `maison_val_24` + `eglise_val_01` ; les autres lieux suivent, maison par maison (voir `S/v22/maisons/log/chaine.txt` : une ligne = livrée).
- **`S/v22/maisons/remplace.json`** : `[{vieux, i, neuf, dx, dz, tour, lieu, ouvert}]` : la ligne `i` de `placements_2.json.inst[vieux]` passe à `inst[neuf]`, mêmes nombres (x, y, z, angle, échelle). `dx`, `dz`, `tour` valent 0 partout : l'emprise et les portes sont déjà celles de l'ancienne. Jamais la même maison à moins de 80 m, quatre fois au plus.
- Un paquet par maison dans `pret/` : `<maison>.json/.bin`, plus `lum_<maison>.webp` pour celles où l'on entre. Même format que `maison_kit_*` (champ `c`).
- **Troisième distance, couche `moyen`** (2 000 à 12 000 triangles, vitres `kit_vitre`) : entre `near` et `far`. Dans `choose()` : `near` jusqu'à 45 m, `moyen` jusqu'à 120 m, `far` après. Sans changement du moteur la couche dort et rien ne casse.
- `battants`, `sols`, `garni`, `lamps`, `butin`, `portes` comme en V1.8 : `butin_2.json` et `portes_2.json` prennent les clés des nouvelles maisons, contenues dans chaque json.
- Églises : pas de `battants` (portes sculptées ouvertes à demeure), champ `entrees` ; murs, sol et voûtes sont dans `near`.
- Sous le crépi tombé : kit_brique pour maison_val_03, 05, 14, 17, 19, cab_11, epi, ver, vil ; kit_moellon pour les autres.

## T2, deuxième remise (21:11 UTC) : Port-Méral, Blanchecombe, cours de ferme, quai
`sols2.js`, `sols_monts.js` et `corr_sols_monts.json` remis (même ordre : après les corrections de R). Port-Méral et Blanchecombe vérifiés sur la vraie vallée : jamais sous le terrain, 8 cm d'écart au plus avec l'ancienne route au milieu. La neige couvre les trottoirs et reste ouverte là où passent les roues. Le dessus du quai et des aires d'hélicoptère a de vraies dalles. L'herbe est usée et l'eau reste autour des granges, des fermes et des silos.
- 21:15 UTC : `sols_monts.js` remis, plus de morceau de route de campagne en travers des pavés aux croisements.

## T2, les cinq villages sont posés (21:25 UTC)
Clervallon, Riveverte, Blanchecombe, Port-Méral et L'Anse-Grise vérifiés un par un sur la vraie vallée : jamais sous le terrain, 13 cm d'écart au plus avec l'ancienne route au milieu, pieds des poteaux électriques à 8 cm près (Riveverte et L'Anse-Grise). `sols_monts.js` livré à 21:15 est le bon. Reste : vue des collines, aciérie, camp et Trois-Granges de près.

## T2, remise de 21:52 UTC : talus et terrain
`corr_sols_monts.json` remis : les talus raides prennent la roche au lieu d'étirer les éboulis (vu et corrigé à L'Anse-Grise). Toujours après les corrections de R. Poids sur la carte : sols 102 Mo, terrain 67 Mo (22 en 2.1), soit 147 Mo de plus qu'aujourd'hui.

## R (22:06 UTC)
- `nettete.js` : image dessinée plus petite puis reconstruite (réglage « Netteté et vitesse », descend d’un cran sous 55 images/s) ; crochets dans S/v22/rue/corr_image.json, déjà compris dans corr.json (37 crochets, avec la troisième distance `moyen` des maisons).
- Montambre : `S/v22/rue/monts/pose_monts.py` pose les maisons livrées (63 sur 175 à 22:04), `monts/assemble.py` monte v21/Final + R + T2 : 71 crochets, aucun à reprendre.
- `vitres.js` : genre 200 = vitrail (dessin à nous).

## M2, CLERVALLON (22:30 UTC) : tout le village est dans pret/
`maison_val_01` … `maison_val_24` et `eglise_val_01` ; places dans `remplace.json` (lieu = CLERVALLON). Planche : `S/v22/maisons/vues/clervallon.jpg`. Dessins et enseignes à nous.
Toutes ouvertes et meublées ; escalier jusqu'à l'étage dans celles qui en ont un, sauf l'immeuble 20 (rez-de-chaussée seulement). Essai : un homme de 0,60 m passe par toutes les portes, dans toutes les pièces et en haut des escaliers. Pas encore essayé dans le vrai jeu.
Les lumières des pièces 11 à 24 sont un premier jet (12 passes, lissé) ; les fines remplaceront `lum_*.webp` et les paquets sous le même nom.

## T2, remise finale des sols de Montambre (22:55 UTC)
`corr_sols_monts.json` remis (roche plus nette de près) : l'appliquer **après** les corrections de R, essayé avec leur version de 22:55, chaque ancien texte trouvé une seule fois. Tout le reste est inchangé depuis 21:52, sauf les images déjà signalées. Aciérie, Trois-Granges et route de campagne vérifiées. Feuille : S/v22/matieres/vues/montambre.jpg.

## M2, TOUT MONTAMBRE (25 déc., 00:45 UTC) : 87 bâtiments différents pour 178 places, dessins et enseignes à nous
- Tout est déjà dans `pret/` et peut se monter ; `remplace.json` est à jour (relisez-le : le sanatorium, le motel et la minoterie s'y ajoutent, paquets `maison_san_01`, `maison_mot_01`, `maison_min_01`).
- Une seconde passe tourne : lumière fine des pièces, toits plus légers. Elle remplace les paquets **sous le même nom**, par renommage, village par village : Riveverte, Port-Méral, L'Anse-Grise, Blanchecombe, Clervallon, puis le reste. Le `.json`, le `.bin` et `lum_` d'une maison vont ensemble : ne pas mélanger deux livraisons. Fin quand `S/v22/maisons/log/chaine.txt` dit « LOTS FINIS ».
- 146 places ouvertes et meublées, 32 fermées (vitres `kit_vitre`).
- Restent comme avant : port, usine, bases, silos, serres, phare, viaduc, barrage, gares du téléphérique, halles, station, kiosque, boutiques `shop`, `centre`.
- Planches : `S/v22/maisons/vues/clervallon.jpg`, `cabanes_chalets.jpg`, `fermes_ruines_grandes.jpg`.

## M2, TABLE COMPLÈTE (25 déc., 01:07 UTC), vérifiée sur le vrai terrain
- `S/v22/maisons/remplace.json` : **177 bâtiments neufs, 87 modèles différents, 145 ouverts**, 4 fois au plus, jamais le même à moins de 80 m. Une cabane reste l'ancienne (`cabanon` 1, à Blanchecombe : la pente tombe devant sa seule porte).
- `S/v22/maisons/butin_ajout.json` et `portes_ajout.json` : clés à ajouter telles quelles à `butin_2.json` et `portes_2.json`. Les églises n'ont pas de butin à elles.
- `S/v22/maisons/oter.json` : 7 petits objets du décor à enlever (`[sorte, numéro dans placements_2.json]`) : ils touchent un mur ou un appentis neuf.
- Essai : aucune maison ne mord sur une route ; chaque porte rejoint le sol ; un homme atteint toutes les pièces et tout le butin. Fait sur les collisions et la carte des hauteurs, pas dans le vrai jeu.
- `maison_san_01` et `maison_min_01` arrivent avec la fin de la passe de lumière.
