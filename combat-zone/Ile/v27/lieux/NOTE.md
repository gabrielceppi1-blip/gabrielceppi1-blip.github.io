# Big new places of MONTAMBRE 2 (V2.7)
Castle with its churchyard, football ground, three buildings. All drawn by us in Python, no model taken elsewhere, names and makes invented. Method and output format of `v26/lieux` (industry pack), nothing changed there.
`modeles/<piece>.json/.bin`: levels `near` + `meuble` (+ `garni`: furniture of the game with its baked light), `moyen`, `far`; `col`, `lamps`, `dedans`, `butin`, `pied`, `taille`, `vieux`. New in the sheet: `meubles` and `passages` (for the controls only, may be dropped), `tyrolienne`, `etages`, `eau`, `a_poser`.
`ensembles27.json`: which pieces make a place; the pieces of one place SHARE ONE ORIGIN and are placed at the same x, y, z, tour. They are cut apart so that each is drawn only when seen.

| place | pieces | near + meuble | garni | moyen | far | collision | Mo |
|---|---|---|---|---|---|---|---|
| chateau (66 x 63 m with its mound, walls 42 x 37 without the towers, 48 x 43 with them) | cour, sud, est, logis, ouest | 74 276 | 14 088 | 17 382 | 4 132 | 13 942 | 5.3 |
| cimetiere (30 x 25 m) | 1 | 14 784 | 1 000 | 4 554 | 1 702 | 1 860 | 1.3 |
| stade (110 x 83 m + car park 43 x 30) | terrain, sud, nord, ouest, est, parking | 51 272 | 12 469 | 11 800 | 1 518 | 4 792 | 3.6 |
| immeuble_arcades, 6 storeys, 18 x 12 | 1 | 30 689 | 0 | 5 105 | 1 338 | 5 232 | 2.1 |
| immeuble_vollaire, 9 storeys, 20 x 13 | 1 | 44 497 | 0 | 6 614 | 2 008 | 7 548 | 2.9 |
| immeuble_belvedere, 12 storeys, 22 x 13 | 1 | 43 488 | 0 | 9 760 | 2 888 | 9 390 | 3.2 |

## Placing
- **Castle**: court at 0, plain at -4.5. The ground of the map must be FLAT at -4.5 (or lower) under the whole rectangle x -33..33, y -42..21: the mound is a mesh of the piece `chateau_cour` with its collision, the cells have their floor at -3.9: a ground of the map higher than that would show inside. North and east-north walls go straight down to -4.7. Gate to the south, road to (0, -41).
- **Churchyard**: own origin, ground at 0, gate to the south. Seen in the pictures at (-52, -14, -4.5) from the castle. Ground of the map a little under it (-0.05) or cut out.
- **Stadium**: ground drawn at 0.02 on the whole field; the ground of the map flat at -0.1. Gate to the west (-55, 0), car park outside it. `a_poser` of stade_parking: four cars of the game to put on the bays.
- **Buildings**: street at 0, front to the south, floors of the ground storey at 0.12, walls go down to -0.5. `tyrolienne`: hook [x, y, z] of the flying line, 3.6 m above the roof; `ensembles27.json > quartier` places the three 32 and 34 m apart, the lines Belvédère > Vollaire > Arcades fall by 17 and 18 degrees. `etages`: storeys one walks in and their heights. `eau` of the Belvédère: x0, y0, x1, y1, height of the water of the pool (a sheet of glass stands for it now).
## To do in the game: new names of materials, pictures already in the repository
`ind_moellon` kit_moellon · `ind_pierre` kit_pierre_taille · `ind_ardoise` kit_ardoise · `ind_seuil` kit_pierre_seuil · `ind_tuile` kit_tuile (col, nor, arm in `v22/pret`) · `ind_herbe` nat_sol0 · `ind_gravier` nat_sol7 · `ind_roche` nat_sol6 · `ind_cailloux` nat_sol8 (`v22/pret`) · `ind_herbe2` piste_herbe · `ind_feuille_wire` nat_herbes_feuilles (`plus21`, alpha, two sides) · `ind_filet_but_wire` ind_grille_col (alpha, two sides). The `mats` of each sheet name them. No new picture.
## What there is
- **Castle**: gatehouse with two guard rooms, portcullis room and roof; walk on the walls all round (5 m), three round towers (two with a spiral to a platform at 9.6 m, one with rooms and a pointed roof), great tower of 20 m with four furnished rooms, its own stair turret and a crown for the sniper; hall with gallery, kitchen, chamber, chapel with stained glass, stables, well; four light cells, cellar and gaoler's room under the kitchen with iron grates in the court. Ways in: gate, breach (east), postern (west), door of the cells (north, at the foot of the wall).
- **Churchyard**: 56 graves of ten shapes, four vaults (two open), chapel with two doors, three willows, two gates and a broken corner.
- **Stadium**: striped pitch 80 x 50, goals, dugouts, rail with 12 invented makes, south stand (711 seats, walkway at 5.2 m, below: bar, toilets, two changing rooms, referees, sick room, store, club room, corridor and players' tunnel), north stand of wood one walks under, ticket office, turnstiles, four masts of light, score board on a grass bank, six ways out.
- **Buildings**: Arcades (flats; laundry, grocer), Vollaire (offices; press, restaurant), Belvédère (hotel; restaurant, souvenirs, changing room; pool, deck and bar on the roof). Stone stairs from hall to roof and a steel stair outside at the east end: two ways everywhere. Balconies on every storey of Arcades and Belvédère.
## Building again
`cd outils; ./py.sh batir27.py 'chateau_*' [vite]` (SORTIE27 = another folder for trials) · `./py.sh controle27.py chateau cimetiere stade immeuble_arcades …` · `./py.sh cable27.py` · `./py.sh rendu27.py out.jpg cols w h piece@x,y,z,deg … sol=z spp=n -- eye>target,fov …` · `./fin27.sh` does all. `py.sh` takes the lock of Blender, 2 threads, low priority. `base27.py` holds the shared parts: arches, polygonal towers, crowns, spirals (`colimacon`), flights (`marches`), roofs, trusses, lamps, furniture; `mur()` there lets openings stand one above the other (that of base26 does not).
`cable27.py` controls the flying lines. `ensembles27.json` gives the controls the level of the ground (`sol`) and the start of the walk (`depart`).
Two things to know: faces without surface are thrown away by `fini()` (Blender crashed on them); on tall buildings `B.vis` tells which storeys have an inside, the walls of the others are drawn from outside only.
## Proven by program (full build, `controle27.py`, `cable27.py`)
A man 0.57 m wide and 1.75 m tall, steps of 0.43 m at most, starting outside on flat ground:
| | loot reached | openings walked through | trapped | faces seen from behind | invisible stops | furniture against a wall or another piece |
|---|---|---|---|---|---|---|
| castle | 82 / 82 | 39 / 39 | nobody | 0.26 % | 1.9 % | 97 / 98 (a chair before its desk) |
| churchyard | 12 / 12 | 4 / 6 (two vaults are locked on purpose) | nobody | 0.16 % | 7.2 % (railings) | 2 / 2 |
| stadium | 41 / 41 | 16 / 16 | nobody | 0.63 % | 1.7 % | 26 / 26 |
| Arcades | 30 / 30 | 20 / 20 | nobody | 0.36 % | 3.9 % | 73 / 75 (two false alarms beside a door) |
| Vollaire | 39 / 39 | 14 / 14 | nobody | 0.26 % | 4.0 % | 100 / 100 |
| Belvédère | 38 / 38 | 32 / 32 | nobody | 0.26 % | 3.5 % | 121 / 122 (bar of the roof, open air) |
Narrowest opening 1.10 m, lowest 2.12 m. « Openings » are those the program writes down by itself; doors in light partitions of the buildings are not in the list, the loot behind them is reached. Flying lines: cable, and a man hanging 2 m below, meet nothing.
Pictures: `vues/` (Cycles on the processor, not the light of the game).
## Not proven
Nothing was run in the game: no true light, no frame rate, no bots, no loading of the new names of materials, no flying line, no swimming in the pool, no bullets through grates and rails. Not tried on the true ground of the new map (it does not exist yet). Loot: `vieux` = manoir, chapelle, maison, gare_basse, immeuble decides what is found (regles.js); to be chosen again if the new map has its own table.
## Ugly or plain
- Willows: a crown of fern pictures and curtains of grass turned over; right from 10 m, poor under the branches. No leaves move.
- Furniture of the buildings is made of plain boxes (sofas, beds, kitchens); pictures on the walls are all one drawing in five colours. The large rooms (restaurant, halls, store rooms) look empty in the middle, as asked.
- Letters are straight strokes. Painted parts all carry the same chipped paint, even new ones.
- Towers have twelve flat sides, one sees it on the skyline; the pointed roof too.
- Storeys that stay shut show curtains and black behind the glass. Doors stand open, none can be worked with the key E.
- No pavement round the buildings, no trees in the court or round the pitch: left to the map.
- Under the north stand the rows come through the ceiling as beams.
- Small chapel of the churchyard: the darkest room of the pack, one lantern; the stairs of the buildings are a little grey too.
## Slip to know of
Until the end of this work `py.sh` let Python write its caches beside the modules it reads: it made `v26/lieux/outils/__pycache__` (taken away again) and wrote anew `v25/industrie/outils/__pycache__/batir.cpython-313.pyc` (left as it is: same source, only a cache). No source, model or picture of V2.5 / V2.6 was touched. `py.sh` now forbids it; run the tools through it.
