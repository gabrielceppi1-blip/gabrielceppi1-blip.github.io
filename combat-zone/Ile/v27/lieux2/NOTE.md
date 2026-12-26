# Second lot of places of MONTAMBRE 2 (V2.7)
Village, houses with a garden, main station, big buildings, town hall, farms, lake and snow, the three towers of `v27/lieux` furnished for real. All 24 stand-ins of `plan27.json > modeles_a_faire` have their model. Drawn by us in Python, names invented, no model taken elsewhere; furniture = pieces already in the game.
Method and output format of `v27/lieux` (read its NOTE.md first).
## Files
- `modeles/<piece>.json/.bin`: 66 pieces, 30 Mo. New in the sheet: `solidaire` (furniture of a storey: name of its shell), `a_poser` (vehicles of the game to put: name, x, y, z, angle), `horloges` (dials whose hands may turn), `rampes`, `creuser`.
- `poses27.json`: where each piece stands on the plan (x, y, z, tour, what it replaces), variants of the village shared out along the rows; `creuser`: ground of the map to dig. Made by `poses27.py`.
- `ensembles27.json`: pieces of one place, same origin. `inventaire27b.json`: weight of each piece. `images/kit_affiches27_col.webp`: the only new picture (posters, paintings, dials, train boards, signs; drawn by `affiches27.py`). `vues/`: eight sheets of six views.
## Pieces
| place | what |
|---|---|
| mitoyenne_1, 1b · 2, 2b · 3, 3b, 3c | three storeys · two and a roof terrace · shop below (baker, florist, bookshop). Doors on the street and behind |
| mitoyenne_f1, f1b, f1c, f2, f2b, f2c | shut: shutters, curtains, a lamp behind some windows |
| porche_village | way through of 3.5 m under a shut house |
| pavillon_1..4 + jardin_1..4 | same x, y, z, tour. Garage open, drive, fence, hedges, swing, barbecue, vegetables |
| gare_hall, ouest, est, quais, verriere | ONE origin (see « The plan was drawn anew »); replaces `gare_centrale` and `verriere_quais` |
| immeuble_garage | four decks, ramps 3.4 m wide at 9 degrees, way in and way out 4.4 m |
| immeuble_cinema | hall, two screens (7 and 6 rows), projection room, roof |
| immeuble_zinc, immeuble_coin, immeuble_arcades, vollaire, belvedere | shell + one piece of furniture per storey one visits (`_m0`, `_m2` …). Arcades, Vollaire, Belvédère REPLACE those of v27/lieux |
| hotel_de_ville + _m0 _m1 _m2 | hall with great stair, council room and its balcony, offices, library, attic, spiral up to the bells (16.9 m) |
| grande_serre, silos_ferme, champ_laboure (tile of 20 x 16 m) | |
| guinguette, loge_ile, ponton_ile, abri_peche, chalet_ski, belvedere_bois (11.5 m) | |
## To do in the game
1. **Palette of 33 colours instead of 16** (`industrie.js`, the array of `[1,1,1],[.8,.47,.05]…` and the size of the uniform in the shader). Add after the 16: `[.74,.43,.37],[.86,.68,.33],[.42,.58,.70],[.50,.63,.44],[.90,.88,.82],[.84,.52,.32],[.58,.50,.66],[.72,.60,.44],[.58,.38,.20],[.26,.16,.09],[.92,.95,.99],[.22,.42,.12],[.62,.09,.05],[.05,.11,.26],[.72,.52,.20],[.16,.46,.48],[.17,.22,.25]`. Without it the houses have wrong colours.
2. New names of materials, pictures already there: `ind_tuile2` kit_tuile_vieille · `ind_terre` nat_sol3 · `ind_neige` nat_sol9 · `ind_tableaux` esct_palace_tableaux_d · `kit_enseigne`, `kit_enseigne26` (shop signs) · and those of v27/lieux. `ind_affiches27` = the new picture. Signs and pictures must stay out of the wall wear shader.
3. **Storeys**: draw a piece `_mK` (and its collision) only when somebody is near; its collision must be on whenever the shell's is.
4. **Station**: the ground of the map must be dug to 2.7 m under the station level in the two rectangles `creuser` (the pieces close the hole completely). The bed of the track is drawn, rails and sleepers are not: platforms follow the line of `plan27.json > rail` (0.60 m above it), which climbs up to 4.7 % there and stands up to 2.7 m above the flat ground.
5. Vehicles of `a_poser` (cars in the car park and drives, red tractor on the field).
6. Guinguette: `poses27.py` turns its deck towards the water, the low jetty is 0.38 m above the lake of the plan; deck and jetty go 8 m beyond the box of the plan, over the lake. ponton_ile stands where the bank of the island meets the water.
7. Belvédère, Arcades, Vollaire of `v27/lieux/modeles` must no longer be loaded.
## Tools (`outils/`)
`base27 immeubles batir27 controle27 rendu27 py.sh` = copies of v27/lieux/outils, changed here (palette, picture folders, dug ground in the controls, colour of the far levels brought to the mean of the near one).
- `base272.py`: openings dressed by kind (`murs4`, `habille`), `Salle` = a room furnished by program (against walls, off doors and windows, one always walks from door to door), `etage` (partitions and rooms as lists), `montee`, `toit`, `pans`, `papier`, `image`, `cadre`, `enseigne`, `morceaux` (shell + storeys).
- one module per group: `village pavillons gare grands tours mairie ferme lacneige`. `tours.py` holds the rooms of the buildings.
- `essai.sh "<pieces>" "<places>" "<pieces for colour>" sheet.jpg cols w h "<things>" views…` quick turn in essai/ · `fin272.sh <group> "<pieces>" "<places>"` full shade + controls + colours · `resume272.py <group>` · `couleur272.py` (three levels, same light, same place) · `photos272.py <sheet>` · `ens.py` · `inventaire272.py` · `catalogue_meubles.py` (sheet of all the furniture of the game).
## The plan was drawn anew while this was being made (26 Dec, 04:56)
Pieces were modelled on `plan/v1/plan27.json`. Then: `poses27.json` follows the NEW plan; platforms, underpass and glass roof were laid again on the NEW line of the rail; low jetty of the guinguette raised to the new level of the lake; `abri_peche`, new in the plan, made.
**To decide: the station.** In the new plan the box of the hall (-103, 36) and the one of the glass roof (-45, 90) stand 79 m apart, neither beside the rail (the nearest is 20 m off and 4 m too high). The five pieces only work together, along the track. Proposed: origin (-67.5, 46.6, 16.53), tour -8.3: no building in the way; the ground there goes from 13.5 to 17.7 and must be made flat at 16.53, the road `gare_rue` crosses and must move. Another place: `rail_gare.py x y z tour`, then build gare_quais and gare_verriere again, `ens.py`, `poses27.py` (3 minutes).
Not checked on the new plan: that the other pieces fit the ground, the roads and their neighbours there.
## Proven by program (full build of 26 Dec, `controle27.py`: a man 0.57 m wide, 1.75 m tall, steps of 0.43 m)
- Loot reached: all, in every place. Doors walked through: all, but one at the back of immeuble_coin that the program does not see (measured by hand: free, 1.2 m). Narrowest opening 1.05 m (pavillon_3), lowest 2.05 m.
- Nobody trapped, but standing on benches and cases of the platforms (a fault of the control: it cannot step down from something 0.45 m high) and, at the guinguette, in the water, which the control takes for ground.
- Faces seen from behind 0 to 1.3 %; invisible stops 0 to 7 % (posts, rails, chairs), 10 % at the silos and the hut, 14 % at the lookout.
- Furniture: 95 to 100 % against a wall or another piece; never one in another, never before a door; one always walks from door to door inside a room (checked when it is placed).
- Colour of the three levels, same light, three sides: gap under 12 of 441 for all but porche_village 24 (one sees through the arch from near), abri_peche 20, immeuble_garage 19, immeuble_cinema 16, mitoyenne_f1c 13. The glass roof cannot be measured (all transparent).
- Weight: houses 21 000 to 31 800 triangles all told, chalet 34 500, biggest piece 40 300 (shell of the Belvédère); station 70 400 in five pieces (biggest 25 500). A tower with ALL its storeys drawn goes from 79 500 to 131 500: see « Storeys » above.
## Not proven
Nothing was run in the game: light, frame rate, bots, the new palette, the storeys drawn one by one, a car on the ramps (only their width, their slope and the free height were drawn for it: 3.4 m, 9 degrees, 2.7 m), the dug ground, swimming at the jetties. Pictures are Cycles on the processor; pieces of the game whose picture is packed elsewhere (bins, tyres) show white there.
## Ugly or plain
- Some rooms still have a bare middle, as asked; kitchens, washbasins, desks, counters and shop shelves are drawn boxes, kept to hold the weight.
- The same blue school chair everywhere (the lightest of the game); shelves and bookcases of the game are empty.
- Ceilings grey and streaked; render of the walls stained on the partitions left unpainted (landings, chalet).
- Flowers and tomatoes are knobs; greenhouse plants are ferns.
- Car park: stained dark concrete, the least bright place. Letters of the shops of the buildings are straight strokes.
- Ends of the rows of the village: a blank wall with one poster. Front of the council house and the station cream and quiet, little colour.
- Doors stand open, none can be worked with the key E. No leaf moves.
