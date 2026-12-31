# PIECES 5 : mémo (30 déc., 16 h, Paris)
1. **Les yeux** : `voir.py` (pièce entière : à 1,6 m et en maison de poupée), `gros.py` (gros plan), `verif2.py` (chaque meuble contre ce qui se VOIT, pas contre les collisions), `corrige.py` (retire, repose dans la même pièce, revérifie), `reunit5.py` (écrit `vie4/poses.json` et `vie4/ote_bat.json`), `bouge.py` (fumées, linge, drapeaux).
2. **Relancer** : `corrige.py 0 1 $PWD/poses_avant5.json` (prend et rend seul `calcul.lock`, 4 min) ; `reunit5.py` ; `essai5.py` (pose sur copie) ; compte final : `SANS=1 SORTIE=fin ESS=$PWD/essai5/ corrige.py`. Après une nouvelle cuisson de vie4 : copier d'abord son `poses.json` dans `poses_avant5.json`. Une 2e passe : `fin.json` est ajouté à `ote_bat.json` par `reunit5.py` (l'effacer si on repart de zéro).
3. **Pourquoi c'était faux** : les équipes d'avant posaient contre les collisions. Une fenêtre y est pleine (horloges sur les vitres), une armoire y compte comme un mur, une chaudière ou un lit n'y sont pas.
4. `pose_vie4.py` enterre (-500) les meubles de l'équipe batiments listés dans `ote_bat.json`, et retire une corde à linge qui traversait la librairie.
5. `lots.py` : `cl_brique1` et `cl_brique2` sont des maisons ; elles étaient meublées en ateliers (fûts toxiques autour d'un lit).
6. `grille.py` : `ESS=dossier/` choisit la map lue (sinon `vie4/essai/`, qui pointe sur `final/etat`, donc AVEC nos meubles).
7. **Vu en image** : 48 pièces entières avant, 24 après, plus 76 gros plans. Fautes trouvées : 164 ensembles sur 946 (vie4), 254 sur 1 334 (batiments). Réparé dans la source : vie4 passe de 1 366 à 1 312 objets (164 neufs), 380 objets de batiments enterrés. Recompte : `fin.json`.
8. `qt_cave` et `cl_bois1` sont au même endroit : la cave de l'un, les étages de l'autre ; les deux sont meublés.
9. `passages5.py` : inondation à pied des 67 bâtiments où il y a du neuf : 0 passage bouché par nos meubles (un écart à la cave du manoir, sans meuble neuf à côté : la map a changé depuis).
10. **Reste** : rien vu dans le vrai jeu ; toits, balcons et seuils jamais regardés ; style parfois pauvre (seau ou plante seuls dans un couloir).
