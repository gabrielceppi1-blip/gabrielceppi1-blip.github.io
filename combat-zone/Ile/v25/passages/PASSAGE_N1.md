# TEAM N1, people (bodies of P2 + finishers of X): handover, 25/12 03:30 UTC. S=/tmp/claude-0/s/676820219990/scratchpad, C=S/v25/corps, X=S/v25/executions
Read PASSAGE_P2.md and PASSAGE_X.md for the rest; here only what changed.
## Done
- **Crouched bots**: the two lines `v=a.low?1` are gone from `outils/fais_corr.py`: speed 0 as before. The crouched walk stays for whoever really moves low (players, friends).
- **Time of the near ones** (`banc/ab.sh`, preparation alone, warm page, best of 400 rounds): 18 people from 3 to 20 m: 0.21 ms before, 0.21 now; 18 people all within 6 m: 0.21 before, 0.25 now (1.2 times); 60 people: 0.23 before, 0.18 now. How: a hand that holds still is ONE ready shape times the matrix of the hand (`fige` in mains25.js, `ecris` in squelette.js); true searching fingers within 6 m (`DOIGTS`), every second picture beyond 15 m (`LOIN`), both longer through a scope. Within 6 m the columns are the same as P2's to 0.0001. People out of the picture already cost nothing.
- **Repair of a white flash**: seven points of the distant Rouille had no normal -> not a number -> white spots (seen in the hall). `outils/normales.py` repairs, called at the end of paquet.py. The pack of team O (objets/skins/data) was looked at: none.
- **Hall too bright**: the new menu pictures are about twice as light as the old ones, faces were burnt. `eclat` in heros_garde_vert / rouille / sentinelle.json (cloth, then equipment and skin), one text in heros.js; menu25.py writes it. Set by measure against the old bodies. The people behind use their near shape (vitrine.js, 2.2).
- **Finishers**: short one: the man no longer floats 6 cm at 1.3 s. Camera: looks for room at the beginning AND at the decisive moment, fourth height (from above) for small rooms, never inside a slope. All five seen at six moments from two sides, and again close, and with a woman attacking, a woman and a victim of 0.93 size, a zombie: hands touch, feet hold.
## Proven
- Whole V2.5 code and data, blind page: 120 finishers in a row in one page, and 80 + 72 + 46 + 15 before (333 in all), most of them near a wall, blows of a third one on the player in three cases out of four (given by the script, the bots around are awake): 0 error, 0 stuck, 0 left behind; when the player died half way the victim got up. Ends of matches: 0 running.
- Eye against walls after the change (238 finishers): in a wall more than 3 pictures: 1; too near: 2; under the ground: 0; hidden: 0.
- Index on the trigger 34/34 man and woman; menus 7/7; six modes 20 s each; 0 error.
- True pictures: hall (Ombre, Louve), page Opérateurs, end of a match, film of the victory (two shots), four finishers in Hameau: C/essai/vues/n1_fin.jpg, n1_tout.jpg (before the light was set).
- Order of assemble.py replayed: P2 53/53, X 40/40, then 1/1.
## Not proven
- Stairs: victims put on real stairs: the room test refuses nearly all (gare and quai 7: 0 of 140 tries; cité: 10 made, 0 error), so F does nothing there. Never looked at. Slopes: about 65 made, never looked at. One victim in 318 ended more than 35 cm above or below the ground (solo, not found why).
- Friends with the new camera (camera only, the messages did not change); phone; gamepad; two finishers on one victim.
- The time was measured on this processor only, not on a true card.
- The skin of the woman was darkened once more (0.55 -> 0.45) after the last picture.
## Ugly
- passe_hanche: bodies overlap about 11 cm at 0.5 s, hidden by the gear. A leafy bush can stand in front of the eye (leaves do not stop it).
- Portraits of Ombre and Garrigue: the same green man (team O).
## The big picture of the movements
4,206 lines with P2, V and X: over 4,096. The assembler already lays it in several columns on phones that need it (perso.js, PLI). Nothing was shortened. That branch was not tried by us.
## Commands and traps
- `python3 C/outils/essai_ordre.py`: do our texts still fit in the order of assemble.py? Writes nothing in their folders.
- `bash C/essai/monte.sh` rebuilds the whole page in C/essai (then put X/data/executions.* in C/essai/f by rename). Finishers: `cd C/essai; MINI=4600 bash lance.sh NAME 'cent.js={"T":[["mme","",14,1]],"ms":200000}'` (fourth value 1: near walls, 2: on stairs).
- TRUE PICTURES of the whole page: it never got ready in 13 minutes because the menu is drawn at each step of the building. In the workshop's own Ile/avant.js put `if((window.NM_=(window.NM_??0)+1)>3)return;` before `if(now<apres)return`: ready in 70 s. Then `FIN=.25 DELAI=800000 bash ecrans.sh script:ecrans.js` (FIN: size of the pictures). `calm(0)` draws, `calm(1)` does not.
- After Zombies, a match begun by `cz.begin` may keep the flight of the waiting room (field of 50 degrees, nobody near): the scripts skip the waiting room. Seen without finishers too, not seen as a fault for a player, not checked by hand.
