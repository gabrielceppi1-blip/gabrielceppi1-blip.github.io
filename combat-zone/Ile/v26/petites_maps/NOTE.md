# New look of the small maps (V2.6)
17 multi maps, done by ONE table (`neuf/petites26.js`, made by `outils/table.py`): every old thing keeps its place to the centimetre, its turn and its height; only its model changes. The eight places of two against two hold nothing old (see INVENTAIRE.md). Bourg: only what stands beyond its wall changes.
## To put in
1. `corr.json`: 18 corrections [file, old text found once in v25/code, new text] in cartes.js, air.js, charge_liste.js.
2. `neuf/petites26.js` beside them, and in the list of the files of the page.
3. `pret/*.json/.bin` + `lum_*.webp`: 21 packs, as those of v22/pret. `kit_enseigne26_*` (v26/maisons/pret) for the two garages.
4. Everything else it asks for is in v22/pret, v25/pret, v25/pret/industrie. POSES gets the new names: read only with a map that has them.
How it works: `visage()` replaces `o`, empties `semis` and the lists of MULTI (all is frozen in the table, scattered things too, so covers stay where they were), gives the doors (`portes`) and the state of the dice (`graine`), so that fence and country come out as before. With `graine` set, plan() no longer pushes things apart: the table already holds the final places.
Light (`HEURES`): La Cale leaves the night for early morning after rain (its sentence in the menu too; its picture in the menu still shows the night: take a new one); Ruines, Port, Chantier, Ferme, Lilas, Hameau, Marché a little higher sun and more sky.
## New buildings (`outils/petits.py`): ten, and a lighthouse
Block with 3 floors and roof terrace (`maison_pet_01`), town house with 3 floors (`09`), barracks 3 floors + terrace (`07`), garage with terrace and iron stairs (`05`), works with upper hall (`06`), long house with attic (`10`), newsstand (`08`), goods hall, glass house, house going up (drawn on the very shapes of the old one). The V2.2 houses of the same footprint had lost floors and roofs one stands on: these have them. Second colours of the same: `11, 19, 17, 15`; other dress of V2.2 houses for neighbours: `02, 03, 04`. `phare_pet`: far away, never reached; the old one alone loaded 55 MB. `conteneur_mur_a/b/c`: `conteneur_ind_*` with its middle level near too, for the ring of containers.
New in v26/maisons/outils/libre26.py: floors one over the other (`pile`), `terrasse`, `breche`, `vide`.
## Checked by program (`outils/controle_maps.py`, all numbers in data/controle_<map>.json)
A man 0.6 m wide, 1.75 m tall, steps of 0.42 m, walks from the starts. ground: m2 he reaches, before -> after; up: m2 above 1.3 m (floors, roofs, tops of boxes); longer views: lines of sight (eye 1.6 m, 40 directions, every 3 m) more than 5 m longer than before, in % of all, the longest gain and what stood there; k triangles: average of twelve places with the levels of monde.js; MB: files the map reads.

| map | ground | up | longer views | k triangles | MB |
|---|---|---|---|---|---|
| quai7 | 2343 -> 2386 (+1.8 %) | 1 -> 1 | 0.2 %, +26 m: conteneur_ouvert 10 9, conteneur_c -4 8 | 209 -> 277 (+33 %) | 63 -> 69 |
| bourg | 4298 -> 4298 (+0.0 %) | 0 -> 0 | 0.0 % | 689 -> 689 (+0 %) | 79 -> 79 |
| depot9 | 5021 -> 4905 (-2.3 %) | 341 -> 339 | 0.3 %, +42 m: entrepot 0 -14, depot 23 13 | 295 -> 380 (+29 %) | 120 -> 88 |
| gare | 4228 -> 4243 (+0.3 %) | 64 -> 91 | 0.3 %, +37 m: garage 22 24, reverbere 18 -12 | 446 -> 452 (+1 %) | 130 -> 97 |
| scierie | 4238 -> 4259 (+0.5 %) | 30 -> 19 | 1.2 %, +63 m: grange_verte -13 14, baraque_bois -20 -21 | 396 -> 432 (+9 %) | 80 -> 38 |
| hameau | 3915 -> 3936 (+0.5 %) | 32 -> 103 | 2.2 %, +67 m: chalet 6 26, mur_pierre -23 -5 | 436 -> 508 (+17 %) | 74 -> 42 |
| usine | 4720 -> 4704 (-0.3 %) | 638 -> 572 | 3.6 %, +58 m: usine 0 2, manufacture -8 30 | 247 -> 304 (+23 %) | 120 -> 92 |
| marche | 3945 -> 3933 (-0.3 %) | 634 -> 618 | 1.0 %, +56 m: entrepot 0 0, maison_bourg -25 25 | 512 -> 579 (+13 %) | 108 -> 54 |
| chantier | 3996 -> 3984 (-0.3 %) | 975 -> 957 | 0.2 %, +36 m: grue_basse -24 18, camion 25 10 | 304 -> 368 (+21 %) | 112 -> 80 |
| base | 4617 -> 4546 (-1.5 %) | 504 -> 474 | 2.0 %, +76 m: gabions -6 -4, bunker 0 4 | 451 -> 459 (+2 %) | 116 -> 77 |
| port | 3443 -> 3385 (-1.7 %) | 58 -> 48 | 0.3 %, +39 m: chalutier_rouge 14 4, reverbere 4 -2 | 370 -> 462 (+25 %) | 113 -> 84 |
| cite | 4679 -> 4636 (-0.9 %) | 1130 -> 1080 | 0.6 %, +64 m: garage 28 -30, immeuble -26 -10 | 501 -> 481 (-4 %) | 115 -> 101 |
| ferme | 4190 -> 4290 (+2.4 %) | 55 -> 60 | 2.2 %, +75 m: grange_atelier 23 14, ferme_blanche -23 -14 | 330 -> 418 (+27 %) | 115 -> 84 |
| ruines | 4407 -> 4413 (+0.1 %) | 65 -> 3 | 1.9 %, +61 m: maison_ruine -23 -15, maison_ruine 24 -14 | 501 -> 560 (+12 %) | 120 -> 85 |
| casse | 3447 -> 3411 (-1.1 %) | 304 -> 276 | 0.5 %, +39 m: garage -20 12, grue_basse -26 -4 | 853 -> 892 (+5 %) | 117 -> 79 |
| cale | 699 -> 691 (-1.2 %) | 0 -> 0 | 0.2 %, +9 m: conteneur_ouvert 8 -6, conteneur_c -7 -6 | 103 -> 149 (+44 %) | 51 -> 54 |
| lilas | 1855 -> 1850 (-0.3 %) | 80 -> 85 | 0.1 %, +29 m: reverbere -6 -10, reverbere 6 10 | 263 -> 341 (+29 %) | 116 -> 50 |

- Starts and sites: at least 80 % of the free places of before (or 30 of 81) at every one. Nothing in the air or sunk but hameau: rocher_2.
- One thing in another, newly: base: heliport_ind / helico_geant at 22 22; base: tente_ind_1 / heliport_ind at 11 29.
- Over the +25 % of triangles that were allowed: quai7 (209 -> 277 k), depot9 (295 -> 380 k), ferme (330 -> 418 k), cale (103 -> 149 k), lilas (263 -> 341 k); all stay under Bourg (689 k) or Casse. MB goes down on every map but quai7 and cale (+5).
## Not proven
Nothing was run in the game: light, frame rate, bots, sounds, the wires and posters of decor.js on the new walls. Two old models are not in the repository (helicopter, armoured car): boxes of guessed size stood for them, before and after.
## Again
`bash outils/tout.sh <folder>` (before, table, corrections, after), `bash outils/controles.sh <folder> <maps>`, `python outils/dessins.py`, `inventaire_maps.py`; first `python outils/sizes.py`. Three.js in $S/view (npm i three).
