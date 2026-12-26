# MONTAMBRE 2 : la map construite (V2.7). S = /tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v27/carte
Rien n'est branché dans le jeu. Repère du plan : x = est, y = nord, z = hauteur ; three.js X = x, Y = z, Z = -y.
## Refaire
- `bash outils/tout.sh` : toute l'île (1 minute, sans page). Un modèle fini plus tard par lieux2 est pris tout seul à la place de son remplaçant (par le nom).
- Images : `bash outils/passe.sh <nom> <vue@heure[@temps]>… "q=w=1280&h=720&niv=normal"` en arrière-plan, puis `bash outils/attends.sh <nom> 300`. Images dans `vues/<nom>/`. Vues : `pret/m2_vues.json` (celles faites à la main : `data/vues_main.json`). Le mot `equipe=v26/carte27` donne notre nom à la file de tour.sh, qui ne connaît que v25 et v26.
- Planche : `python3 -B outils/planche.py sortie.jpg colonnes largeur images…`
## Fichiers de `outils/`
`fiches.py` modèles (emprise, portes, butin, fichier) → `data/fiches.json` · `patche.py` fait `neuf/voirie27.js` et `ouvrages27.js` à partir de v26/voirie (ne pas éditer à la main) · `sol.mjs` relief, bâtiments (plan + poses de lieux2), terrain mis à plat, gare · `batir.mjs` tout le reste → `pret/` · `pose.mjs` arbres, buissons, rochers, abris · `vie.mjs` rues, murs, jardins, panneaux, caisses, vues trop longues · `lointain.py` maisons vues de loin · `jeu.mjs` données de jeu et contrôles · `vues.mjs` · `page27.js/.cjs` la page d'essai · `corr27.json` retouches de nature.js, eau.js, industrie.js.
## Fichiers de `pret/` (à livrer)
| fichier | quoi |
|---|---|
| m2_sol.bin.gz | hauteurs 1537 x 1537 (1 par mètre, milieu en 0) et trois images du sol : `sol` (R terre, G sable, B roche, A ton du revêtement), `ombre` (R creux, G sous-bois, B neige, A = 1 sur une voie ou une cour), `masque` (R herbe, G creux, B sous un arbre, A bord de route) |
| m2_voies.json + .bin.gz | routes, rues, chemins, ballast, ponts, viaducs, tunnels, cours pavées, soubassements, par carrés de 128 m |
| m2_reseau.json | lignes des voies : hauteur sous les pieds (`debout`), rails fins faits près de l'œil |
| m2_carte.json | `inst` {modèle: [[x, y, z, tour, taille, 0]…]} comme placements.json, `bat`, `etages`, `panneaux`, `coffres`, lacs, rivière, champs, tranchées |
| m2_loin.json + .bin.gz | toutes les maisons vues de loin, une seule matière |
| m2_jeu.json | mots de placements.json (routes, ponts, rail, vehicules, helis, shops, noms, demi) + tyroliennes, zone, avion, bots (points et liens), départs, snipers, quartiers (contour, butin, couleurs) |
| m2_marche.bin.gz | 1 octet par mètre : 0 rien, 1 à pied, 2 véhicule, 3 route, 4 eau |
| m2_paquets.json | modèle → paquet · m2_vues.json : vues |
## Pour l'équipe du moteur
1. `neuf/ile27.js` : `const I = await lis(octets)` (octets(nom) = les octets d'un fichier de pret/), `images(I)` → les trois images et les hauteurs ; `terrain({H, mat, tranchees})` ; `await voies(I, {tex, terre})` ; `eaux(I, {eau, haut, temps, pluie})` ; `champs(I)` ; `lointain(I, json, octets)` ; `pontsLoin(I)` ; `panneaux(I)` ; `teinte27` (arbres verts, un sur cinq en or ou rouge). À chaque image : `terrain.choisis(cam)`, `voies.choisis(cam)`, `ponts.choisis(cam)`, `lointain.choisis(cam, nom => mètres où le vrai modèle s'arrête, 0 s'il n'est pas chargé)`. Exemple complet et en marche : `outils/page27.js`.
2. nature.js, prairie.js, eau.js : 448.5 → 768.5, 897. → 1537., 448 → 768 (page27.cjs le fait) + `outils/corr27.json`. `uMonts.value = 1`, sinon ni neige ni roche.
3. Pieds : `I.G.debout(x, z, hauteurDesPieds)` ; murs des voies : `I.G.solides` ; murs des bâtiments : `col` de chaque modèle, posé par `inst` et `etages`.
4. **Palette 33 couleurs** (industrie.js, 16 → 33) : dans `corr27.json`. Sans elle, mauvaises couleurs.
5. **Matières à déclarer** (images déjà là) : `ind_tuile2` kit_tuile_vieille · `ind_terre` nat_sol3 · `ind_neige` nat_sol9 · `ind_tableaux` esct_palace_tableaux_d · `kit_enseigne`, `kit_enseigne26` · `ind_moellon` kit_moellon · `ind_pierre` kit_pierre_taille · `ind_ardoise` kit_ardoise · `ind_seuil` kit_pierre_seuil · `ind_tuile` kit_tuile · `ind_herbe` nat_sol0 · `ind_gravier` nat_sol7 · `ind_roche` nat_sol6 · `ind_cailloux` nat_sol8 · `ind_herbe2` piste_herbe · `ind_feuille_wire` nat_herbes_feuilles · `ind_filet_but_wire` ind_grille_col. **Image neuve : `kit_affiches27_col.webp`** (S/v27/lieux2/images) pour `ind_affiches27`. Enseignes et affiches hors de l'usure des murs.
6. **Étages** (`etages` : {n, de: coque, etage, x, y, z, tour}) : un morceau `_mK` ne se dessine que près de l'œil et à sa hauteur (page27.js, `etage`) ; ses murs d'arrêt comptent dès que ceux de la coque comptent.
7. **Gare** : 5 morceaux à (-67.5, 46.6, 16.53), tour -8.3 ; terrain creusé de 2,7 m sous le passage (pris dans `tranchees`, donc bouché vu de loin) ; ballast ôté sous les quais ; `gare_rue` est maintenant une rue droite de la route `creux` aux portes du hall.
8. Ne plus charger immeuble_arcades, vollaire, belvedere de v27/lieux : ceux de lieux2.
9. Ordre de chargement conseillé : sol, voies, loin, carte, jeu, arbres (28 Mo) → saut de l'avion ; puis les paquets des bâtiments du plus proche au plus loin du point visé.
