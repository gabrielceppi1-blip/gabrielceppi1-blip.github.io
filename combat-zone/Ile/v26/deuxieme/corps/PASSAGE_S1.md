# Handover S1: the three skins, finished (25 Dec, 04:26 UTC)
S=/tmp/claude-0/s/676820219990/scratchpad, C=S/v25/corps, W=S/v25/objets/skins, PY=S/blender/env/bin/python. Replaces PASSAGE_O.md for the skins.

## Delivered: S/v25/pret/skins/
corr.json (6 texts; corr_skins.json is the same file, hard link), neuf/skins25.js + tenues25.js, data/ (79 files, 50 MB: six bodies, six menu bodies, seven portraits, six sleeves, Garrigue). assemble.py already knows « S skins » and skins/: just run it again. Final25 of 04:16 was made BEFORE this delivery: it does not have the skins yet.

## What changed since O
- Pictures: `clair()` in W/paquet_skins.py lifts the dark tones (G_ per skin; red faces less), for the matches, the menus and the closed far shapes.
- Shapes (C/outils/pieces2.py): tails now swing up and to the side (`queue_braise` new, `queue_croc`), no longer in the ground when crouched; Escarbille has locks round her face; Vieux-Givre has parted hair instead of a cap.
- `eclat` [.55,.42] in the recipes and heros_*.json: with [1,.9] the hall burnt them. The portraits were taken with [1,.9] on purpose (studio light is weaker): to retake them put [1,.9] back for the time of the shot.
- First-person sleeves: W/bras.py cuts a square of each skin's cloth (bras_<g>.webp); TEINTES[k].bras in tenues25.js (light, repeats, glove shade). Two small texts: camos.js exports `made`, jeu.js porte() reads `.bras`.
- Garrigue: W/garrigue.py (colour pictures) and `sable()` in paquet_skins.py (far shapes): sand cloth, chestnut vest, on the body and relief of the green guard. Ombre stays green. skins25.js replaces D.gens.soldat2; tenues25.js sets REMPLACE.soldat2.

## Proven
- Blind page, whole V2.5: 50 finishers with skins as attacker and victim, 0 error; one of them ended with the victim alive (not looked into; nothing left running). One match of 240 s and one of 300 s with bots in the six skins: no error. That blind run was before the last change (lighter far shapes); the last version was opened in the drawn page, match started, one finisher: 0 error.
- Drawn page (small pictures): hall, shop « Personnages » (six portraits, names, prices), sleeves of Braise, Rive-Morte, Vase-Noire (others before a small change of scale), eight people at 8 m and 30 m, finisher Rive-Morte on Braise.
- Near triangles: 32 218, 36 232, 36 498, 37 449, 38 702, 35 307.
- Names: one search each, no game character found. « Braise » is also the title of a small narrative adventure game (Steam); « Escarbille » and « Braise » are common words.

## Not proven
- Phone and online play between two people wearing skins; swimming, driving, parachute with a tail or a staff; full size pictures.
- Prices 4,49 and 3,49 are the ones proposed by O, not confirmed.

## Ugly, known
- Tail and staff are rigid; lying dead on the back they go through the ground; the staff can go through a wall or a low ceiling.
- Backs against the light stay dark, but readable. The player's emblem sits on the devils' chest plate as a small square.
- Garrigue's own sleeves in the first person are the plain beige ones of everybody.
- In vues/skins.jpg the picture at 30 m is from before the far shapes were lightened and Garrigue's far shape was made sand.

## Commands
- Shape: `cd C; PY outils/pieces2.py h|f <piece>` then `bash W/refait.sh <skin>` (100 s), then the pack.
- Pack: `cd W; PY garrigue.py; PY bras.py; nice -n 10 PY paquet_skins.py --menu` (--menu only when shape or picture changed).
- `python3 W/essaie.py [Final25|corps/Essai]` writes corr_skins.json and tries it on a copy in W/Essai.
- Page: W/essai (port 9957): Ile and f were removed to free space; rebuild: copy Final25 to Ile, `cp -l S/plus25/* f/`, put data and neuf of the pack, apply corr.json unless already in, and in avant.js put `if((window.NM_=(window.NM_??0)+1)>3)return;` before `if(now<apres)return`. Then `bash lance.sh NAME 'skins.js={"n":4,"s":300}'` (blind) or `FIN=.25 DELAI=800000 bash ecrans.sh script:moi.js` (drawn). Once the drawn page reloaded itself at the start of a script (« Execution context was destroyed »); the same script passed on the next try.

## Traps
- W/data and pret/skins/data are hard links: write a new file then rename (the scripts do).
- FICHIERS['p_….webp'] is false in the page: test the json names.
- Bench of skin3.js: its folder W/Sources was removed too; remake it with `python3 W/essaie.py corps/Essai; mv W/Essai W/Sources`.
