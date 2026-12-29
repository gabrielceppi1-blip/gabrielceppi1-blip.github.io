# ROUTES : mémo de reprise
- Fichiers : `scenes_routes.py` (25 scènes neuves + abris), `verif_scenes.py` (objets qui se touchent), `pose_routes.py` (la pose), `base/` (copie propre de la map), `essai/` (copie posée), `lieu.npz` (L = masque des lieux, 1 m, [1280-y, x+1280]), `vides.json`.
- Sens VÉRIFIÉ sur la map et dans les tables : l'avant de tous les modèles mo_, ca_, gu_ regarde -y (tour = angle vers la route + 90). Bras de `mo_potence` = -x (tour = angle vers la route + 180), `cl_reverbere` bras = +y, `mo_globes` symétrique en x, `mo_reverbere` rond.
- Fils électriques : liste `fils` de m2_placements.json = [[a,b,k]], a=[x,y,z,tour], dessinés par le jeu à z+5,75, écart ±0,46 en y local : pour `mo_poteau`, z = pied + 0,45.
- `mo_dir_NN` : contenu dans `mobilier/donnees/poteaux.json` (L=[lieu, (km/100)-1, angle]), noms dans `textes_mo.LIEUX`.
- Arbres (`arbre_*`) absents de dims.json : X.scene les refuse, passer par `pose_routes.py`. Pas de moto dans les modèles.
