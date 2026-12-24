# V1.9.2 of COMBAT ZONE: eight maps for two against two (plan of the architect, 24 December, 03:30 UTC)
Read first: /tmp/claude-0/s/676820219990/scratchpad/v191/LISEZMOI.md (rules), then /tmp/claude-0/s/676820219990/scratchpad/v192/outils/EXEMPLE.md (tools), then your map below (same text in cartes/<id>/brief.md).
The eight: cloitre, rotonde, serre, toits, chai, ardoisiere, echouage, theatre. All ours: nothing of the player's films is used, no plan, name or object of another game. Never a desert, neon or futuristic thing.

## Rules of the ground, the same for all
- About 37 × 24 m. Starts at x = ∓16.5, hidden behind a screen; a mirror x → −x for walls, floors, stairs, covers; what is decoration may differ. Run from start to start 7 to 9 s by the shortest way, 12 to 15 s by the longest; both teams at the same distance from the flag (less than 1 m of difference: controle.txt says it).
- Three lanes (north, middle, south) joined at x = ∓6 and 0. One strong thing in the middle: through, round, above or under. Two or three heights, each with two ways up (one a side), 1.6 m wide or more; nobody can stay on top without being seen from two places.
- A cover every 4 to 6 m: low 0.95…1.05 (shoot over it), high 1.9 or more. No view longer than about 24 m, none from start to start.
- The sun comes from the south (or the south and a little to one side), never along the axis of the starts.
- The flag of the last seconds: free ground of radius 3.4 m round it as far as possible, reached from three sides.
- Matter everywhere, as in the pictures of reference: thick walls, torn edges, plaster that comes off on bricks, real slabs, rubble, beams, plants, things left by people; nothing square, empty, floating or cut. Inside corners need light too (a lamp, a hole).
- Beyond the limits one sees something true (30 to 60 m of it): the game adds its own hills, trees and sky (autour), the map gives its near backdrop (no collision).

## What the integration must do in the game (one person, after 04:15 UTC, not the builders)
1. `monde.js`: `files` must skip the new packs (regular expression `^plus_(?!esc_)\w+\.json$`), else all their pictures load at the start.
2. `outils/jeu/cartes_esc.js` → `neuf/`: `poseEsc(id,{lire:bytes,json,tex,y0})` gives {o, K, col, vue, nav, tick}. In `enter(id)`, after plan(): when `m.K.esc`, `extra.add(E.o)`, then one solid `{o:await Solid.doux(E.col), x:0,y:0,z:0,c:1,s:0,k:1,r:…,lo,hi,n:'esc_'+id,b,R}` pushed in `solids` and in every cell of `grid` it covers, and `A['esc_'+id]={name,parts:{near:[]},col:{n:1},vue:await Solid.doux(E.vue,true)}` for the bullets. The materials are dressed by `habit()`; air.js `habille()` adds the mirror of the puddles by itself (word « humide »).
3. `cartes.js`: one line per map: `{id,t,s,mini:1,esc:1,n:4,lim,bord:'rien',autour:'foret'|…,plat:1,o:'',semis:[],A,B,sol:(x,y,h,d)=>d<1?5-3.2:h,…}`: the ground under the map sinks (y0 = 5), the hills begin beyond; `AIRS[id]` = carte.air of the sheet. Sun shadow camera ±26 m on these maps (sharp shadows).
4. Bots: `ia.js survey()` reads W.terrain, one level. For `K.esc` take `nav` (160 × 160 squares of 0.7 m, height in cm, −32768 = closed, row 0 = z −56): wall[i] = closed, and the height of the ground = nav; two neighbours are joined when their heights differ by less than 0.5 m. They already follow W.under().
5. `modes_plus.js`: `cartesDe('esc'|'tournoi')` = the eight maps first; `terrains` not needed (mini: its own A and B), ring at `drapeau`; the three `cam` serve the presentation; `vues/plan.jpg` the small map.
6. WEIGHT: the page is at 418.6 MB for a limit of 419.4: eight maps weigh 45 to 65 MB. Something must be taken out or thinned (film.webm 11.4 MB, plus_dedans.bin 55 MB, relief pictures…): the boss decides BEFORE the assembly. Pictures esct_* are shared: they count once.

