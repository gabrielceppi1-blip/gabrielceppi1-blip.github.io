# Ligne 13, new look (V2.6): the same place, dressed with the models of V2.5 and V2.6
The road, the bus and its five stops, the paths, the machines, phones, generator, stand of the planes, grenades, forge, three gun shops, way of the army (round 21), field of the helicopters (both endings), starts and edge are NOT touched: same numbers in `carte_bus.js`. Only what stands around them changes. Top view: `plan.jpg`. Every change, line by line: `TABLE.md` (85 things replaced or moved, 6 taken away inside sheds that now have their own shelves, 109 new ones).

## What one sees
- Le Péage: the toll of V2.5, the Trévanne garage, a farm instead of the keeper's house, the roadside diner and a farm to the east, a camp round a brazier. Le Motel: the furnished motel of V2.2, its sign with letters of light, a chalet, the petrol station with its canopy and the second motel, both drawn for this map. La Scierie: the sawmill hall and shed of V2.5, two farms, a barn on the inner side. Le Sanatorium: the great furnished house of V2.2 with its lit dormers, a new house and a chalet to the west, a barn behind, the fruit stall across the road. La Carrière: crusher, silos, shed and cabins of V2.5, a chalet and a log house across the road. In the wood: three houses.
- 32 buildings instead of 16, no kind twice within 60 m, every one of them entered.
- Our own small pieces (`data/l13_*`, 39): five stop posts « 13 » with the name of the place and a lamp, the sign MOTEL DU COL, five direction posts, guard rails, milestones D13, snow poles, braziers, 22 strips of gravel laid along both edges of the road on its true ground.
- Mist a little lighter (density .031 to .026, colour .335/.365/.39 to .42/.44/.45) and lamps and closed windows lit at .8 instead of .37: warm marks from one place to the next, nothing black.

## To assemble
1. `corr.json`, 16 corrections [file, old text found once in v25/code, new text]: `carte_bus.js` (12), `nuit.js` (reads `nuit` in the air of a map), `decor_liste.js` (2: a step ladder and a tool trolley out of the way of the garage), `decor.js` (posters also on walls of houses up to 90 000 triangles, on this map only: the sanatorium has 75 000), or take `neuf/carte_bus.js` as it is with the three others.
2. `data/l13_*.json/.bin` as packages `plus_l13_…`, format and pictures of the V2.5 industry pack.
3. `data/paquets.json`: for each model used, where its package is. 16 houses come from the branch claude/nice-goldberg-sjvjoy-maisons (v26/maisons/pret, state 2dbec6a), the four `maison_rou_*` among them; their new picture `kit_enseigne26` needs the change in peaux25.js written in the NOTE.md of that branch. A model that is missing is skipped by the game and leaves an empty place.
4. `pas_dans_charge_liste` in the same file: 56 names to add to charge_liste.js (run its tool again), else they are read at the start.
5. If a house is changed or moved, run `outils/tour.sh` again: the strips of road edge follow the ground, and the ground follows the houses.

## Proven by program (`outils/plan.mjs` runs the true placing code of the game, `outils/verifier13.py` reads its result)
- The strips of road edge lie 2 to 5 cm above the ground everywhere.
- Bus way, 547 m, width + 0.6 m: free. (Today the toll and a cabin stand inside that margin.)
- On foot from the start: all machines, phones, stands, shops, stops, the way of the army and the field of the helicopters are reached; nothing stands on that field. One machine (-3.6, 86.98) stands right against the front wall of the sanatorium, its middle 37 cm from it: to be looked at in the game.
- 32 houses of 32 entered. Two free doors at least for the 26 whose sheet lists its doors. The toll and the sawmill are open halls; the chapel and the three site cabins do not list their doors: entered, but their second way out was not checked.
- Overlaps, porches, canopies, pumps and posts included, buried steps left out: 12 pairs, 10 of them as today (tyres, barrels and logs side by side or stacked, the pile of cars, the pillars of the gate in its wall, suitcases against the toll), the log pile among them; new: two barrels moved together, a crate thrown at random against a container. Nothing new in the air or sunk; the 12 small gaps left (up to 55 cm: a wood pile, fences, the stone bridge) are those of today.
- Places where the dead can rise, 30 to 58 m from a stop: 49 to 72 % of the tries are good (59 to 77 % today); the game tries 60 times.

## Not proven
- Nothing was run in the game: no true light, no frame rate, no bots, no dead inside the houses. Near triangles within 40 m of a stop go from 88 000–220 000 to 173 000–352 000 (all at the near level, trees not counted): to be measured on a phone.
- The old models have no shape in the repository for some kinds (toll, motel, sanatorium, sheds, cars): the comparison « today » uses their boxes. The cars are checked as boxes too: the game puts its V2.5 cars there.
- Doors on this map stay open holes (portes.js works only in the Battle Royale).
- `nature.js` adds bushes and grass afterwards; they were not looked at. Posters (MOTS) keep their places and look for the nearest wall: not seen.
