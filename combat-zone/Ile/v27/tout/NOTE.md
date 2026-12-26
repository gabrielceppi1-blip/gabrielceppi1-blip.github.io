# TOUT : Montambre 2 jouable à l'adresse cachée …/#m2 (26 déc.). S = /tmp/claude-0/s/676820219990/scratchpad ; T = S/v27/tout ; on n'écrit que dans T
## Poser sur le vrai lien (rien n'est en ligne)
`python3 S/v27/tout/outils/lien.py <dossier du lien fini>` : 5 s, refaisable. Ajoute m2.js (4,8 Mo, 1,4 compressé), 157 fichiers dans f/ (**69,2 Mo**, demandés seulement par la map 2), réécrit f/liste.json et index.html (qui demande m2.js si l'adresse finit par #m2 ou si l'onglet est déjà venu par là). jeu.js n'est pas touché : contrôlé à l'octet. Sans dossier : lien d'essai complet S/web/m2 (http://127.0.0.1:8761/m2/#m2), fait et essayé.
## Refaire
1. Nouvelle île : `cp S/v27/carte/pret/* pret/ ; cp S/v27/carte/neuf/*.js S/v27/carte/outils/corr27.json carte_neuf/`.
2. `python3 outils/donnees_m2.py` (données, 20 s). Si un MODÈLE a changé : effacer data/m2_murs.*, donnees_m2.py, lien.py, `AVANT="window.M2_MESURE=1;window.M2_VIDE=1" bash outils/page.sh murs murs,mesure 5`, puis donnees_m2.py.
3. `DEV=1 python3 outils/monte.py` (programme : Final26 + beauté + moteur 23 + jeu 77 + tir 20 + carte + outils/corr_tout.py ; une correction introuvable arrête tout) puis `python3 outils/lien.py`.
4. Essais : `bash outils/page.sh <nom> <étapes> 6` puis `bash outils/attends.sh <nom>.log 500`. Étapes (outils/etapes) : br59, minute (JEUX=), voies (train, tyroliennes), preuves (étages, coffre, pick-up), saccades, choix, nan, variantes ; dessiné `VIDE= PHOTO=<dossier>` : br_vues (QUOI=), vues (VUES=).
## Fichiers de neuf/
`ile_m2.js` L'ÎLE dans le jeu (sol, eaux, murs, portes, foules, modèles qui vont et viennent : `ILE.approche`, `prepare`) ; `m2.js` heure, météo, passage vers les petites maps, touche F8 = compteur ; `rendu.js` (suis : ombre et ciel ouvert qui suivent l'œil, vue d'avion) ; `kit.js`, `foule.js`, `horloge.js` retouchés ; `m2j_*` jeu ; `tir_recul.js` tir.
## Prouvé
- Dernier programme, celui du lien d essai (réduit, voies et tunnels de la carte de 10:30) : partie entière de 59 bots 0 erreur (log/d2) et avion, pont, train dessinés, 385 programmes, 0 raté (log/d1).
- Trois parties entières à 59 bots, de l'avion au dernier bot mort, page aveugle : 0 erreur, 0 bot bloqué, 3 ms par pas, 319 coffres dont 36 dorés (log/z1, s1 : île finie ; j1 : île d'avant). Le joueur d'essai est protégé (vie remise à 100, ramené dans le cercle) : il ne gagne pas en se battant, et l'écran de victoire n'a pas été regardé. z1 date d'avant la dernière retouche (plantes en pot, kit.js). En dessiné : avion, chute, voile, train, tyrolienne, pont, étage, nuit, pluie (log/q6, fin ; vues/PLANCHE.jpg), 389 programmes, 0 raté.
- Tour de train complet debout sur un wagon plat ; 10 tyroliennes sur 10 ; 10 bâtiments sur 13 montés à pied (pas le logis du château, ni maison_kit_05, ni le phare) ; coffre ouvert ; pick-up sur 2 ponts (log/j1, t1, p1).
- Avec m2.js : ancienne Montambre et Quai 7, 1 min chacun, 0 erreur (log/z2) ; Quai 7 depuis la map 2 (log/z1) ; clic Montambre 2 > Montambre > Montambre 2 (log/x2).
- Boucle sans fin de `sight` : un pas de temps à peine négatif (première image plus vieille que l'horloge) rend la place des bots « pas un nombre ». Corrigé dans tick ici. LE JEU EN LIGNE A LE MÊME CALCUL (jeu.js, loop : `dt=Math.min(.05,(now-last)/1000)`, tick) : à corriger aussi là-bas.
- Chargement, du clic à l'avion : 26 à 35 s sur la machine d'essai sans carte graphique et partagée (47 au départ). Après : arbres entiers, maisons du plus proche au plus loin.
## Pas vérifié, défauts
- Aucun vrai PC : ni images par seconde, ni 20 s de chargement, ni mémoire. Au sol à midi 440 à 1070 dessins et 1 à 2,2 M de triangles : lourd de nuit à Vertige.
- Une saccade à l'arrivée au sol : 17 s au début, 3,6 s maintenant sur la machine d'essai (programmes graphiques) ; à mesurer sur un vrai PC (F8 : pire image).
- Multi à deux pages sur la map 2, zombies sur la map 2 : pas essayés.
- Toit d'un wagon couvert (5,1 m) dans un tunnel (voûte à 5,45) : la tête passe dans la roche. Logis du château, maison_kit_05, phare : aucun étage atteint à pied dans le calcul, cause pas cherchée.
- Trajets des bots de centre à centre : 174 trouvés sur 210 (île d'avant), surtout Coude-à-Coude ; cause pas cherchée, aucun bot bloqué en partie. Dans l'essai fait exprès, le bot n'est pas monté à l'Aiguille ; en partie, un y a tenu poste (log/k1).
- LG6 (lance-grenades) : son programme graphique échouait (deux `uF`), corrigé ici (murs.js, SKIP) ; à vérifier dans le jeu en ligne.
