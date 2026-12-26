# Systèmes de jeu de MONTAMBRE 2 (relais du 26 déc.). S=/tmp/claude-0/s/676820219990/scratchpad ; J=S/v27/jeu ; on n'écrit que dans J
## L'idée
La page se recharge avec `localStorage.cz_ile='3'` ; `neuf/m2j_base.js` dit alors `M2=true`, les fichiers `m2_*` prennent les noms simples (`prend`), les tailles changent (DEMI 768). `ILE` reste 2 (même moteur que Montambre), `ICI` vaut 3. `M2=false` : les corrections ne remplacent que des nombres par des noms de même valeur (PAS ENCORE ESSAYÉ en page, voir Reste 1).
## Fichiers
- `corr.json` : 77 textes, ÉCRIT par `outils/fais_corr.py` (modifier la liste R là, jamais corr.json). Trouvés une fois dans Final26, aussi après moteur/corr.json, aussi dans lancement/Code : 0 raté.
- `neuf/` : `m2j_base` (M2, OUVERTE=false à mettre true le jour J, PHASES2, SOL2, CIEL2) ; `m2j_zone` (contour, cercles, fins2, avion, limite) ; `m2j_horaire` + `m2j_train` (copie de train.js, à refaire à la main s'il change) ; `m2j_tyro` ; `m2j_chemins` (bots : routes `loin`, postes `S`, sommets `tient`) ; `m2j_carte` (noms, avion, marque de saut) ; `m2j_choix`.
- `data/` : `m2_placements.json` (ce que le jeu appelle PL) et `m2_hauteur.bin` par `outils/donnees.py` (à relancer quand v27/carte/pret change, et après `mesure`) ; `m2_plan.webp` (2048, x et y de -768,5 à 768,5, sans les mots) par `outils/plan_carte.py` ; `m2_lieux.json` (portes et coffres mesurés).
- Refaire le dessin de la carte : `essai/plan_nu` (copie de plan/outils, sans les mots) ; y recopier d'abord `plan/outils/lib` (enlevé, trop gros), puis `NODE_PATH=/opt/node22/lib/node_modules python3 dessin.py`.
- `essai/` n'est PAS à livrer : `corr_sol.py` = sol simple (monde.js en 1537) + 67 modèles en boîtes. Il peut servir d'exemple à la carte.
## Lancer
- `bash outils/verif.sh` (5 s, sans page).
- `python3 outils/fais_corr.py && python3 essai/monte.py` puis `(bash outils/page.sh <nom> <étapes> 5 &)` puis `bash outils/attends.sh <nom>.log 580`. Étapes (outils/etapes) : menu, voies (train, tyroliennes), bots (chemins, écrasé, sommets), br59 (partie entière), mesure. Dessiné : `VIDE= PHOTO=<dossier>`. Sans la map 2 : `SANSM2=1 HASH=`. Une page prend 1 à 2 min une fois son tour venu.
## Vérifié
- Sans page : 1000 zones tirées, 0 dans la mer, 0 sur une falaise, 0 hors du cercle d'avant, mur 8,1 m/s au plus ; 140 places de fin, les 15 quartiers en ont ; 500 avions, au moins 990 m d'île.
- Page aveugle, sol simple : partie entière à 59 bots (journal a3, avant les 3 dernières corrections : TY et G2 visibles, `chasse`) : 0 erreur, 0 bot bloqué, 1,1 à 1,9 ms par pas, atterris dans 11 quartiers + 6 ailleurs, 4 postes pris, bots qui nagent.
- Journal a6 (état actuel) : 210 trajets de quartier à quartier sur 210, 0,3 ms ; un bot monte à l'Aiguille et un au Piton par la tyrolienne, y restent, redescendent ; train : tour de 341 s, 8 gares, 8 s d'arrêt, deux tours avec quelqu'un sur le toit ; sur la voie : -65 de vie et rejeté à 5 m, 3 fois sur 3 ; tir au pistolet accroché, puis lâcher.
- Tyroliennes (a6) : 8 lignes, 10 trajets sur 10 (les deux qui montent, aussi au retour), arrivée debout au bout.
- Choix « Montambre / Montambre 2 » présent dans l'écran du Battle Royale avec #m2 (a2). Le clic qui change de map : pas essayé.
## Reste, dans l'ordre
1. ANCIENNE MAP : `SANSM2=1 HASH= bash outils/page.sh m1 br59 5` ; comparer erreurs et ms avec la 2. L'étape lit `PL.quartiers` (outils/etapes/br59.cjs, ligne « départ » et boucle `q.vuq`) : mettre `?? []`.
2. Refaire `br59` avec l'état actuel.
3. DESSINÉ, rien n'a été regardé : train, câbles et moteurs, mini-carte, grande carte (avion, noms, marque), nom du quartier (`annonce`), menu (`m2j_choix`), mains quand on est accroché.
4. Le clic sur le choix : `iles.js va()` recharge la page ; retour sur l'autre map, et invité qui suit l'hôte (`reseau.js` compare `ile`).
5. À DEUX PAGES : rien d'essayé. Le train passe par `tr` (get s / set s, fin de m2j_train.js), le ciel par `TR.ciel`, l'avion par `planeOf` ; zone et coffres : réseau d'origine.
6. Train : un bot ne monte jamais dessus ; butin du train (`TR.start`) posé seulement à chaque tour fini, rien au premier.
7. Tyrolienne vue par les autres joueurs : rien d'envoyé de spécial.
8. Règle du butin : elle est celle du jeu (coffres_places.js) ; compte par quartier pas vérifié. Dans l'essai 155 coffres, 28 dorés, 71 maisons à portes, car beaucoup de modèles manquent.
9. `mesure` à relancer quand les modèles neufs sont dans le lien, puis donnees.py : 44 modèles mesurés sur 103, 14 avec portes, 10 avec coffres. Douteux : maison_eta_11 (0 m²), caserne_ind_1 et mirador_ind (0 porte).
## Défauts vus, à régler par la CARTE
- Rochers sur la voie : `rocher_1` (-136, 184) et `rocher_3` (-451, -213) ; ce sont les 2 seuls endroits où l'on tombe du toit du train.
- Tunnels : clé de voûte à 5,45 m du rail (ouvrages27.js, `mu` + `ha`, ligne 48) ; toit des wagons couverts à 5,11 m, tête du joueur vers 6,9 m. Il faut 7,2 m, sinon on est balayé du toit. Pas essayé : le sol simple n'a pas de voûte.
- Tyroliennes de Vertige : hauteurs de m2_jeu 10 à 12 m trop basses (immeubles posés à z 9,93, plan à 0). `ajuste()` de m2j_tyro.js remet chaque bout à 3,3 m au-dessus de ce qu'il trouve dessous ; à revoir sur les vrais toits.
- Poste « Donjon » : aucun chemin à pied (château en boîte dans l'essai).
- 468 points du filet des routes sur 3364 sont écartés (mur ou coupé) ; tous les quartiers restent reliés.
## À fournir
- CARTE : `m2_placements.json` de même forme (rail.passages, zone.etapes, quartiers, or27, portes_m, coffres_m en plus de m2_jeu + inst), W.terrain, W.floor (ponts, viaduc, tunnels), W.niveau (lac à 9), W.solids sur 1537 m.
- MOTEUR : `RN.on` = `M2` (et non la fin de l'adresse seule) ; index.html doit choisir m2.js si `sessionStorage.cz_m2==='1' && localStorage.cz_ile==='3'` ou `#m2` (une invitation remplace l'adresse par #ami=) ; heure et météo tirées de `CIEL2.graine` et `CIEL2.t0` (m2j_base).
- LIEN : `m2_placements.json`, `m2_hauteur.bin`, `m2_plan.webp` dans la liste, demandés seulement par la map 2 (7e valeur = 1).
