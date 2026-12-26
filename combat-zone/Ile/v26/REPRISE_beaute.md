# Orders given to the first team (in order)

You raise the BEAUTY of our own browser FPS game COMBAT ZONE (three.js) for V2.6: surfaces, light, air. S=/tmp/claude-0/s/676820219990/scratchpad. Code: S/v25/Final25 (assembled, READ ONLY), data S/plus25 (hard links, never write in place). Your changes: S/v26/beaute/corr.json (list of [file, exact old text found once in Final25, new text]), neuf/beaute_*.js, data/ (new files replacing by name).

WHAT THE PLAYER SAYS: his reference videos (small maps of a big modern game) are the measure « pour le tir, les déplacements, la visée, les armes… les textures, la beauté du jeu, tout ». Not for the maps, which stay ours. He hates black/dark places, desert, neon. His real card (PC, Windows 11) runs V2.5; fluidity matters as much as beauty.
REFERENCES: frames in S/v192/ref/, S/v191/video_*, notes beside them, and S/v25/TIR.md (last part, on surfaces and light, written by the shooting team, maybe not there yet). At most 5 of them looked at, for level only: never copy a picture, a texture or a place; nothing of them goes in the game or the repository.

JOB:
1. COMPARE honestly (S/v26/beaute/CONSTATS.md, 25 lines): 6 true pictures of ours (Clervallon street, inside a house, a small map by day, a skirmish map, Valbrune, weapon in hand close) against the references: what is missing, in order of effect on the eye per ms of card: contact of things with the ground, roughness variation, wetness/dirt/edge wear, detail relief up close, colour variety, indirect light, sun shafts, sky, fog by distance, reflections (one cheap probe per place), foliage light, window light, tone curve, weapon and glove materials.
2. DO the best 5–7 by general rules in the materials (peaux25.js, image.js, air.js, monde.js, foliage), not object by object, so that all maps gain at once: e.g. micro relief and roughness break-up by one shared tile, dirt and damp at the foot of walls and in joints from height/ambient light, edge wear, softer lit shadows, colour variation by house, better glass, better leaves against the light, own air/light setting per map (time of day, sun, sky) with no map dark.
3. COST: measured on the same views before/after: draws equal, card memory +5 % at most, shader work: nothing added on « Rapide »; « Belle » at most +10 % of picture time on the software card at equal size; no new program variants multiplied (say the number). Must link on Direct3D: no loops with gradients, no more than 16 samplers in one program, no undefined maths (pow of a negative, normalize of zero, division by zero): this morning a pass was black on his real card.
PICTURES: the bench S/v22/rue/monts/tour.sh and S/v25/page_noir.cjs with S/v25/etapes25/dessin.cjs (REDUIT=2) take true pictures; before/after sheets reduced to 1200 px, at most 10 looked at in all.
BUDGET: at most ~110 tool calls, no long outputs. RULES: no ElevenLabs call at all, not even for a price. Downloads only if truly needed: CC0 or CC BY only, credited in S/v26/beaute/credits.txt, never from a game; untrusted files in their own new directory, `python -I`. Machine shared by 7 teams (4 CPUs/16 GB, ~2.4 GB disk): one page at a time under `flock S/v25/lourd.lock` with 7 GB free; nice -n 10. Stop only programs you started; delete only your own temporary files by absolute path. No git, no repository, no main. Do not spawn agents. No model identifier in files. Never print keys/secrets.
GOAL: CONSTATS.md by 13:30 UTC, all by about 17:30 UTC. Hand back under 220 words with ONE before/after sheet path, figures, proven / not proven, exact way to merge.

# Its last 60 steps

- [Bash] 
- [Bash] 
- [Bash] 
- Understood: I'll open every page through `tour.sh` (8 GB for a drawn page) and always close it afterwards. Checking the script and re-running the two reads.
- [Bash] 
- [Bash] 
- [Read] /tmp/claude-0/s/676820219990/scratchpad/v26/beaute/vues/_r1.jpg
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- Real pictures of the V2.5 already exist, so I can do the honest comparison without waiting for my turn.
- [Bash] 
- [Bash] 
- [Read] /tmp/claude-0/s/676820219990/scratchpad/v26/beaute/vues/_ours.jpg
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- The new shaders compile and the mini-scene works. Looking at the first before/after.
- [Read] /tmp/claude-0/s/676820219990/scratchpad/v26/beaute/vues/_p1.jpg
- [Bash] 
- [Bash] 
- [Read] /tmp/claude-0/s/676820219990/scratchpad/v26/beaute/vues/_p2.jpg
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Read] /tmp/claude-0/s/676820219990/scratchpad/v26/beaute/vues/_a.jpg
- [Bash] 
- [Bash] 
- [Bash] 
- [Bash] 
- [Read] /tmp/claude-0/s/676820219990/scratchpad/v26/beaute/vues/_b.jpg
- [Bash] 
- [Bash] 
- [Bash] 
- [Read] /tmp/claude-0/s/676820219990/scratchpad/v26/beaute/vues/_c.jpg
- [Bash] 