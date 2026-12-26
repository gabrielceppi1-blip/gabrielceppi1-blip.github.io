# DEDANS (V2.7) : sapins, matières du dedans, pièces remplies, parking. Dossier S/v27/dedans
## Pour l'équipe qui assemble (tout est déjà enchaîné dans `outils/essai_jeu.sh`, qui l'a fait sur une copie : lien d'essai S/web/m2d ; v27/tout n'est pas touché)
1. Programme : copier `neuf/dedans27.js` dans `code/`, passer `corr.json` ([fichier, avant, après], 7 retouches, trouvées une seule fois chacune dans le code de v27/tout du 26 déc., 8 h 27) EN DERNIER, puis esbuild.
2. Pièces : dans `donnees_m2.py`, mettre en tête de `DIRS` (après P) `v27/dedans/modeles/` et `v27/dedans/images/`. Mêmes noms que lieux2, 45 pièces. `immeuble_zinc_m4` et `immeuble_coin_m5` manquent EXPRÈS : garder celles de lieux2 (la marche n'y passait plus).
3. Sapins : pour `sapin_n1`, `n2`, `n3`, prendre la forme dans `modeles/sapins27.json/.bin` à la place de `plus_nature_a` (une ligne dans `extrait`, voir essai_jeu.sh). Images aux noms neufs `sapin27_*` : la première carte garde les siens.
4. Images : ajouter aux fichiers du lien tout ce que contient `images/` (11 `dd_*`, 6 `sapin27_*`, 3 Mo).
5. À REFAIRE après : les mesures `murs` et `mesure` (portes, coffres) et une partie de bots, car les arrêts des meubles ont changé. Murs, portes, butin : inchangés, mot pour mot ; places du butin et des coffres mesurés gardées libres.
## VAGUE 2 (en cours, 26 déc. après 10 h 15)
- `outils/plus_d.py` : moteur `Lieu` (lit la vraie matière de la pièce, pose par calcul, garde portes, escaliers, butin et 1 m de passage) + halls, couloirs, greniers, îlots, parking. `outils/lieux_d.py` : château, stade, chapelle. Branchés dans `batir27.py` (fabrique aussi `chateau_*`, `stade_*`, `cimetiere`).
- Tout reconstruire : `outils/tout_p.sh <dossier> <journal> [vite]` puis `bilan_p.py <journal>.bat`. Butin remis d'origine par `butin_d.py`.
- FAUTE TROUVÉE : dans immeuble_zinc et immeuble_coin, tout ce qui était ajouté se posait 1,15 m à côté (décalage de `tours.py`) : corrigé, d'où le butin bouché. `blocages.json` vidé (ancien dans essai/blocages_avant.json).
- FAUTE TROUVÉE : dans le jeu, les meubles `garni` des étages des tours (`_m0`, `_m2`…) arrêtaient les gens sans être dessinés : corrigé dans `corr.json` (ile_m2.js, `garnis`).
- La porte arrière d'immeuble_coin n'est PAS bouchée : passage libre de 1,20 m sur 2,25 m (vérifié sur la matière) ; le contrôle la rate car sa grille tombe à 0,416 m pour une limite de 0,40.
- Légèreté : `neuf/meubles27.js` (listes légères, fait par `essai/leger.mjs`) + `neuf/garnir27.js` ; à copier dans code/ avec `dedans27.js`.

## Fait
- SAPINS : épicéa (8 842 triangles de près, 620, 2), grand sapin (9 646, 678, 2), jeune sapin (6 018, 462, 2). Neige : retouche dans `ile_m2.js`, au-dessus de 40 à 49 m. `sapin_pin` pas refait.
- MATIÈRES : `ind_d_*` (plâtre, 4 papiers, parquet, chevron, plancher, 2 carreaux, faïence, laque) posées par `outils/base_d.py > matieres` sur les pièces de lieux2 ; vieilles maisons : table `N` de `dedans27.js` (25 matières remplacées d'un coup).
- PIÈCES : `base_d.py > finit`, 9 sortes d'ensembles ; rideaux, livres, miroirs, tapis, 9 sièges et 3 fauteuils tirés au sort. Salles de plus de 5 m2 : 221 sur 282 avaient plus de la moitié du sol nu, il en reste 119 (62 au-dessus de 60 %).
- PARKING : 36 lampes au lieu de 21 (plus fortes), béton remplacé par du clair, piliers peints à la couleur de l'étage.
- Poids : modeles 33 Mo au lieu de 30 pour lieux2 (qui a plus de pièces), images 3 Mo.
## Contrôles (`outils/tout_d.sh`, `repare.py`, `controle27.py`)
Portes et escaliers franchis partout, sauf la porte de derrière d'immeuble_coin (déjà signalée dans lieux2). Butin atteint partout sauf 1 sur 42 dans immeuble_coin (-8.91, -2.24, 4.2). `blocages.json` : salles qui ont repris leurs meubles d'origine. Passage de 1 m : 31 salles sur 282 n'en ont pas la place (0,62 à 0,84 m).
En jeu (page lente, sans carte graphique) : 7 vues, 402 programmes, 0 raté, 0 erreur.
## Pas vérifié / défauts
- Fluidité : les meubles d'une maison passent d'environ 23 000 à 55 000 triangles (pavillon_1 : 22 700 à 58 700), Belvédère 186 000 tous étages dessinés. À mesurer ; si trop lourd, raccourcir les listes de `finit`.
- Pas de partie de bots, pas de tir, pas de marche en jeu dans les pièces remplies. Vues en jeu faites avant les toutes dernières pièces réparées.
- Château, stade, cimetière (v27/lieux) : pas remeublés. Leurs salles nues ne sont pas comptées. Vieilles maisons : matières seulement, pas de meubles.
- En jeu, un tapis rouge tire sur le violet et les meubles sombres sur le bleu ; l'escalier d'une vieille maison reste brun-rouge foncé ; murs du parking très blancs. Sapins de haute montagne très givrés, à regarder de plus près.
- Greniers, clochers, halls et couloirs des tours restent les plus nus.
## Refaire
`cd outils; ./tout_d.sh "<pièces>" "<lieux>"` · `python3 repare.py <lieux>` · `python3 butin_d.py` · `python3 sapins.py; ./py.sh vue_sapins.py loin` · `python3 images_d.py` (demande telecharge/, repris par `prend.py`) · `bash essai_jeu.sh`.
## Sources
Poly Haven, CC0 : Fir Sapling Medium (brindilles), Laminate Floor 02, Herringbone Parquet, Hinoki Planks. Papiers, plâtre, carreaux, faïence : dessinés par nous. Meubles : ceux du jeu.
