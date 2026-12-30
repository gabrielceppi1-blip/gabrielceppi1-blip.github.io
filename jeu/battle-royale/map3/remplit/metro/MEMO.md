# METRO : memo (30 dec., FINI hors jeu, rien vu en jeu)
1. Etape 1 = OUI, petit code. La hauteur du sol passe par UNE fonction (`plancher`, ile_m2.js) : regle « sous terre » ; trou du terrain dessine = triangles retires (terrain27.js, seulement a moins de 85 m, plus loin la terre est pleine).
2. Ligne : station A (63.7,186.5) SANG-FROID <-> station B a 160 m, cap 148.3, PLEIN-PHARE ; rails z 10.9, quai +0.9 ; 8 troncons de 15 m ; rame de 2 voitures ; 2 sorties par station + 1 de secours. Tous les chiffres dans `plan_mt.py`.
3. Ordre : `fab_mt.py` (kit) -> `pose_metro.py` seul (ecrit coffres.json, cours.json) -> `kit/ajoute.py <pret> <data>` -> `metro` dans SEULS de `remplit/pose.py` -> `code/pose_code.py <jeu/>`. `cours.json` : a joindre a ceux de scenes et chantiers (enleve l'herbe des bouches).
4. Carte : `souterrains` [x,y,cos,sin,u0,v0,u1,v1,bas,haut], `trous` [ligne*2561+colonne]. Sans le code, on tombe sur le terrain au-dessus des escaliers : poser la map ET le code ensemble.
5. Controles : `verifie.py` (marche, balles, terre), `libre.py` (obstacles, route), `code/essai.mjs` (regle et trou avec le vrai texte des modules), `voir.py` (image sans navigateur : vue.jpg).
6. Bots : ne descendent pas. ia.js n'a qu'un etage par case de 2 m ; il faudrait un 2e etage dans la grille (comme nav_esc.js des petites maps). Les bouches sont des blocs pour eux.
7. Pas fait : son etouffe. Pas prouve : lumiere, pluie, grenades, accroupi, camera de dos, telephone.
8. Pieges : modeles `mt_` (pas `entrepot_`) ; hall et bouche separes pour la grille des bots ; le visualiseur batir/vue/photo.cjs ouvre un navigateur : ne pas s'en servir. Si la map change : refaire essai/, raster.py, libre.py.
