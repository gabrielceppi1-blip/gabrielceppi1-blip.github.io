# Multijoueur aux nouveaux graphismes, adresse cachée …/#g2 (S/v27/multi)
## L'idée
Un second programme (m2.js) est servi pour #m2 et #g2 ; jeu.js reste pareil à l'octet. #g2 = le jeu normal, menus compris ; sur chaque petite map, murs, sols, objets et décor restent, tandis que lumière, ciel, heure, pluie, herbe, lampes et ombres viennent de rendu.js.
- `neuf/g2.js` la recette : monte / quitte une map, ombres figées (copies qui ne servent qu'à la grande ombre), `clairs` (ombre au couchant et nuit plus lisibles), Escarmouche.
- `neuf/lieux_g2.js` ce qu'une map demande à part : `ciel` (Valbrune, Ligne 13 : longue nuit), `detail` (maps lourdes), `force`, `lampes`, et ESCMOUCHE.
- `neuf/numero.js` le numéro du ciel, envoyé avec la map (reseau.js, message « go »).
- Fabriquer : `DEV=1 python3 outils/lien.py` → S/web/g2. Pour un vrai lien : `python3 outils/lien.py <dossier du lien> <sources>` (même usage que moteur/outils/lien.py, qu'il remplace : il sert aussi #m2).
## À reporter
- rendu.js : `rendu_retouches.json`, 19 paires [avant, après] mot pour mot. Vérifié : 19 sur 19 sur v27/moteur, 18 sur 19 sur v27/tout du 26 déc. (la 19e, `on:`, à la main : y ajouter #g2). Dedans : lampes blanc chaud (0xffcd98 au lieu d'orange), arme et bras à un tiers de la lumière d'une lampe proche, `quitte`, `seul` / `derive` (ciel seul), `siens`, `tout`, `grand`, `points`, `garde`, `force`.
- Le jeu : corr.json, à partir de la ligne « import … g2.js » (les lignes d'avant sont celles de moteur).
## Essais
`VUES="nom|heure|temps|x,y ou A ou B|vers x,y,dz" MAPS=moulin,quai7 bash outils/lance.sh <nom> carte.cjs 5` ; programme d'aujourd'hui : `PRE=av_ HASH='#verif'` ; heure vide = celle du numéro. COMPTE=1 : triangles et dessins. Parties entières : partie.cjs avec VIDE=1. Attendre : outils/attends.sh <nom> 580. Même ciel pour un même numéro : node outils/ciel_pareil.mjs. Planche : vues/PLANCHE.jpg.
## Fini
- 18 maps de multi + Valbrune + Ligne 13 : tout le rendu, l'une après l'autre dans la même page, 0 erreur, 0 programme raté (log/s1, h1, p1, p2, z1, z9).
- Escarmouche (8 lieux) : leur lumière est cuite pour une heure ; ils ne prennent que le ciel et ses nuages qui bougent (log/e2, vues/P4.jpg).
- Parties contre bots jusqu'au bout : Moulin 3 fois, Cité 2 fois, Quai 7, Hameau, Fonderie ; 0 erreur (log/f1, f2). Valbrune : seulement la première manche.
- Retour à l'île depuis #g2 : même image qu'avant (vues/P6.jpg). #m2 marche encore (log/m2).
- Piège trouvé : derrière l'écran de chargement le jeu dessine une fois avec un pinceau vide (`pret`, jeu.js) ; un ciel réglé à ce moment donne des ombres noires. Corrigé dans g2.js (VRAI).
- Ultra puis Normal en pleine partie sur Le Moulin : marche, 1,3 à 1,6 M de triangles en Ultra (log/u1).
## Mesures (carte simulée : aucune vitesse réelle connue)
- Triangles et dessins par image en Normal, au pire des 4 vues : Moulin 0,90 M / 365 ; Quai 7 0,98 M / 439 ; Fonderie 0,94 M / 505 ; Gare 1,25 M / 526 ; Casse 1,23 M / 562 (1,48 M aujourd'hui) ; Cité 1,32 M / 732 ; Ruines 1,27 M / 720 ; Marché 1,38 M / 673 ; Hameau 1,24 M / 559 ; Bourg 1,50 M / 630 (1,48 M aujourd'hui) ; Valbrune environ 1,7 M / 1100 (1,77 M aujourd'hui).
- Une image sur 3,5 s redessine la grande ombre : 0,1 à 1,6 M de triangles en plus.
- Chargement, nos propres étapes : 0,1 à 1,8 s par map (processeur seul). Chronos entiers bruyants : log/t2 et t2_av.
## Reste
1. Un vrai PC : images par seconde, temps de chargement. 2. Deux ordinateurs : même ciel (le message est posé, jamais envoyé pour de vrai). 3. Passer sous 500 dessins (Marché, Cité, Ruines, Bourg, Valbrune) : ce sont les matières des maisons, déjà là aujourd'hui.
## Encore laid
Grands murs flous de près (Cité, Ruines) : à revoir en matières entières ; sol de La Fonderie uni ; sapins de Ligne 13 et de La Scierie à grosses palmes (déjà là, pas changés) ; monument de Valbrune presque noir ; phrases des maps qui disent une heure (La Cale « au petit jour », Valbrune « la nuit tombe ») alors que l'heure est tirée.
- 26 déc., 2e passe. PAGE MORTE à la 7e map : ce n’est pas le jeu, c’est le banc. Le noyau a tué Chrome faute de mémoire (dmesg, 08:16:16, la seconde même de h1.log) : la carte simulée range ses images en mémoire vive (5 Go au départ, 9 Go après 9 maps, matières entières). Mesuré map après map (outils/memoire.cjs, log/n2) : page 616 Mo puis 1 530 Mo, carte 2,1 puis 2,8 Go ; revenir sur une map déjà vue n’ajoute rien. Essais longs : RED=4.
- Étape 3 (26 déc.) : neuf/lots.js réunit tout ce qui porte la même matière en un seul dessin (Valbrune 1 020 puis 594, Cité 810 puis 590, 0 erreur : log/r1). neuf/matieres_g2.js : grain des maps Moulin et Fonderie, herbes au pied des murs, herbe jamais demandée où rien ne pousse. murs.js (par corr.json) : les murs aux images étirées reprennent du grain. À vérifier : même image avec et sans lots (#g2verifpieces).
- Mesuré (mêmes vues, 11 h, log/r2 et r2p) : lots ou pièces, même image (seuls bougent feuilles, herbe, soldats). Dessins par image en jeu : Valbrune 948 puis 563, Bourg 585 puis 447, Ruines 736 puis 497, Cité 726 puis 598. Triangles : Bourg 1,50 puis 1,13 M, Cité 1,32 puis 0,93 M.

- 27 déc. ORDRE : maps de zombies oubliées (Valbrune, Ligne 13), on ne touche plus à leurs réglages. Étape 5 (posé, à prouver) : murs.js, un mur de maison n'est plus jamais noir (uC, CLAIR, par corr.json) ; matieres_g2.js, sol de La Fonderie en dalles (DALLES) ; lots.js `etalee` + horloge.js (`etale`, `pose`) + g2.js : la grande ombre se dessine par morceaux d'environ 110 000 triangles, un par image, sur une seconde carte, puis on échange (`?etale=0` pour l'ancienne façon). Essais : outils/suite7.sh k (19 maps de près, coût, ombre étalée : log/ka à kd), log/son1 (Moulin, guetteur de sons).
