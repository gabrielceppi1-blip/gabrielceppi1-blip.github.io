# Farms, manor, chalets, log houses, shops: NOT to be put on the old MONTAMBRE (decision of 25/12, 21 h). Kept for MONTAMBRE 2
Nothing of this folder goes online. `fermes.py` + `places.json` + `corr.json` put 42 pieces on the old map and were proven there; the method goes to the new map as it is.
## To use again
- `outils/monde.py` + `cherche.py`: where a box of a given size fits (12 directions, slope, roads, rails, houses). `affine.py <ensemble> x y`: best place to the metre, gate turned to the road or to a path. `outils/loupe.py`-like close-up: `tmp/loupe.py`.
- `fermes.py`: flat ground under a whole farm, banks of an even slope chosen among 20 (`talus`, how far it reaches), nothing touched near roads (4.4 m), rails, houses that stay; drive from the gate to the road that climbs evenly; trees and things whose shape meets a wall taken away (grid of the true collision, 25 cm); sol / ombre / carte pictures painted.
- Room needed (with a flat ground): farm 42 x 30 m, manor and park 53 x 53 m. Gates: `portail` in places.json. Good drives: under 20 %.
- The yards and the park are places, not blocks. Four corrections (`corr_fait.py`): HOUSE of monde.js (one common mesh far away), masque of nature.js (the lawn of the park keeps its grass), ia.js + iles.js (the bots feel low walls, gate, well between two squares of 2 m; without it a yard is a wall for them). 0.2 s once at the start.
- Tests in `atelier/essais`: lieux_f.js (loot, doors, floors, holes, closed pockets), murs_robots.js, br_f.js, dessins.js (drawings of the fullest view, same places before / after), auto_f.js.
## Measured on the old map
99 doors of 99 both ways; 4 893 places of loot all reached on foot, floors included; 0 hole on 132 404 points; 3 whole Battle Royale of 59 bots (last zone at the manor, two farms), 0 error, 0 stuck; drawings of the fullest view 1 249 → 1 253, triangles +0.8 %. 61 MB of models more.
Not done: the pick-up through the gates, true pictures.
## Faults found in the models
- `maison_cha_26`: terrace 1.45 m high, steps end 9.6 m in front: flat ground needed over [-8.7, -10.6, 5.9, 5.9], or nobody can go in.
- `d_cuisine_armoire` (kitchen cupboard) is asked for by 24 houses (8 new ones, 16 old) and is missing from the pack of furniture since V1.8: one bumps into nothing, and the light of the pieces after it is read at the wrong place. Put back by `fermes.py` from `meuble/` (same picture, 42 KB). To take into v26/caisses.
- 84 places of loot in the barns lie inside stalls or hay: list `butin_oter` of places.json.
- Turrets of manor, `fer_25`, `bou_25`: closed, empty. Upper floors of two houses out of three: too steep for the bots (as in the old houses).
