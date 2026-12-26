# TEAM X, finishers: handover. S=/tmp/claude-0/s/676820219990/scratchpad, folder X=S/v25/executions
Orders in force: four finishers, random only (no Arsenal page), bots do not use them, one module, few hooks, nothing left running after a match, stop at 03:00 UTC. Own movements and names only.
## The finishers (seconds, decisive moment)
1. `volte_face` 2.9 / 1.15: hand on the shoulder, turned round, knife at the gap of the plate, laid down. Seen in true render: good.
2. `fauche_basse` 2.8 / 1.93: hook of the ankle, knee on the back, one pistol shot. Seen: good.
3. `passe_hanche` 3.0 / 1.79: arm held, thrown over the hip, one punch. Seen: good. Bodies overlap up to 11 cm at 0.5 s.
4. `rappel` 2.8 / 1.45: pulled back by the strap, dropped. Seen: good before the last change (he now stands 13 cm further back).
5. `coupe_fil` 1.6 / 0.62: short one, for zombies and for places with no room. Seen on a zombie: good.
After those renders I changed toes (flat on the ground), contact points and the release of the hands: measured, exported, NOT looked at again.
## Files
- `outils/os22.py` skeleton and limbs, `exe.py` keys and targets, `clips.py` the five movements, `voir.py` quick drawing, `sort.py` export to `data/executions.bin/.json` (108 numbers a row, 2 rows a picture).
- `neuf/executions.js` the whole module; `fais_corr.py` -> `corr.json` (40 texts); `corr_apres_corps.json` (1 text); `data/` + 6 CC0 sounds; `credits.txt`; `livre.sh` -> S/v25/pret/executions/ by rename.
## How it is applied
- `corr.json`: on v21/Final, before or after the other teams: fais_corr.py tries both orders against every corr*.json of v22/pret, v25/pret and corps/corr.json. Last run: 0 missing. P2 rewrote its corr three times tonight and broke one of my texts each time: run fais_corr.py again before assembling.
- `corr_apres_corps.json`: only AFTER P2's `mains25.js` is in place (opens and closes the fingers). Without P2, leave it out. P2 has already changed that line once.
- `neuf/` and `data/` are copied as they are.
## The rule
- Key F (`KeyF`, in the list of keys) or right stick held 0.35 s. Within 1.6 m, 60 degrees of the back, both on the ground, clear line at two heights, player facing him. Not on allies, bosses, dogs, swollen, kamikaze, people in vehicles, water or air. `prenable()`, `cherche()`, `touche()`.
- There is NO melee blow in v21/Final: a short press on F does what it did before (pick up, open). Say it to the boss.
- Room: `tient()` tests posts of 22 cm over all the space the two bodies take, ground included, turned up to 60 degrees; else another finisher, else the short one, else nothing.
- Kill: `tue()`; bonus 50 $ in Battle Royale, 40 XP on small maps, none in zombies. List of kills: « Tu as exécuté X Volte-face ».
## Camera
`X.oeil` in executions.js, after V3.oeil: ten angles, three heights, first free one; comes back in the last 0.32 s. Never measured against walls (counter `camMur` in cent.js is never filled), never seen in the real game.
## Freeing
`avance()`: attacker dies before the moment -> victim gets up; after it -> victim finishes the fall. No news of the death after 0.7 s -> gets up. `X.vide()` when the match ends (AI.clear, hook `propre`).
## Friends
Messages `exe` (who, whom, which, place) and `exe0` (stop). Everybody plays the same movement from the same place.
## What is proven (blind page)
- Old bodies: 5 + 62 finishers (small maps, zombies, Battle Royale): 0 error, 0 stuck, 0 NaN, player never in a wall, 0 running after the match. Slopes were NOT counted there (bad counter, mended since). Once « reste 1 » in solo: probably the victim ending alone after the player fell; not checked.
- New bodies of P2, two pages: host on friend, guest on friend, guest on soldier: same picture both sides, killed once, right line, 0 error. Old bodies: host and guest on soldiers, and player killed half way (friend set free).
- So about 74 so far, not yet 100: the run `c2` (54 more, new bodies) gives the rest, result at the bottom.
## Never tried
People of other sizes and the woman (hands corrected in `mains()`), phone, gamepad, two finishers on the same victim at once, victim in a wall (only the player is measured), strap and blade from close.
## Commands and traps
- `cd X; bash prepare.sh` (with P2) or `SEUL=1 bash prepare.sh` (without; first remove essai/f/{perso_corps25.*,anim25.*,prises25.json}). It rebuilds essai/Ile and puts data in essai/f by rename. essai/f holds hard links: never write in place. Do not run it while a page is opening.
- Many finishers: `cd X/essai; DELAI=400000 setsid nohup bash lance.sh NAME 'cent.js={"T":[["mme","hameau",14],["solo","",16]],"ms":250000}' &` -> log/NAME.log. Scripts: premier.js (one of each), cent.js.
- Friends: `cd X/essai; DELAI=400000 PRIO=1 setsid nohup bash deux.sh 2 amis2.js > log/amis2.log &`. Needs 7 GB free for two pages, else page b dies.
- A page takes 2 to 5 minutes to open; under memory pressure the kernel kills it (« Target crashed »), lance.sh starts again. A page that never gets ready now tells its error (at_x.sh, atelier6_x.cjs). Close: `. ./moi.sh; bash $AT fermer`. Ports 9981, 9982.
- Movements: `cd X/outils; S/blender/env/bin/python sort.py` (40 s, prints contacts, overlaps, sliding).
- Pictures: `cd X; NODE_PATH=$(npm root -g) KINDS=soldat,raid node banc/exe.cjs banc/vues.js '{"n":"rappel","v":"raid","T":[0.3,0.8,1.2,1.5,1.9,2.6],"cams":[[[3.7,1.45,1.6],[0,0.72,0.9],33],[[-2,1.9,4],[0,0.7,0.9],33]],"f":"r_rappel.jpg","w":300,"h":360}'` -> vues/. Reads essai/Ile and essai/f, 15 s.
- executions.js is read before monde.js (import circle): nothing of monde.js at its top level.
## What remains, in order
1. Read c2 below; if fewer than 30 went through, run cent.js again with P2's bodies.
2. Render the five again (six moments, two sides) after the last changes; look at rappel first, then the strap and the woman (`"a":"femme"`, KINDS=femme,raid).
3. Camera against walls: fill `camMur` in cent.js.
4. `python3 fais_corr.py; bash livre.sh`, then the line in PRET.md is already there.
5. For the assembler: the big picture of movements had 3,967 lines with mine, without P2 and V; with theirs I estimate about 4,200, over the 4,096 they aim at. To be counted in the assembled game.
## Result of c2
01:35:49 13478 Mo
page a prête en 101 s
ERREURS 0
== cent.js 01:38:46
(c2 still running at 01:40: read X/essai/log/c2.log; it closes its page by itself)
