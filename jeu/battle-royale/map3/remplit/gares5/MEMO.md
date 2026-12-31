# GARES 5 : mémo (30 déc., 16 h)
1. **BOTTE-D'OR** : 9 arbres, un camion, des tubes et 2 rochers étaient sur le quai et dans la cour ; un chêne dans la gare de TÔLE-FROIDE. Cause : `a_oter.json` (places périmées). Réparé : `pose_gares4.degage` calcule l'emprise sur la map du moment.
2. **GARE-MINUIT** a bien un quai de 110 m des deux côtés, au niveau des portes. Réparé : un morceau de quai 70 cm trop haut (mètre 1669, `pose_gares4.py`) et 20 garde-corps qui sortaient du quai devant le train (`train/terrain.py`, `murs`).
3. **FORT-SILENCE** : le talus de la route nord mange la cour. Château d'eau et tente ôtés (à cheval sur la pente), vélos déplacés, planches de la voie remblayées (trou de 1,1 m, `terrasses4.zones`), 2 lampadaires ôtés du chemin.
4. **Voie morte** : le poste d'aiguillage se pose maintenant AVANT les wagons (il n'a que 6 places, les wagons lui prenaient la sienne) : poste, 2 wagons ouverts, 3 fermés, draisine.
5. Chaises des 8 gares tournées vers la table et le bureau (elles leur tournaient le dos).
6. Chemins « 36 % » : ce n'est que le bord du talus sur 2 m (70 cm) ; le reste est doux. Rien changé.
7. **Bouches de tunnel** bouchées par la terre de 85 à 205 m : visible surtout à la sortie 2258 (454 points sur 571 autour de la voie), un peu à 2140 et 928, jamais à 780. Parade d'une ligne, essayée hors jeu, PAS posée : `python3 trou/applique.py …/code/terrain27.js`.
8. Outils : `lance.sh NOM p0c 'm670>780'` (vues : gare p/b/w + rang + c ou d ; `mA>B` = sur la voie), `audit.py` (intrus dans les gares), `minuit.py`, `bouches.py`, `coupe.py` ; fichiers d'avant dans `sauve/`.
9. Piège : la 1re vue de `vite.cjs` sort noire (2 fois sur 2), et le dernier lancement a été tué faute de mémoire avec 4 vues : 2 vues par lancement.
10. **Vu en jeu, 3 photos seulement** (map d'avant réparation) : cours de VENT-DEBOUT et HAUTE-TENSION, voie au mètre 670, toutes belles. Pas vu : les 6 autres cours, les quais de GARE-MINUIT, les bouches de loin, la voie morte, l'intérieur, et aucune réparation.
