# Working on the second machine (cloud session of its own)
Our own browser FPS game COMBAT ZONE (three.js). Everything here is our own drawing (textures CC0 / CC BY, credited in combat-zone/CREDITS.md).
Set-up (once):
1. `S=/tmp/claude-0/s/676820219990/scratchpad; mkdir -p $S/v25 $S/v22 $S/v18 $S/blender $S/v16; I=$PWD/combat-zone/Ile` (from the root of the checkout, branch `claude/nice-goldberg-sjvjoy`), then links: `ln -s $I/v25/industrie $S/v25/industrie; ln -s $I/v22/maisons $S/v22/maisons; ln -s $I/v22/matieres $S/v22/matieres; ln -s $I/v22/pret $S/v22/pret; ln -s $I/v25/pret $S/v25/pret; ln -s $I/v26/deuxieme/v18/outils $S/v18/outils`.
2. Python 3.13 environment in `$S/blender/env` with `bpy==5.3.1 numpy pillow scipy` (uv or venv + pip; PyPI is reachable). bpy runs without a screen; pictures with Cycles on the processor, small, few samples.
3. The tools expect these paths. A tool that asks for a missing folder: look in the repository first, then write the missing piece small, and say so.
What a finished model is: a pair `name.bin` / `name.json` as in `v25/pret/industrie` and `v22/pret` (near, `moyen`, far levels, collision boxes, doors, lamps, places of loot): read two existing ones and the writer in the tools before starting.
Game checks (robots, true pictures) are made on the first machine: here, check by program (holes, sizes, triangles per level, collisions, doors 1.0 m wide at least, stairs) and by small renders.
