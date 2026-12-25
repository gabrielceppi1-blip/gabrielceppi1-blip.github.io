# Big places of Montambre (V2.6): six pieces, format of the V2.5 industry pack
`modeles/<piece>.json/.bin`: levels `near` + `meuble`, `moyen`, `far`; `col`, `lamps`, `dedans`, `butin`, `pied`, `taille`, `vieux`. Only pictures already in `v25/pret/industrie` (`ind_*`) and `v22/pret` (`kit_*`): nothing new to load. All drawn by us, no model taken elsewhere. `vues.jpg`: small pictures of control (Cycles, not the light of the game).

| piece | near + meuble | moyen | far | collision | loot | size (m) |
|---|---|---|---|---|---|---|
| chantier_1, house going up | 16 726 | 4 100 | 854 | 1 544 | 20 | 24.6 x 17.4, crane 15.8 high |
| chantier_2, small block, 2nd floor being cast | 18 160 | 4 540 | 966 | 1 756 | 23 | 24.8 x 17.7 x 8.8 |
| chantier_3, road works, gravel bays | 12 036 | 2 596 | 708 | 1 062 | 17 | 26 x 16 x 6.7 |
| navire_quai, cargo LA CENDRÉE | 48 345 | 11 581 | 1 843 | 3 980 | 37 | 66 x 14.4 (+ gangways) x 17 |
| mat_radio, mast and building | 17 282 | 5 088 | 1 098 | 1 160 | 20 | 16.6 x 15.6 x 40.3 |
| barrage_malrive, the dam | 23 811 | 6 084 | 1 774 | 2 362 | 25 | 92 x 31.6, from -37 to +10.4 |

## Placing: `pose_lieux.json`
`neuf, x, y, z, tour` as in `ajouts.json`. `remplace`: the old thing whose place it takes. `oter`, `arbres_a_oter`: [kind, number in v191/donnees/placements_2.json] to take away. `a_regarder`: neighbours that stay, close to the piece.
- chantier_1 and _2 take the places of the two old `chantier`; the tower crane of chantier_2 is the present `grue_basse_ind`, next to it.
- chantier_3 (route des Trois-Granges) NEEDS the ground made level: `aplanir` {demi, fondu}, as for the supermarket. The ground there goes from 13.9 to 15.0 m, the piece is at 14.32. The quarry itself is full.
- navire_quai: second quay, bow to the west behind the old cargo, water at 0. It does not cut the quay cranes.
- mat_radio: takes the place of `antenne` at the radar. barrage_malrive: exactly the place of `digue`, same road height.
- `eau` in the sheet of the dam: strip of the chute (x0, x1, y, z) and rectangle of the pool at -31.4 (= 0 in the valley). No water is drawn. `dalles`, `marge`, `depart`, `eau_partout` only serve the control program.

## Ways in and out
- House: four doors, concrete stairs, two steep ladders outside, one more to the upper boards. Block: three doors and open bays, concrete stairs on two storeys, scaffold ladders. Road works: ramp and ladder to the platform, tops of the bay walls, pipes one walks through.
- Ship: two gangways, landing stage for swimmers; hold 1, hold 2 and engine room joined below, four ways up; three decks of rooms, bridge with wings, forecastle.
- Mast: stairs inside the tower to the platform at 12 m, footbridge from 3 m to the roof, ladder down. Above 12 m nobody climbs.
- Dam: two towers, gallery at -7 m, doors to the basin side and to both banks, stairs to the river, ladder out of the water.
- The game has no climbing of upright ladders: all « ladders » are steep stairs of 53 degrees at most, walked like stairs.

## Proven by program (`outils/controle26.py`, true ground except chantier_3 on flat ground)
A man 0.57 m wide and 1.75 m tall reaches all 142 places of loot and gets back out from everywhere, also without any fall above 2.5 m. Doors 1.10 m or wider, 2.0 m or higher. Faces seen from behind: 0.2 % of the rays or less. Drawn but not solid: 0.4 to 2 % (small things). Solid but hardly drawn: 2 to 9 %, mostly the rails and fences (full planes, as in V2.5). Soldiers' squares (`nav26.py`): they still cross the dam, 114 m against 113 before.

## Not proven
Nothing was run in the game: no true light, no frame rate, no bots inside the pieces, no vehicles on the dam, no swimming to the landing stage. Loot counts per kind (regles.js) follow `vieux`. Bullets through rails and mesh were not tried.
## Ugly or plain
Letters are drawn with straight strokes. Heaps are simple cones. The concrete of the dam repeats from afar. Cabins of the ship are alike.
## A fault seen in V2.5, not touched
`tableau()` in `v25/industrie/outils/kiti.py` turns the thickness of the walls at doors and windows the wrong way (faces look into the wall), so the game should not draw them. Here it is put right in `outils/base26.py`; the present industry pack would need the same line and a new build.
## Building again
Set-up of MACHINE.md, plus links in `$S/plus21` to `v191/donnees/{placements_2.json,hauteur_2.bin}`, `v19/donnees/butin_2.json` and the old packs. Then `python outils/batir26.py <piece> [vite]`, `controle26.py <piece>`, `poser26.py`, `voisins26.py`, `rendu.py`.
