# MONTAMBRE 2 : la map construite (V2.7). S = /tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v27/carte
Rien n'est branché dans le jeu. Repère du plan : x = est, y = nord, z = hauteur ; three.js X = x, Y = z, Z = -y.
## Refaire
- `bash outils/tout.sh` : toute l'île (1 minute, sans page). Un modèle fini plus tard par lieux2 est pris tout seul à la place de son remplaçant (par le nom).
- Images : `bash outils/passe.sh <nom> <vue@heure[@temps]>… "q=w=1280&h=720&niv=normal"` en arrière-plan, puis `bash outils/attends.sh <nom> 300`. Images dans `vues/<nom>/`. Vues : `pret/m2_vues.json` (celles faites à la main : `data/vues_main.json`). Le mot `equipe=v26/carte27` donne notre nom à la file de tour.sh, qui ne connaît que v25 et v26.
- Planche : `python3 -B outils/planche.py sortie.jpg colonnes largeur images…`
- **Travailler à côté** : `PRET=pret_neuf bash outils/tout.sh` écrit dans un autre dossier ; toutes les pages et tous les outils suivent `PRET`. On ne remplace `pret/` que par un état complet. Plan vu de dessus : `python3 -B outils/plan.py sortie.jpg x,y,rayon,titre…`
## Fichiers de `outils/`
`fiches.py` modèles (emprise, portes, butin, fichier) → `data/fiches.json` · `patche.py` fait `neuf/voirie27.js` et `ouvrages27.js` à partir de v26/voirie (ne pas éditer à la main) · `sol.mjs` relief, bâtiments (plan + poses de lieux2), terrain mis à plat, gare · `batir.mjs` tout le reste → `pret/` · `pose.mjs` arbres, buissons, rochers, abris · `vie.mjs` rues, murs, jardins, panneaux, caisses, vues trop longues · `longues.mjs` vues trop longues et buttes de terre · `ensembles.mjs` petits groupes d'objets par quartier, abords du château · `decor27.mjs` ruines, puits, charrettes, seuils des portes · `avant/` : les outils d'avant · `lointain.py` maisons vues de loin · `jeu.mjs` données de jeu et contrôles · `vues.mjs` · `page27.js/.cjs` la page d'essai · `corr27.json` retouches de nature.js, eau.js, industrie.js.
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
9. Chargement : `m2_charge.json` : `saut` (18,4 Mo : de quoi voir toute l'île et sauter), `objets`, puis `quartiers` (paquets de chaque quartier, à lire du plus proche au plus loin du point visé). `m2_objets` et `m2_nature` : les modèles tirés des gros paquets du jeu, seuls ; `m2_paquets.json` dit où est chaque modèle.
10. Ombre : `corr27.json` éclaircit aussi la lumière d'ombre (clarte.js) et murs2.js passe à 33 teintes ; sans ces lignes, bitume noir et façades blanches.
11. Murs repeints : `bat[].mur` = couleur à donner à la copie, sur les matières enduit / crepi / platre seulement (page27.js, `rang` et `lot`).

12. **Reprise du 26 déc. : à recopier dans le jeu**, mêmes fichiers et formats :
   - `neuf/ile27.js` : bitume (`goudron`, sans la longue fissure ni les rustines noires), ombre des charrettes, et deux aides : `ombreArbre27(nom, haut, rayon)` et `ombreBoite27([x0,y0,z0,x1,y1,z1])` à donner en `legere` à la foule (page27.js, `peuple` et objets de moins de 4 m) : depuis l'avion, l'image où la grande ombre se refait passe de 7,5 à 1,3 M de triangles (matière : un MeshLambert deux faces).
   - `neuf/voirie27.js` et `ouvrages27.js` (refaits par patche.py). Nouvelles formes dans `m2_voies` : `charrettes` (dec_planches) ; ruines dans `mur`, puits dans `taille`. Leurs murs d'arrêt sont dans `solides`.
   - Piste du fort : le modèle était dessiné 14,56 m au-dessus de son pied ; sa hauteur est corrigée dans `inst` et `bat`. La nappe `cour_camp_ind`, qui pendait à 14 m et faisait une grande ombre sur le fort, n'est plus posée.
   - `camion_bache` n'était qu'une bâche sans camion : remplacé par `camion_armee`.

# RELAIS (26 déc., 2e passage)
`pret/` est complet, refait par `outils/tout.sh` (0 modèle ni format changé, 17 fichiers). Images : `vues/PLANCHE2.jpg`.
## Fini à ce passage
- Aucun rocher ni buisson à moins de 2,3 m des rails (calculé) ; plus aucun rocher posé sur une paroi de plus de 0,95 de pente, les autres sont enfoncés selon la pente.
- Voûtes des 4 tunnels : 7,4 m (5,45 avant) ; colline épaissie au-dessus.
- Tyroliennes de Vertige accrochées au vrai crochet des immeubles (44 m > 34 m > 24 m au-dessus du sol).
- Portes : 0 à plus de 55 cm du sol, sauf les deux poternes du château (voulu). 10 boutiques.
- Château : la cause du vide était que les petits rochers des falaises comptaient comme « déjà plein ». Sentier du bout de la route à la porte, 5 maisons en ruine dont une chapelle avec son arc, puits, charrettes, étals, haies, arbres, tentes, bottes, autour du cimetière aussi. Les 15 quartiers sont remplis par petits groupes d'objets (`ensembles.mjs`) ; caisses, poubelles et bidons seuls au milieu de rien ôtés (23) ; objets reposés sur le sol en pente.
- Stade : allées d'arbres, haie, barrières et étals aux entrées, voitures en rangs sur le parking. Bas du port : arbres, camions, conteneurs.
- Bitume : la longue fissure et les rustines noires ne se répètent plus.
- Creux et tranchées éclaircis (l'entrée du tunnel sud était noire).
- Grande ombre depuis l'avion : 7,5 → 1,3 M de triangles.
## Reste, défauts encore vus
- **Bande sombre à bord net sur une moitié de la chaussée** au fort (62 de clarté contre 180), sans doute aussi Vertige et Braise-Noire. Essayé sans effet : l'ancien bitume, terre abaissée sous la route, sols pavés ôtés sous la route, sans les ombres « ombre » de la foule. Cachée avec « -terre » seulement. À chercher dans la page : ombre du soleil sur la matière CHAUSSEE.
- Vues de plus de 300 m au-dessus des terres : 7 339 au départ, 6 089 au 1er passage, 4 493 maintenant sur 68 352 ; la pire reste à 898 m (de colline à colline, au-dessus des arbres).
- 10,8 m2 de route à plus de 30 degrés (30,5 avant), surtout au barrage et au village.
- Talus rocheux étiré au bord du sentier du château (vue `chateau2`). Quelques arbres devant l'œil dans les vues automatiques.
- L'enseigne « PORT-MÉRAL » est toujours au Fort-Silence : elle appartient au modèle `prefa_double_ind_1` en (-482.76, -417.47), à remplacer par un modèle sans enseigne (essai de changer `baraque_ind_1` : ce n'était pas lui, annulé).
- Quais et passage souterrain de la gare, lac, neige du haut et champs de blé : jamais regardés de près. Mini-carte refaite, pas regardée.
- Rien n'a tourné dans le jeu lui-même (bots, tyroliennes, train, butin). Temps de chargement pas mesuré. 1 300 arbres et 4 500 buissons de plus : coût à pied mesuré avant la dernière retouche 0,55 à 1,2 M de triangles, 145 à 520 dessins, ombres en plus.
- Trois pages d'essai ont manqué de mémoire (« Target crashed ») quand d'autres équipes travaillaient : 4 vues au plus par passe.
## Remplaçants
Église et chapelle : celles du jeu (`eglise`, `chapelle`), décision du coordinateur. Tout le reste est définitif.
## Déplacés par rapport au plan
gare (décision), `gare_rue` ; trois tyroliennes : arrivée du Saut du Cap (65 m), du Plongeon du Barrage (94 m), pied et sommet de l'Aiguille (10 m) ; mairie de Midi-Pile (5,5 m, sa porte de côté était sous la route) ; trois maisons de Coude-à-Coude et la ferme 22 descendues de 26 à 45 cm ; chemin `falaise_o` relevé de 3 m au-dessus du tunnel ; nouveau chemin `sentier_chateau`.
## Crédits
Modèles et code : les nôtres. Aucune matière nouvelle téléchargée ; images déjà dans le jeu et kit_affiches27 (lieux2).

# 3e PASSAGE (26 déc.) : c'est l'état de `pret/`. L'ancien est dans `pret_avant/` (à jeter une fois l'assemblage fait).
## Fait
- **Bande sombre : trouvée et corrigée**, vue à l'image au fort. `neuf/ile27.js`, `voies` : `computeVertexNormals` additionnait dans des petits entiers (Int8) et débordait, des normales pointaient vers le bas. Remède : `G.deleteAttribute('normal')` avant. Même ligne pour le ballast.
- **Château** : le sentier finissait sous le tertre du modèle `chateau_cour` (herbe du modèle à 38, terrain à 34, bord à pic de 4 m) et les objets y étaient enterrés. Terrain remonté au bord (`sol.mjs`), avenue pavée `sentier_chateau` de 75 m jusqu'à la rampe, avec un pont de pierre fait par la voirie, objets remis sur le tertre, drapeaux, fleurs et feux (`tertre.py`), rochers et buissons au pied.
- **Enseignes** : `sol.mjs` ENS et `extrait.py` VAR (modèles `controle_ind_p`, `halle_peage_ind_p`, `entrepot_ind_3_f` dans m2_objets). `signes27(image)` dans ile27.js repeint les vrais noms (ind_signes_col) : jamais vu tourner, facultatif.
- Route trop raide : 10,8 -> 0,8 m2 (`batir.mjs`). Feux et barrières reculés hors des rails (`patche.py`, donc ouvrages27.js). 29 lampadaires de plus au port (`vie.mjs`).
- `assise.mjs` repose sur le sol dessiné ; contrôles `node outils/verif.mjs [liste]` : 0 sur les rails, 0 au milieu d'une route, 0 caisse seule, 0 porte bouchée. `node outils/raide.mjs` : route raide.
- Recherche d'un défaut dans la page : `<vue>@<heure>@cherche` (une chose enlevée à la fois, couleurs lues).
## Reste
- Jamais vus : neige, blé, piste du fort, cimetière, port la nuit, passage souterrain, et le château après les derniers réglages. Passe prête : `bash outils/passe.sh c4 neige2@13 ble@13 pistefort@13 cimet2@13 portnuit@22 "q=w=960&h=540&niv=normal&rayon=90"`.
- `verif.mjs` annonce 91 « flotte » (36 voitures sur la dalle du stade et les objets du tertre : fausses alertes) et 171 « enfonce » (surtout 15 à 25 cm, une dizaine de 30 à 45 cm sur des pentes).
- Coin est du château : la roche reste raide et striée sur 7 m de haut. 7 panneaux de quartier sur 48 sont juste à la limite de deux quartiers.
- **File des pages bloquée** (10 h 39) : `v25/tour.sh` fait passer tout27 d'abord, mais tout27 attend la demande plus ancienne de `autre`, qui attend tout27. Pas touché : ce n'est pas à nous.
