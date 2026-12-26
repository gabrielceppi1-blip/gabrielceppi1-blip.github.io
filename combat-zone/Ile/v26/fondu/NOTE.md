# FONDU des maisons (passage près / moyen / loin). 26 déc. PAS PRÊT À PRENDRE : un défaut vu, non réparé (plus bas)
corr.json (39 textes, faits par corr_fondu.py) + neuf/fondu.js + neuf/teintes_niveaux.js. S'applique à Final26 avec Valbrune et toutes les autres parties (essai de 01:25 : 0 à reprendre).
## Ce que ça fait
- Dernier septième de la distance : points tramés, un modèle ou l'autre à chaque point, jamais les deux. Pas de marge à part : le mélange ne dépend que de la distance. Distances selon le champ de vision et la hauteur de l'écran.
- Aussi écrit pour : arbres, objets, clôtures, meubles, portes, voitures, train, petites choses des rues. L'herbe fondait déjà.
- Couleur de chaque partie des modèles moyens et lointains ramenée à celle du proche. Téléphone : pas de fondu, pas de couleurs changées.
## Prouvé (page dessinée ici, base d'avant Valbrune, carte réduite à ce qui entoure trois maisons)
- Marche de 90 à 20 m, une image tous les 2 m, trois maisons : images dans vues/avant et vues/apres. bou_11 regardée des deux côtés : avant, toit et fenêtres changent d'un coup entre 48 et 46 m ; après, peu à peu de 44 à 38 m. cha_03 et ron_03 regardées après seulement.
- Triangles -1 à -3 %, appels de dessin -1 à +2 % sur ces marches.
- Écart de couleur au modèle proche (sur 255) : moyens 2,3 (pire 10), lointains 2,6 (pire 24). Après correction : 0,2 et 0,5 PAR LE CALCUL, pas redessiné. Mesuré avant Valbrune.
## Défaut
- ron_03, de 68 à 60 m : un grillage tramé apparaît devant la maison, absent « avant » (vues/ron.jpg). Cause inconnue. outils/etapes/qui.cjs cherche quel objet le dessine ; sa sortie, si elle existe : log/qui.out.
## Pas prouvé
- Le chiffre demandé (plus grand saut entre deux images) ne baisse presque pas : bou_11 17,5 → 16,8 ; cha_03 19,2 → 16,6 au passage ; ron_03 18,7 → 15,6 au passage mais 23,4 à cause du grillage. La trame compte comme du changement.
- Coût des points jetés sur une vraie carte ; moyen → loin vers 120 m ; lunette ; voitures, arbres, portes, train, rues ; petites cartes, zombies, téléphone ; trame avec « Équilibré ».
- Relief du sol : change encore d'un coup (44 et 110 m), pas touché.
- 98 parties de modèles moyens ou lointains rendent des points « pas un nombre » (kit_planches, kit_zinc…) ; seules les directions nulles sont réparées.
## Finir
cd $S/v26/fluide ; bash outils/base.sh ; rm -rf ../fondu/base ; cp -r base26 ../fondu/base
cd ../fondu ; python3 corr_fondu.py ; python3 outils/fab.py corr.json   (→ neuf.dev.js)
cd ../fluide ; bash outils/file.sh 5 file2.txt   (qui.cjs) ; bash outils/file.sh 6 file3.txt   (les deux marches)
python3 ../fondu/outils/serie.py ../fondu/vues/avant ../fondu/vues/apres ; python3 ../fondu/outils/planche.py ../fondu/vues/apres maison_ron_03 x.jpg 68 66 64 62 60 58
Couleurs à refaire si les modèles changent : file5.txt (essai.dev.js : OUT=essai.dev.js SRC=src_essai python3 outils/fab.py corr.json essai.json), puis python3 outils/teintes.py log/teintes.json ecrit
