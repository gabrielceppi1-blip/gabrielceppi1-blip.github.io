# New houses of V2.6 (own drawing, invented brands, textures of the repository)
43 houses one walks into, 6 farm yards, 1 park. `pret/`: `name.bin/.json` in the format of `v22/pret`, `lum_name.webp` = light of the rooms. `inventaire_v26.json`: per house footprint, size, triangles, doors [x, y, side, width], floors, rooms, furniture, loot, lamps, light, faults; `ensembles`: where the pieces of a farm / of the manor stand. `vues/`: contact sheets.
## What there is
- `maison_cha_21..26` six chalets, `maison_ron_21..24` four log houses (honey, red, grey-blue, cream).
- `maison_fer_21..26` six farm homes; `maison_gra_21..26` their barns / stables; `maison_rem_21..26` their sheds; `cour_fer_21..26` walls or fences, gate, well, trough, hay, cart, linen, kitchen garden. Put together with `ensembles.ferme_2x` (x, y, tour in degrees, counter-clockwise seen from above; the front of a house looks south, -y).
- `maison_man_21` manor: two floors + attic one walks in (second stairs), two wings, hall with the stairs; `parc_man_21` its park (52 x 50 m): wall, two gates, fountain, hedges. Together: `ensembles.domaine_21`.
- `maison_bou_21..26` shops with the home above: baker, café, garage, hairdresser, bookshop, pharmacy.
- `maison_aba_21..24` broken houses for Valbrune (open roof, boards, ivy, rubble; 22 has a ruined half).
- `maison_rou_21..24` for Ligne 13: diner, fuel station with canopy, motel, fruit stall. Signs on posts are part of the model: totem of 21 at (-9.2, -7.4), of 22 at (7.4, -8.6), of 23 at (-12.2, -6.4), of 24 at (-6.6, -6.4); pumps of 22 at (0, -8.4).
## To do in the game
- One new material, `kit_enseigne26` (`kit_enseigne26_col/nor/arm.webp`, second picture of signs, same layout as `kit_enseigne`): wherever the code knows `kit_enseigne` (v25/code/peaux25.js), let it know this one too.
- Ground of the farms and of the park must be flat within about 0.6 m: walls go down 0.8 m, houses 1.0 to 3.0 m (`bas`).
- Leaves (ivy, flowers, hedges) are painted wood `kit_bois_peint`, one side only, no wind.
- Light of rooms: lamps 140 W and sky 5.9 instead of 105 and 5.2 (`cuire26.py`): a little lighter than the V2.2 houses.
## Tools (`outils/`, on top of v22/maisons/outils, nothing changed there)
`preparer26.py` (once, after MACHINE.md) · `liste26.py` one line per house · `libre26.py` = libre.py + several wings, attic, hall, partitions by hand, clapboards, painted logs · `extras26.py` ivy, flowers, towers, blinds, pumps, posts · `pieces26.py` furniture of shops, stables, garage, more in large rooms · `cours26.py` yards and park · `batir26.py [vite|lum] <house>` · `cuire26.py`, `cuisson26.sh 48 <houses>` light + join + controls + delivery · `controle26.py`, `ensembles26.py` controls · `inventaire26.py` · `planche26.py`, `coupe26.py` sheets · `enseignes26.py` signs.
Large roofs: two or three rows of the picture on one row in relief (`ECO` in batir26.py) to stay under 35k.
## Proven by program
Light still baking for part of the houses: see `lumiere` in the inventory; figures come with the last push.
## Not proven, not done
- Never seen in the game itself: frame rate, wear shader on the painted logs, bots, zombies at the boarded windows.
- `maison_rem_21` (hen house) has one door only. Turrets and the high gable windows are shut. Boards on broken houses are only drawn: panes behind them are whole.
- Fences, linen and blinds: what stops people is a plain box, or nothing (cloth).
## Ugly
- Roof tiles of `cha_24`, `ron_24`, `fer_21`, `bou_24`, `rou_23` are long (0.7 to 1 m) seen from a ladder.
- Doors of barns are plain house leaves made wide. Bales in the barns are boxes of light wood, not straw. Animals: none.
