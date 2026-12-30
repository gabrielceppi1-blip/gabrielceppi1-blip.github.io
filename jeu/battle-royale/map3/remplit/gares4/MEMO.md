# GARES4 : mémo (30 déc., FINI hors jeu)
1. **Branchement, dans l'ordre** : terrain de `train` (`taille`), puis `terrasses4.terrasse(H, W)` UNE fois sur le terrain neuf (ou `python terrasses4.py <sol_neuf.npz> <m2_reseau.json>`) ; `kit/ajoute.py <pret> <data>` (37 modèles g4_) ; enterrer `a_oter.json` ; `pose_gares4.pose(X)` en dernier (6 à 12 s) ; `coffres.json` (caisses voulues : 1 par gare à l'étage, 1 par wagon ouvert).
2. `remplit/pose.py` : ajouter `gares4` à sa liste ; il lit `gares4/a_oter.json` tout seul. Ce fichier contient des RANGS : le refaire (`essai.py`) si la map de départ change.
3. Fichiers : `voie4.py` (ligne en mètre / écart), `terrasses4.py` (table GARES : côté, quai, bâtiment, hauteur de cour), `pose_gares4.py` (table SC : la scène de chaque lieu), `kit/fab_g4.py`, `essai.py` (copie + terrain simulé ; `TERRAIN=fichier.npz` pour le vrai), `controle_g4.py` (0 attendu), `voir_g4.py x.jpg [place]` (p0.jpg = kit, p1.jpg = en place). Tout par `./r.sh`.
4. Repères : gares, z=0 dessus du quai = ligne.json + 0,9, la voie vers -y ; tunnel, z=0 = ligne.json ; ce qui roule : + 0,33.
5. **Quand le terrain de `train` est prêt** : `TERRAIN=… ./r.sh essai.py` puis `./r.sh controle_g4.py`. Message « ATTENTION … cour » = la terrasse n'a pas été appelée.
6. Piège : gabarit 5 x 5,6 m impossible dans la voûte brute de `train` (5,9 x 6,0 en arc) : libre 5,35 m jusqu'à 3,4 m, clé à 5,68 m. La loco (3,4 x 4,7) passe.
7. Piège : BONNE-AFFAIRE, l'arrêt au mètre 993 est sur le passage p64 ; quai de 997 à 1047, arrêt conseillé 1022 (`POUR_TRAIN.md`).
8. Pas prouvé : rien vu dans le jeu ; terrain simulé, pas celui de `train` ; devant des modèles déjà là (étals, bancs, taxi) déduit ; bots pas recalculés ; allure des vitres et des tuiles.
9. Manque : passerelle (des planches à la place), wagon de ravitaillement de FORT-SILENCE (il bloquerait la voie unique), réseau des bots dans les gares.
10. `essai/` (77 Mo) : copies d'essai, à effacer quand le contrôle sur le vrai terrain est passé.
