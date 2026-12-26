# GRANDE FIN N° 2 (V2.1): the script, and who does what
The player (24 Dec): he loves the great ending of round 100, "déjà un truc de zinzin", and wants a SECOND one, much bigger: « encore plus, la cinématique, elle me choque ». His words: « tu gardes les hélicos, ils arrivent encore en plus grand nombre » ; « les pick-up, des gens se tiennent dessus, un peu comme l'armée, ils ont des pick-up, ils se tiennent dessus » ; « l'arrivée du capitaine, super. Après ils partent. Bien, mais pas assez » ; « un truc de zinzin ». Both endings stay in the V2.1 (n° 1 untouched); he looks at both and says which one to keep.
Rules: no real country, no real unit, no flag but ours (two orange chevrons on black); nothing black or too dark (he hates that): golden morning, clear people; zombies of the normal matches never change; the BÉHÉMOTH is the one of round 50, already in the game. No blood close-up. No giant words but the two titles.
S=/tmp/claude-0/s/676820219990/scratchpad. Code base = S/v2/Final (never change), data = S/plusfin (hard links: never write in place). New files: finale2.js, finale2_plans.js, finale2_scene.js (copied from finale*.js, which stay as they are), data prefix `fin2_` (sounds, voices), `plus_finale2.*` (objects), `anim_fin2.*` (poses).

## The film (about 150 s, never more than 165; every shot moves; cuts on the beats of the music)
| shot | s | what one sees |
|---|---|---|
| silence | 6 | As n° 1: he stands alone in the mist among the fallen. Title « MANCHE 100 / LE DERNIER EST TOMBÉ ». At 4.5 s a growl; he turns his head. |
| encercle | 7 | From high above, turning slowly: out of the mist, from every side, a tide of dead (120 to 200, the far ones as cheap copies) closes on this one man. Cut close: his rifle clicks empty, he lets it hang and draws his pistol. |
| phares | 5 | Behind him, in the mist: two headlights light up. Then ten. Then forty. The horn of a lorry. He lowers his arm. Voice: « Baisse la tête, soldat. » |
| percee | 7 | Slow motion: a pick-up jumps out of the mist over a mound, right over the camera, dead thrown aside by the bumper; two more left and right. Then normal speed: they drive round him in a ring, wheels throwing earth. |
| debout | 8 | HIS picture: the camera runs beside the pick-ups. In every bed four to six soldiers STAND, one hand on the bar, the weapon firing over the cab, bodies swinging with the ground, a gunner on the heavy machine gun, our flag beating at the back. Three pick-ups deep in the picture, never two men alike. |
| chars | 6 | A wall (or the edge of the wood) bursts: a tank comes through, then two more; the first fires: flash, ring of dust on the ground, the tide blown open far away. |
| essaim | 7 | A ridge against the rising sun. One helicopter comes up. Then the whole ridge fills: 24 of them (near ones true, far ones cheap copies), they pass over the camera. The picture everybody remembers. |
| cordes | 6 | Four of them hang over the place; ropes fall; soldiers slide down two by two while the door gunners sweep the edge of the wood with tracers. |
| ciel | 6 | The parachutes of n° 1, more of them (70 to 100, mostly cheap copies), the camera among them, falling with them. |
| ligne | 5 | The shields of n° 1 close round him, he is inside at last. One hands him a loaded rifle; he cocks it. |
| colosse | 9 | Silence. The ground shakes, stones jump, the birds leave the trees. The trees at the edge fall: the BÉHÉMOTH of round 50 comes out, roars, takes a wreck and throws it over the line (it lands and rolls, a pick-up swerves). |
| feu | 8 | Everything fires at once: tracers of forty men, tank guns, rockets of the helicopters in salvos, seen from behind the line, then from the giant's side. He bends a knee, gets up again. |
| rapaces | 11 | « Rapace à toutes les unités : couchez-vous. » Six jets very low, their shadow on the men. Bombs. A wall of fire from one side of the picture to the other, the shock wave runs over the grass, the men are bent by it; slow motion: his silhouette before the fire. The giant falls towards the camera, the dust swallows the picture. |
| calme | 6 | Ash falls like snow in the golden light. No music. One soldier lowers his weapon, looks at him, salutes. Then all of them, one after the other. |
| base | 8 | The base rises, faster than in n° 1 (its best parts), the flag goes up. |
| geant | 8 | The arrival of the big helicopter, KEPT, now between twelve others and with two rows of vehicles, soldiers standing on them. |
| rampe, marche, main | 13 | THE ARRIVAL OF THE COMMANDER, KEPT as he loved it (guard of honour twice as long, everybody salutes). New at the end: he takes a badge from his own chest and gives it to him. « Elle est à toi. » |
| depart | 10 | « Viens. On rentre. » The two walk up the ramp together. The helicopter rises; from the open ramp we see the whole army below, all arms up, the vehicles flash their lights, the base gets small. |
| escorte | 9 | Above the forest in the sun: the big one in the middle, twenty-four helicopters in a V, the jets pass above and open five trails of coloured smoke (ours: orange, white). |
| fin | 9 | Slow rise over the valley: columns on every road, smoke, the flag. « LA GUERRE EST FINIE / TU AS GAGNÉ ». |
Then the same figures and buttons as n° 1. « Maintiens E pour passer » as in n° 1.
The lasting things: a rise in three steps (alone / they arrive / the giant), then peace, then the flight. Never the same frame size twice in a row. The sound stops completely twice (before the giant, after the bombs).

## Who does what (interfaces fixed: nobody waits for the other)
**A « mise en scène »** (S/v21/fin2, port 9900): the three finale2 files, camera, crowd, light, smoke, everything in the table; a small bench that opens in seconds or a minute (true modules of the game, only the files of the map « ligne », then « valbrune »), pictures of every shot; frame cost.
**B « matériel, poses, voix, son »** (S/v21/materiel, port 9910): what A shows and the ears hear.
 - `plus_finale2.json/.bin/.webp` (same format as plus_finale) and `finale2_objets.js` exporting `OBJETS2` (merged by A with OBJETS): `char` (tank: hull, `char_tourelle`, `char_canon` apart, wheels or tracks whose picture slides; field `bouche` = end of the gun), `pickup_benne` places: `OBJETS2.technique_debout` = list of [x,y,z,yaw,clip] for 4 to 6 standing men in the bed of the existing `technique` (and `quatre4` if there is a roof rack or a running board), `corde` (rope of 14 m), `drapeau_pickup` (small flag on a rod), `insigne` (the badge given), `carcasse` (a wreck the giant throws). CC0 or CC BY only, original models (no rip of a game), credited in credits.txt. Under 6 MB in all.
 - `anim_fin2.json/.bin` (same format as anim_fin, same skeleton, same loader): `benne_tient` (standing in a moving bed, one hand on the bar, knees soft), `benne_tire` (the same, firing over the cab), `benne_leve` (arm raised), `corde` (sliding down), `corde_arrive` (lands, kneels, looks up), `accroupi_couvre` (bent under a blast, arm before the face), `vide` (looks at an empty rifle, lets it hang, draws the pistol), `leve_bras` (cheers), `salut_lent`, `donne` (gives the badge) and `recoit`, `monte_rampe` if needed. If a clip is not ready A uses the nearest of anim_fin (`tireur`, `garde`, `salut`, `main`).
 - Behemoth: exists (`behemoth` in perso.js/squelette.js). A looks which clips he has; if roar or throw is missing B makes `z_hurle`, `z_jette`, `z_genou`, `z_tombe_geant`.
 - Voices: the free local voice maker of S/v15/voix and S/v16/fin100/voix (dit.py, dit_fin.py, env), the same speakers as n° 1. NEVER ElevenLabs. `fin2_<id>.mp3` + the list of lines with lengths: written by B at once in S/v21/materiel/mots.json as {id:[who,text,seconds]} BEFORE recording, so that A places them.
 - Sounds: a new music of the whole length (`fin2_musique.mp3`) in the same way as musique_finale (free, made by us) but bigger: alone (one held note, heart), drums when the headlights light up, full at `essaim`, silence, the giant (low brass), the blast, silence, then the theme large and warm for the flight; and one bed of noises per shot `fin2_<shot>.mp3`. Under 5 MB in all. Times: finale2_plans.js of A (B starts with the table above, then re-lays on A's figures at the end: one script to run again).
**The main session**: the choice of the ending in the game, assembling, the film for the player, the V2.1.
Budget of the picture: at most 1.5 times the cost of n° 1 (draw calls, triangles) in any shot: near things true, far things InstancedMesh or painted copies; everything is made ready long before, piece by piece, as in n° 1 (function taches), and given back afterwards.

# ADDED BY THE PLAYER (24 Dec, after the first script): « 10 fois plus impressionnante, époustouflante. Des soldats, des camions, des insurgents, des camions blindés… je veux la totale… que ça envoie de la patate de ouf », even if it is heavy for phones and computers.
This wins over the numbers above.
**Vehicles, a whole army and not ten cars**: about 60 seen in the great pictures (near ones true, middle ones InstancedMesh with their men, far ones painted copies with headlights and dust):
 - `camion` army lorry with canvas or open bed, soldiers standing or sitting on both sides, jumping down;
 - `blinde` armoured lorry, big wheels (6 or 8), small turret that fires;
 - `insurge` « insurgent »: a heavy armoured 4x4 pick-up, gunner in a turret on the roof, two men in the bed, **men hanging on the outside, standing on the running boards**, one hand on the bar, firing (our own design or a free original model; never the one of another game, no logo);
 - the `technique` pick-ups with men standing, the tanks, buggies, `quatre4` of n° 1.
**Soldiers**: 250 to 400 in the great pictures (true bodies near, instanced or painted copies far). **Dead**: 300 to 500 in the tide. **Helicopters**: 40 in `essaim` and `escorte`. **Jets**: 9. **Parachutes**: 150.
**One new shot, `armee` (10 s), between `chars` and `essaim`**: the camera flies very low against the whole army that arrives on a front 150 m wide, vehicle after vehicle passing left, right and over a bump, dust, headlights, flags, horns, men standing everywhere, tanks in the middle, helicopters coming out of the dust above them, and rises until one sees how endless it is. It is the poster of the film.
**`colosse` and `feu` go up a step**: the Behemoth knocks a lorry over (nobody crushed close up), tanks drive back while firing, helicopters turn round him in a ring, salvos of rockets, tracers crossing from every side. `rapaces`: three waves of bombs coming nearer, the last one on him.
**`calme` and `depart`**: the whole army seen from above, hundreds of men, all the headlights.
Length: up to 185 s. Weight of new data: up to 24 MB together (B 20, A 4).
**Cost**: three levels, chosen from the setting of the pictures and the measured speed: FORT (all of the above; up to 4 times n° 1), MOYEN (about half of the crowd), LÉGER (as n° 1: phone, small card, light version of the link). The same film, the same story at each level; only the copies in the background change. Never a stop of more than a third of a second: everything ready in small pieces beforehand; if the film falls under 24 pictures a second for two seconds, one level down by itself, without a jump one can see.
**Time**: B delivers at 14:50 UTC, A at 15:45 UTC. Order if time is short: debout, armee, essaim, percee, colosse/feu, rapaces, depart/escorte; the rest may stay near n° 1.

# FIVE TEAMS (12:25 UTC, the player: « mets toutes tes équipes dessus, c'est trop, 19 heures »). This wins over the hours and shares above.
Everybody hands in at **14:00 UTC**; pieces are given as soon as they are good, not at the end.
| team | folder, port | does | touches |
|---|---|---|---|
| A mise en scène 1 | S/v21/fin2, 9900 | silence, encercle, phares, percee, debout, chars, **armee**, essaim, cordes, ciel, ligne; the frame (src/1, 2, 3, 5, 6), levels, FILM.md; joins everything | src/1,2,3,4a,5,6.js |
| E mise en scène 2 | S/v21/fin2b, 9920 | colosse, feu, rapaces, calme, base, geant, rampe, marche, main, depart, escorte, fin | src/4b.js, src/4c.js only, given to A's src/ by rename |
| B poses, voix, son | S/v21/materiel, 9910 | poses left (accroche, saute_benne), music, beds of noises, mix | pret/ |
| C véhicules | S/v21/vehicules, 9940 | camion, blinde, insurge, their far copies, places of the men | pret/ of materiel: plus_finale3.*, finale3_objets.js |
| F foule | S/v21/foule, 9930 | finale2_foule.js: hundreds of soldiers, dead, vehicles with men, helicopters, parachutes as copies; three levels | pret/ of materiel: finale2_foule.js |
**The crowd module (F), fixed form**: `foule(c,O,{niveau})` → `{taches:[f,…] (small pieces that make it ready), met(kind,i,x,y,z,yaw,clip,phase,{roll,pitch,s,tint}), compte(kind,n), tick(dt), niveau(n) (0 léger, 1 moyen, 2 fort: how many are really drawn), vu(on), libere()}`. Kinds: `soldat`, `mort`, `helico`, `parachute`, `camion`, `blinde`, `insurge`, `technique`, `char` (vehicles with their standing men already on them). Clips at least: soldat `debout, court, marche, vise, tire, salut, leve_bras, genou`; mort `court, marche, tombe`. Everything baked from the true bodies and objects of the game at the start (poses in a picture read by the vertex shader), lit by the sun, mist and shadows as the rest, one draw per kind and distance.
**Memory**: a drawing bench of the whole map takes about 4.7 GB and there are 16: A and E may each keep one; B, C and F use benches without the map (under 1.5 GB). `free -m` must show the need plus 1500 before opening; close what you do not use.

# LAST ACT, ADDED BY THE PLAYER (12:35 UTC): « même quand on est parti avec l'hélico, qu'on voie des trucs de fou encore… t'as encore 2 boss qui arrivent… on sort une bombe nucléaire… je veux limite avoir l'impression de voir un film »
After `main` the film looks finished: that is the trap. Then the biggest part. **Team G** (S/v21/fin2c, port 9950, file src/4d.js) makes it; `escorte` and `fin` stay with E, `depart` too, but `depart` now stops at 6 s in the middle of the joy.
| shot | s | what one sees |
|---|---|---|
| depart (E) | 6 | they walk up the ramp, the helicopter rises, the army waves… the picture starts to shake. |
| retour (G) | 8 | Seen from the ramp, then from the ground: on both sides of the valley the forest falls, TWO Behemoths come out together, a last tide behind them. Everybody below runs to the vehicles. « Il y en a deux autres ! » |
| poursuite (G) | 13 | « À toutes les unités, quittez la vallée ! » The whole army leaves at full speed: lorries, armoured lorries, insurgents, pick-ups, men standing and hanging on, firing BACKWARDS; the two giants run behind, kick wrecks away, a jump over a broken bridge or a mound; the helicopter flies just above them. Camera among the wheels, then from the bed of a pick-up looking back, a giant filling the picture. |
| prise (G) | 9 | One giant jumps and his hand closes on the ramp: the helicopter tilts, everything slides. He (us) lies on the ramp, the commander holds him by the vest; he empties the big gun into the fingers; the hand lets go. |
| ordre (G) | 7 | Calm inside. The commander opens a metal case, takes off a cover: a switch. He turns it towards him. « C'est ta guerre. À toi de la finir. » The thumb presses. |
| bombe (G) | 6 | One jet, very high, alone in the blue. The bomb comes off, falls, slow, the two giants tiny in the plain far below; silence, only wind. « Fermez les yeux. » |
| eclair (G) | 3 | White. Everything stops: the birds, the blades, their two shapes against the light. No sound at all. |
| champignon (G) | 11 | The cloud grows, golden and orange, as high as the sky; the ring of the blast runs over the forest, trees lying down in a wave, towards us. |
| onde (G) | 9 | It catches the helicopters: glass, alarms, the big one turns on itself and falls, trees touch its belly… the pilot catches it. « L'onde arrive ! Tenez bon ! » |
| escorte (E) | 10 | Out of the dust into the sun: forty helicopters in a V, the column safe on the road below, headlights, men standing and shouting; far behind, the cloud. |
| fin (E) | 9 | Valley, flag, « LA GUERRE EST FINIE / TU AS GAGNÉ ». |
The bomb falls in a far plain behind the hills, outside the map: the base stays standing (needed for « Continuer »). No real place, no real country, no people hurt in the picture. The mushroom of the 25-kill bomb of the game (effets.js) may help.
G also makes `finale2_vallee.js`: a wide landscape for all the shots in the air (hills over 3 to 4 km, thousands of trees as copies, a winding road, a river, mist, the same light), used by E for `escorte`.
Lines for B (same way as the others): Soldat « Il y en a deux autres ! » ; Keravel « À toutes les unités : quittez la vallée ! Maintenant ! » ; Héron Un « Il nous tient ! Il nous tient ! » ; Keravel « Je te tiens. Tire ! » ; Keravel « C'est ta guerre. À toi de la finir. » ; Rapace Un « Bombe larguée. Fermez les yeux. » ; Héron Un « L'onde arrive ! Tenez bon ! » ; Keravel « Regarde. Cette fois, c'est fini. » Music: joy cut dead at `retour`, then the fastest drums of the film, nothing at all from `eclair` for 4 s, the blast coming late, then the great theme for `escorte`.
Length of the whole now up to 260 s. Hours: A, B, C, E, F 14:00 UTC; G 14:25 UTC.
**Memory**: three drawing benches (A, E, G) do not fit with the full pictures: G and E open theirs with the reduced pictures (data of the light version of the link, S/web/legerv2, or the smallest « textures » setting): under 2.5 GB each.

# LENGTH, BY THE PLAYER (12:45 UTC): « grand max 2 minutes 30 ». THIS TABLE WINS OVER ALL THE LENGTHS ABOVE. Total 148 s.
silence 3 · encercle 5 · phares 3.5 · percee 4.5 · debout 6.5 · chars 3.5 · armee 7.5 · essaim 6 · cordes 2.5 · ciel 2.5 · (ligne: gone, its best picture goes into the start of colosse) · colosse 6.5 · feu 5.5 · rapaces 8 · calme 4 · base 2.5 · geant 5 · rampe 2.5 · marche 3 · main 5.5 · depart 4 · retour 6 · poursuite 9 · prise 6 · ordre 5 · bombe 4 · eclair 2 · champignon 7.5 · onde 6 · escorte 5 · fin 6.5
A film cut like a trailer: every shot begins in the middle of its action, one strong picture each, no waiting. A shot may take one second from its neighbour of the same team, the total never goes over 150 s. Few words: at most one short line in a shot, 16 lines in the whole film; a line may run over the cut. What was made longer is cut to its best seconds, not played faster.
