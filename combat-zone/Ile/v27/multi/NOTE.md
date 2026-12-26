# Multijoueur aux nouveaux graphismes, adresse cachée …/#g2 (S/v27/multi)
## L'idée
Second programme (m2.js) servi pour #m2 et #g2 ; jeu.js inchangé. #g2 = le jeu normal, menus compris ; chaque petite map garde murs, sols, objets, décor ; lumière, ciel, heure, pluie, herbe, ombres viennent de rendu.js.
- `neuf/g2.js` la recette (monte, quitte, ombres figées, numéro du ciel) ; `neuf/lieux_g2.js` ce qu'une map demande à part, et où sont ses lampes.
- Fabriquer : `DEV=1 python3 outils/lien.py` → S/web/g2. Pour un vrai lien : `python3 outils/lien.py <dossier> <sources>`.
- Retouches de rendu.js à reporter, mot pour mot [avant, après] : `rendu_retouches.json`. Retouches du jeu en plus de moteur/corr.json : les dernières de corr.json (à partir de « import … g2.js »).
- Essai : `VUES="nom|heure|temps|x,y|vers x,y,dz" MAPS=moulin,quai7 bash outils/lance.sh <nom> carte.cjs 5` ; avec le programme d'aujourd'hui : `PRE=av_ HASH='#verif'`. Attendre : outils/attends.sh.
## État
- Le Moulin marche (log/a1.log) : 0 erreur, 281 programmes 0 raté, 1,09 à 1,21 M de triangles, 368 à 547 dessins. Planche vues/P1.jpg.
- Les 20 maps (18 multi + Valbrune, Ligne 13) marchent et s'enchaînent dans la même page : log/s1.log, planche vues/P2.jpg ; 0 erreur, 0 programme raté.
- Escarmouche (8 lieux) : leur lumière est cuite pour une heure ; ils ne prennent que le ciel et ses nuages (ESCMOUCHE dans lieux_g2.js), planche vues/P4.jpg.
- Ombre au couchant et nuit éclaircies (clairs, g2.js). Maps lourdes : `detail` dans lieux_g2.js.
- Numéro du ciel : neuf/numero.js, envoyé avec la map (reseau.js, message « go »). Jamais essayé à deux ordinateurs.
