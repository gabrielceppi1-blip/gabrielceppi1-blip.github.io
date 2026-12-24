# V1.9.1 of COMBAT ZONE: how everybody works (read this first, five minutes)

COMBAT ZONE is a first-person shooter in ONE HTML page (three.js 0.170, esbuild, PeerJS for friends): Battle Royale on the map Montambre, small-map multiplayer, zombies. The player (French, plays on a Windows PC) has just received the 1.9 and wants the 1.9.1 **within the hour**: « je peux pas attendre ». So: build what is asked, make it work and feel good, prove it with numbers once or twice, hand in. No rewriting of what works. **Work in small steps that each hold on their own, so that corr.json is ready to be taken at any moment.**

S=/tmp/claude-0/s/676820219990/scratchpad. Repo sources are a copy: never touch /home/user/… nor git. All paths absolute (the current folder jumps back). Commands of 110 s at most, or in the background with a log.

## Rules that are never broken
- **An original game.** Own names, own maps, own drawings, own texts, own sounds. Known games are never copied: no name, no logo, no map, no character, no screen layout, no text of theirs, no model or picture ripped from a game. A rule of play (two against two, one life a round…) may be inspired by a genre; everything one sees or reads is ours. Real firearms keep their real names.
- Realistic, modern, military. Never desert, neon, futuristic, cartoon. Nothing square, cheap or empty.
- All texts of the game in **French**, short, spoken to « tu », no jargon, no English word where a French one exists. « manche », never « vague ». No em dash.
- **Zombies: the rules, the dead, the shop, the economy of this mode do not change** (the player: « il est très bien fait, on n'y touche pas »); only what concerns the way the player himself moves is the same everywhere. Battle Royale only on Montambre. Round 21 with the allied army must stay exactly as it is.
- Nothing is bought, no ElevenLabs, no key, password or token anywhere. No real payment, never a form for a bank card. No personal detail sent to an outside service. The player's videos and photos are never put in the game or the repository.
- Files from the internet: CC0 or CC BY only (never NonCommercial, NoDerivatives or ripped from a game), author and link written in `credits.txt` of your folder; each download in its own new folder; Python that reads them with `-I`.
- Phone: leave it working as it is, no time spent on it.

## Your folder: S/v191/<part>
- `Ile/` is rebuilt at each test from S/v191/Base (exactly the 1.9 the player has just received: 32 weapons, 4 new modes, new menus in the style « Affiche », prestige…) + `neuf/*` (your new files, copied as they are) + `corr.json` (your changes in the existing files). NEVER edit Ile/ or Base/ by hand.
- **`corr.json`** = `[["file.js","exact old text, found exactly once","new text"], …]`, applied in order. Write it with a small Python script `fais_corr.py` that builds the list and checks each old text (`count==1`) against Base with your earlier changes applied. Keep each old text SHORT and precise (other parts change the same files and everything is put together at the end): never replace a whole function when a line is enough, never reformat.
- Put as much as possible in **new files** (`neuf/yourthing.js`) and only small hooks in the old ones: this is what makes the assembly work.
- `f/` = the data files of the page (hard links shared with everybody: NEVER open one for writing in place; to change one, write a new file and rename it over the old name). New data files go there as real files (they are picked up by themselves; packs of objects are named `plus_*.json/.bin`).
- Code style: dense, long lines, short English comments in the style of the files around; French texts. Read the neighbours before writing.

## Trying things (memory is short: 13 GB for ten people)
- `bash un_essai.sh 2 x 'script.js={"arg":1}'` : opens a blind page (nothing is drawn, 2 GB, 25-50 s), runs essais/script.js in it (`A` = the arguments, `return` a text), closes it. In the page: `cz` holds everything (`cz.begin('mme',undefined,'hameau')`, `cz.tick(1/30)`, `cz.AI`, `cz.BR.G`, `cz.MENU`, `cz.W`, `cz.C.a` = the account…), `calm(0|1)`, `go(seconds)`, `vide()`. Look at essais/*.js for the way (waiting for the start of a match, etc.). An error of the page is printed as « ERREURS n ».
- By hand: `. ./moi.sh; bash ../../v15/outils/refaire.sh $DOSSIER; GENRE=aveugle bash $AT ouvrir; bash $AT neuf mode=rien ile=2 w=1280 h=720; bash $AT run essais/x.js s=60; bash $AT ecran vues/menu.jpg` (a true screenshot: the HTML of the menus shows even in a blind page, the 3D does not), `bash $AT fermer`. **ALWAYS close as soon as you have what you need.** One page at a time each; « attend de la mémoire » = wait, work on the code meanwhile.
- `GENRE=leger` (3 GB) shows the 3D with tiny pictures; `bash $AT ouvrir` without GENRE (4.5 GB) the true pictures: rarely, two minutes, then close.
- `bash deux.sh 2` : two pages that play together through a local relay (script essais/deux.js, node side).
- `timeout`, never `sleep` for more than 20 s in a row. Stop only what you started. `cat MESSAGE.txt` in your folder (if there is one) at each step: orders from the boss.

## Handing in
When it is done or at the stopping time given in your task, whichever comes first: `corr.json` and `neuf/` hold ONLY what works; then give the structured report (in it: French sentences ready for the patch note, what was really tried, what is not finished or doubtful). Something half done is left out and said so.

## Size of the game
The delivered file is at 418.6 MB and the limit is 419.4 MB. Nobody adds a data file without saying its weight in the report; code is free.

## The bodies and the tests
- `essais/robot_l.js` (a player made of code, args `{"m":"solo","sec":300,"ms":50000}`), `essais/tour.js` (`tour.js=[["conf",""],["esc",""]]` = a short match of each mode) and the others are examples and tools: read them, use them, write your own beside them.
- A blind page gives about 4 to 6 times real time with 59 bots. Measure BEFORE you change (numbers), then after with the same script.
- Everybody shares 4 processors: no loop that runs for minutes for nothing, no second page « just in case ».
