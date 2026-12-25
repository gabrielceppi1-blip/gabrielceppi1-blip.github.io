# Handover of team O: the three skins (written 25 Dec, about 01:42 UTC)
S=/tmp/claude-0/s/676820219990/scratchpad, C=S/v25/corps (P2's wardrobe), W=S/v25/objets/skins (mine), PY=S/blender/env/bin/python.
First job (supermarket, shops, churches, 83 objects, renaming to « Le Panier Cendré ») is delivered in S/v25/pret/; nothing left there except that it had not been tried in the whole game by me.
Last order (00:28): only three skins, man and woman each; no variants, no other skin; covered and strong; readable by outline at 30 m; at most 1.3 times a soldier (about 39 000 triangles near); deliver in S/v25/pret/skins/ + one line in PRET.md + exact hooks for the shop, proven in the blind page; then stop.

## The six bodies
| recipe C/skins/ | shop key | name | near triangles | state |
|---|---|---|---|---|
| braise2_h | braise | Braise | 32 171 | seen in game light; cloth was nearly black in shadow, lightened, remount started 01:39, new colours NOT looked at |
| braise2_f | escarbille | Escarbille | 36 035 | same |
| croc_h | vasenoire | Vase-Noire | 36 451 | remounted 01:35-01:39 with a full bandolier; NOT looked at since |
| croc_f | rivemorte | Rive-Morte | 37 449 | same |
| ermite_h | vieuxgivre | Vieux-Givre | 38 776 | remounted with a robe that follows the calves; NOT looked at since |
| ermite_f | meresorbe | Mère-Sorbe | 35 307 | same, fringe now sewn to the shawl, strap lower; NOT looked at since |
Middle about 9 000 to 9 700, far 2 500, very far 700. They replace nothing of P2: its braise_h and braise_f stay as they are.
Shapes, names and colours are our own; pictures of skin and eyes are the ones P2 already uses (C/matiere/mh); I downloaded nothing for the skins. The six names were not searched on the web.

## Build still running by itself
braise2_h then braise2_f: logs C/log/skins/{m_,n_,c_}braise2_*.log ; finished when C/log/skins/tout_fini exists (deleted at the start).
The pack of 01:39 was made WHILE it ran: the two devils in W/data may be old or mixed. Pack again once it is finished.

## Files
- C/outils/pieces2.py h|f [names] : my shapes, writes C/garde/<piece>_<h|f>.npz (reuses pieces.py through exec).
- C/outils/monte2.py <skin> : monte.py patched in memory: scales, rags, patched wool, hair, forged metal, wood, soft embers, ember eyes, head hidden in a mask.
- C/outils/chaine2.sh <skin>… : the four levels, with the "budget" of the recipe. C/outils/voir25.cjs <skin> out.jpg : quick view.
- W/paquet_skins.py [--menu] : packs the six into W/data (62 files, 47.6 MB). Without --menu the menu bodies are NOT remade.
- W/neuf/skins25.js (list PERSOS25, loader) and W/neuf/tenues25.js (shop). W/essaie.py writes W/corr_skins.json and tries it on a copy of Final25 in W/Essai.
- W/banc/corps.cjs + skin3.js : view in the game's renderer, sources in W/Sources (P2's Essai of 01:31 + my hooks).

## Commands
1. Shape changed: `cd C; PY outils/pieces2.py h robe` (and f). Then `nice -n 10 PY outils/monte2.py <skin>` (about 1 min), `bash outils/chaine2.sh <skin>` (about 40 s).
2. Quick look: `node outils/voir25.cjs <skin> rendus/v_<skin>.jpg` (a 404 in the output is harmless).
3. Pack: `nice -n 10 PY W/paquet_skins.py --menu`.
4. Game light: `cd W/banc; NEUFS=1 SRC=Sources KINDS=croc_h,croc_f nice -n 10 node corps.cjs skin3.js '{"f":"b.jpg","p":[["Vase-Noire","croc_h","M4A1"],["Rive-Morte","croc_f","AK-47"]]}'` -> W/vues/b.jpg (two skins at a time). a.jpg = devils BEFORE lightening; b.jpg and c.jpg are untextured pictures from before the fixes: take them again.

## Traps
- The bundler ignores case: never two folders `banc` and `Banc` side by side.
- These bodies load their pictures late (`tard:1`): a photo taken at once is brown; skin3.js waits 9 s.
- Final25 does not load weapons when given a short list of bodies (`if(!only)`), so the bench uses P2's sources, not Final25.
- Tail and staff are rigid; crouched, the tails go into the ground (seen, not fixed). Bright patches where cracks meet were reduced, not removed.
- C/jeu/data belongs to P2 (hard links): do not write there. The blind page needs 5000 MB free, one render at a time, Blender under S/v16/blender.lock.

## How the shop is hooked
W/corr_skins.json, 4 texts, applied AFTER P2; each found exactly once in Final25 (01:07) and in P2's Essai (01:24):
- perso.js: import of skins25.js; `Object.assign(D.gens,skins25(json,bytes))` after corps25; GENS25 added to the distances PAS.
- menu.js: `import './tenues25.js'` after femmes.js; it fills TEINTES, TENUES, EUROS and REF from PERSOS25.
Groups « Ceux du four », « Rôdeurs / Rôdeuses du marais », « Ermites des crêtes ». Rarity 3 and 4,49 € (devils, crocodiles), rarity 2 and 3,49 € (hermits): my proposal, nobody has confirmed the prices.
Without perso_skins25.json nothing changes. assemble.py does not know this pack yet (order, code and data folders to add); I did not touch it.

## What remains, in order
1. Wait for tout_fini, pack with --menu, retake a, b, c and look: lighter cloth, robe while walking and crouching, fringe, bandolier.
2. Portraits: six `heros_buste_<shop key>.webp`, 300 x 380, transparent (C/banc/portraits.js shows how). MISSING, and heros.js portrait() reads the file without checking: the shop would fail.
3. First-person arms: vue3.js CHEZ has no line for the new bodies and falls back to the one of `soldat`; not checked.
4. Look at the outline at 30 m; not done.
5. Deliver by rename in S/v25/pret/skins/ (data/, neuf/, corr_skins.json): the folder does not exist yet.
6. Blind page: wear each of the six, shop page, a match; not done. See S/v2/LISEZMOI.md and S/v192/ensemble/lance.sh.
7. Sheet S/v25/vues/skins.jpg and one line in S/v25/PRET.md; not done.
