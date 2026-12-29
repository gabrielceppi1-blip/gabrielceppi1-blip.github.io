# LES DÉTAILS (29 déc.) : posés sur une copie de la map (tout31), pas en ligne, pas essayés dans le jeu
1. **Poser** : `details` dans la liste de `final/pose_lieux.py`, APRÈS tous les lieux, le transport, les routes et le mobilier. Seul, depuis `donnees/` : `bash ../../rue29/donnees/py.sh pose.py <pret> <data>` (3 min). Relançable : il ôte d'abord ses objets.
2. **Ce qu'il écrit** : `m2_carte.json` (objets `dt_*`, plus des objets déjà dans la map, notés sous `details31` pour pouvoir les ôter), `m2_paquets.json`, `m2_jeu.json` (liens de bots coupés, notés sous `details31_liens`), `fichiers.json`.
3. **Fichiers** : `coins.py` (les coins de vie, la matière des murets, les pièces : c'est là qu'on change le contenu), `pose.py` (où), `fab_dt.py` (murets, façades, sol), `table_dt.py` + `convertit_dt.py` (vrais modèles ; les téléchargements sont effacés, `prend_dt.py` a besoin de `essai/ch/choix_dt.json`, effacé aussi : liens dans CREDITS_AJOUT.txt).
4. **Murets** : modules de 2 m, trois tracés : suite d'une façade avec retour, jardin devant une façade, bord droit d'un trottoir. Ouverture là où une porte ou un objet gêne.
5. **Bots** : les liens forment un filet serré dans les cours ; on évite les points (45 cm) et on coupe un lien seulement s'il reste un détour court. 23 groupes avant, 23 après.
6. **Contrôles** : `etat_dt.sh`, `essai.sh` (deux poses), `flotte.sh` puis `flotte_nous.py`. `refus.json` : objets trouvés en l'air, laissés dehors. À refaire (l'effacer, relancer) si un lieu change.
7. **Interdit de poser** : 60 m autour de (320, -130), 110 m autour de (290, 330), rail, rivière, pelouse du stade.
8. **Il manque** : murets à LE KIOSQUE et LE PONT CASSÉ ; LES TUYAUX, LE PONT CASSÉ et LE KIOSQUE presque vides ; grands vides restants dans `compte.txt` (« après »).
9. **Pas fait** : volets, plaques, traces d'eau, grilles d'arbre, meubles de l'étage (seulement ce que `DEDANS` liste).
10. **Distance de disparition** (90 m, murets 220 m) : PAS réglée, à vérifier dans le programme.
11. Des piliers en pente ont le pied enterré de 45 à 57 cm : voulu, flotte.py les signale « ENFONCE ».
12. **Photos** : `essai/v1.jpg`, `v2.jpg`, `v3.jpg` (avant à gauche, après à droite), `essai/plan.jpg` (vu du ciel, ancien tracé).
