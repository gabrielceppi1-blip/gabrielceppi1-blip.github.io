# The two bases of every character: MAN (homme) and WOMAN (femme). Common format (corps, 02:14 UTC)

> **CHANGE 02:20 UTC: 33 bones instead of 29** (the first 29 do not move, four are ADDED at the end): **29 L Coude, 30 R Coude, 31 L Genou, 32 R Genou** = half of the bend of the elbow / of the knee. They sit on the joints 8, 16, 11, 19 (`VERS=[8,8,16,16,7,15,8,16,11,19]`), turn = `R[29]=slerp(R[7],R[8],.5)`, 30: 15,16; 31: 10,11; 32: 18,19. Without them an elbow bent at 130 degrees loses more than half of its thickness.
> **pose** (squelette.js): `TOUT=33`, this VERS, and four lines in `partage()`; nothing else. If you stay at 29 nothing breaks: the loader looks at `SQ.LARG/3` and gives these points back to the forearm / the calf, only the elbow is less round.
> **Sources**: the bases are no longer Rocketbox (order of 02:19): the boss is choosing one man and one woman of studio level. Skeleton, format and tools below do not change.
> **Files**: the soldiers of the matches stay in `perso.bin/perso.json` under their names (outils/reunir.py builds them again). A skin of its own keeps its own pair of files (persos_neufs.js) with `"S":24` in its levels.
> Baked arms: in `vise`, `marche`, `recharge`, `accroupi` the right wrist is bent by 100 degrees and the elbow by 132 (a true wrist stops at about 70): this is the twisted wrist of the player. It is in the movement, not in the shape: near bodies need the pose of squelette.js.

**Sources**: Rocketbox (MIT). homme = Sports_Male_01 (true bare body: arms, chest, legs, face, hands), femme = Sports_Female_01; dressed ones on the same skeleton. Both bases have THE SAME JOINTS (the rest of anim.bin, below): the woman is only narrower in her shape. Same height, same hit shapes.

## Bones: 33. The 22 + weapon do not move, 6 are added at the end
0 Pelvis, 1 Spine, 2 Spine1, 3 Spine2, 4 Neck, 5 Head, 6 L Clavicle, 7 L UpperArm, 8 L Forearm, 9 L Hand, 10 L Thigh, 11 L Calf, 12 L Foot, 13 L Toe0, 14 R Clavicle, 15 R UpperArm, 16 R Forearm, 17 R Hand, 18 R Thigh, 19 R Calf, 20 R Foot, 21 R Toe0, **22 weapon**, then
(added first:) **23 L Tors1** (forearm, middle: HALF of the turn of the hand round the forearm), **24 L Tors2** (forearm, end: the WHOLE turn), **25 R Tors1**, **26 R Tors2**, **27 L Bras** (top of the upper arm: HALF of its own turn), **28 R Bras**. No finger bones: fingers are baked closed (right on a grip with the index on the trigger, left round a fore-end).
Parents 0..21: -1,0,1,2,3,4,3,6,7,8,0,10,11,12,3,14,15,16,0,18,19,20.
Rest (metres, x right, y up, forward -z), man AND woman, same as TETES of vue3.js:
0:0,.8952,0 1:0,1.0154,.0016 2:0,1.1685,.0086 3:0,1.3212,.0197 4:0,1.5208,.0122 5:0,1.5871,-.0081 | L 6:-.0728,1.4594,.0236 7:-.2104,1.4281,.0254 8:-.4161,1.2299,.0192 9:-.5876,1.0456,-.0809 10:-.0884,.8952,0 11:-.1095,.497,-.0163 12:-.117,.1016,.0145 13:-.1511,.0024,-.1193 | R 14..21: same with x > 0. Top of the head 1.80.
A matrix is always « where the point at rest goes » (pose x inverse of rest), as in anim.bin. anim.bin itself does not change (23 columns); the loader ADDS the 6 columns in memory (33 x 3 dots wide in the picture `anim`; `raw`, NB = 23 and GUN = 22 do not change in the code).
The six are never animated by hand: `neuf/corps.js` (mine) gives `OS, PARENT, REPOS, torsion(m)`: m = array of 33 x 12 numbers (3 lines of 4, like anim.bin); reads 6..21, writes 23..32. **pose**: call it at the end on your own matrices, nothing else to do.

## Points: 24 bytes (`"S":24` in the level), FOUR bones
int16 x3 place (/32767*2.5) · u8 haut (share of the upper body, kept) · u8 pli (hollows) · int8 x3 normal · int8 peau (0 cloth .. 127 skin) · then uint16 x2 place in the picture (or u8 x4 colour when `teint`) · **u8 x4 bones · u8 x4 weights (sum 255, biggest first)**.
In the page the attributes are `os` (vec4) and `poids` (vec4) for the new bodies AND the old ones (old: the two last are 0), so one shader for all.

## Files of a body (one pair each, picked up by themselves)
`corps_<name>.json` = {"base":"homme"|"femme","lod":[4 levels: {v,nv,i,ni,S:24[,big][,teint]}],"trou":1 if holes in the picture,"tard":1 for a skin of the shop (its pictures are only opened when somebody wears it)} + `corps_<name>.bin` + pictures `p_<name>.webp` (colour, 2048x1024) and `p_<name>_n.webp` (r,g = relief, green up; b = roughness). They WIN over the body of the same name in perso.bin. Levels: about 14000, 5000 triangles with pictures, then 1700 and 620 closed, coloured by points.
« Which base »: `base` in the json; `PP.base(name)` in the game.

## To make a skin (persos)
`corps/outils/corps4.py` (ready about 02:25; same way of writing as base6/match.py): `W=torsion(P,W22)` (22 weights at the common rest -> 33), `PK=Paquet4(); L.append(PK.met(P,N,UV_or_colour,W,F,ao,mat,couleur=False))`, `ecrit(name,base,L,PK,trou,tard)`. All from the common rest (`repos` of base6). Take your weights on the bases with `poids_base('homme',P)` = the smooth four-bone weights of the nearest skin.

## 02:32 UTC: IT RUNS. How to make another body (femme) with the same tools
The man (soldat, soldat2, raid) is made by three scripts of S/v191/corps/outils (Python of Blender: `S/blender/env/bin/python`); picture of the result: S/v191/corps/vues/h1.jpg.
1. **Your own folder**: `export CORPS_OU=/tmp/claude-0/s/676820219990/scratchpad/v191/femme/` (with `f/` and `sortie/` in it): corps4.py and match4.py then read and write there. Never write in corps/.
2. **The menu body** (all the triangles): write `sortie/homme_<n>.npz` with P, N (n x 3, metres, x right, y up, forward -z, feet at 0, at the rest of `tete`), T (n x 2, place in the picture of the match: page a = left half u 0..0.5, page b = right half), W (n x 52: weights on the bones of heros_soldat.json `os`), part (n: 0 cloth, 1 vest and pouches, 2 gloves, 3 boots, 4 helmet, 5 goggles, 6 balaclava, 7 headset and straps, 8 skin (and hair), 9 eyes), F (triangles x 3), tete (52 x 3: her own joints); and `f/heros_<n>.json` + `f/perso_heros_<n>.bin` in the format of the menus. `outils/homme.py` does all this for the man: copy it, change `lit()` (parts.py) for your model: what matters is the rest pose of heros_soldat.json (R from her limbs to the ones of H0) and the trunk weights by height (block « The trunk bends as one piece »): this is why the vest never pierces.
3. **The match body**: put the two pages at 2048 in `sortie/match_<n>_a.png` and `_b.png`, then `python S/v191/corps/outils/match4.py <n> femme images`: closes the fingers on the weapon, brings her to the common rest (joints of the man, her own width stays), 4 levels (budgets in BUD, or yours in `sortie/budget_<n>.json` {"tissu":[near,middle],...}), 33 bones, writes `sortie/corps_<n>.json/.bin` and `f/p_<n>.webp` (4096x2048).
4. **Relief**: `"relief":"<x>"` in heros_<n>.json: the menus read heros_<x>_a_n.webp, _a_r, _b_n, _b_r and the match p_<x>_n.webp (r,g relief, green up; b roughness). `outils/peint.py` repaints the pictures (cloth made of our own camouflage in space, folds read in the relief): copy it.
5. **In the game**: `python3 S/v191/corps/outils/reunir.py` builds perso.bin; for a body of your own give me the pair `sortie/corps_<n>.*`: or keep it as a file of its own read by persos_neufs.js (levels with "S":24).
Bench: `node banc/corps.cjs essais/c2.js '{...}'` (people) and `essais/plis.js '{"f":"p.jpg","k":"<n>"}'` (elbow, wrist, knee, hip, waist, shoulder at 30/60/90/120 degrees) in S/v191/corps: copy banc/ and these two.
**Watch**: `PP.poignet(a,M)`: matrix of the left wrist of somebody as he is drawn, for a model of montres.js (its own axes, already at the size of the sleeve). Measures per base in neuf/corps.js (POIGNET).
**Parts in the game**: `PP.derive(name,from,[4,5,7],true)` hides parts by their number; the shade and the drawings of an outfit go on part 0 (cloth), the shade alone on the others, nothing on 8 and 9.

## 03:05 UTC: FINAL STATE (corps)
- **Joints**: the bodies are now exactly on their bones. (The old raid stood 4.5 cm too high: match4.py now lets the lower legs make up for the height of the boots.) Top of the helmet 1.84 m for the bare face, 1.87 m with the goggles up. Head joint 1.587, eyes at about 1.70.
- **Outfits** (kinds): soldat, soldat2, raid (always loaded); foret, nuit, neige, brique, acier, ocre (`tard`: their picture comes with the first one who wears it, until then they are dressed like the outfit they come from). TENUES/TEINTES point to them with a neutral shade [1,1,1].
- **Levels**: about 28 000, 9 400, 2 500, 700 triangles, changed at 6, 16.5 and 46 m. 60 people from 3 to 130 m: 681 000 triangles against 629 000 in the 1.9, and the same time (30.7 ms against 31.2, drawn by the processor).
- **Watch**: neuf/montre3.js `auBras(parent)`; vue3.js (third person) and heros.js (`S.montre(id)`) wear it; for the others `PP.poignet(a,M)`.
- **Assembly**: corps, then pose without the four edits of corps/a_poser_avec_pose.json, then femme, touche, mouvement: tried together, every edit finds its place.
- A test must give the time to the drawing: `cz.draw(1/30, now)`. Without it the arms of the third person are NaN (in the 1.9 too): this is the test, not the game.

## 03:12 UTC: THE WOMAN (written by the workshop « femme »)
- **Kinds**: `femme` (Louve, always loaded), `banquise`, `eclipse` (`tard`, `comme:'femme'`). List: `FEMMES` in femme/neuf/femme.js; outfits in femme/neuf/femmes.js (it adds them to TENUES, TEINTES, EUROS, REF by itself). Her shapes for the matches are in a pair of files of her own, f/perso_femme.json + .bin (32 300, 9 500, 2 500, 700 triangles, 33 bones, S 24; the name starts with « perso » because bytes() forgets the other .bin after one reading): nothing to put in perso.bin.
- **Menus**: heros_femme.json, `de:'femme'` for the two others, `relief:'femme'`, `trou:1` (page b has holes for her hair: alphaTest .4), `base:'femme'`.
- **Parts**: same numbers as the man (0 cloth, 1 vest, belt and pouches, 2 gloves, 3 boots, 4 helmet, 7 headset and straps, 8 skin and hair, 9 eyes); no 5 nor 6.
- **To corps, if you still have time**: her sleeve measured on the final body, at .93 of the forearm: centre .001/.0016, half sizes .0321 x .0404. With the same margin as the man, POIGNET.femme would be [.93,.001,.0016,.0327,.0398] (yours, .0355 x .0425, leaves about 3 mm of air). In the menus femme/corr.json already makes the strap .79 of the man's.
