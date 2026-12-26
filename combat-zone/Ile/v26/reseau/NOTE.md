# RÉSEAU : le jeu à plusieurs. S=/tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v26/reseau
## Livré
`corr.json` (fait par `fais_corr.py`, textes trouvés une fois dans Final25), `neuf/` vide. Touche reseau.js, echauffe.js, salon.js, regles.js (un texte), jeu.js (deux textes courts).
## Ce que ça change
- **Entrer par le code après le départ.** Bataille royale : pendant le chargement ou l’échauffement il entre avec les autres, ils l’attendent (90 s au plus), à trois ça devient un trio, à quatre une équipe. Zombies : à tout moment (sauf pendant un film et la fin), même si l’hôte avait commencé seul ; il a l’argent et l’arme du début. Ailleurs : il reste dans la salle, on lui dit « Leur partie est en cours », et il joue la suivante. Une salle publique reste fermée pendant la partie.
- **Seul dans sa salle**, la bataille royale commence aussi par l’échauffement, avec le code écrit sous l’horloge ; l’horloge attend s’il quitte la fenêtre.
- **Coupure** : quelqu’un à terre ne perd plus la partie parce que la ligne de son ami est muette depuis 6 s (45 s de patience).
- **Map qui ne se charge pas chez un invité** : il restait coincé (« partie » sans partie, vu 91 s à trois) et les autres l’attendaient ; il quitte maintenant la partie et reste dans la salle.
- Ligne perdue avec l’hôte : le code est redonné pour le retrouver.
## Prouvé (pages aveugles : rien n’est dessiné ; robots à la place des joueurs)
| quoi | code | joueurs |
|---|---|---|
| Bataille royale, grande map jamais chargée chez personne : salle, échauffement, avion, saut, sol, 8 s de combat ; tout pareil | Final25 et Final26, sans mes textes | 2 |
| LIGNE 13, manches 1 et 2, chute et retour | Final26, sans mes textes | 2 |
| LIGNE 13 manches 1 à 5, Valbrune 1 à 4 (puis un invité part), achats, chutes, retours | Final25 + 29 textes | 2 |
| Manche 21 (film, armée, argent, cinq manches de plus), grande fin 2 jusqu’à la victoire, grande fin 1 puis manche 101 | Final25 + 29 textes | 2 |
| Infecté et escarmouche jusqu’au bout, puis la suivante ensemble | Final25 + 29 textes | 2 |
| Zombies : entrer par le code en pleine manche chez un hôte parti seul, partir, revenir, tomber tous, la suivante | Final25 + 29, puis Final26 + 31 | 2 |
| Équipe contre équipe : vote, score, chrono, fin, suivante ; kill confirmé : jusqu’au résultat | Final26 + 31 textes | 3 |
| Ligne vraiment coupée 10 s, tous debout : elle revient, même manche, à leur place | Final25 + 29 textes | 2 |
| Entrer par le code pendant l’échauffement ou le chargement, à 3 et à 4 ; seul puis rejoint ; partir en route | banc sans le jeu (`logique/tard.mjs`), 32 textes | 2 à 4 |
## Écrit, pas prouvé dans le jeu
- Entrer par le code pendant l’échauffement ou le chargement (seulement le banc).
- Coupure de 10 s avec un joueur à terre (page tuée par manque de mémoire au milieu), coupure de 28 s, retour par le code après.
- La map qui ne vient pas chez un invité (`NET.lache()` dans `rate`, jeu.js) ; la patience de 45 s bornée à ceux qui étaient déjà venus ; les mots de la salle d’attente. Ajoutés après les derniers essais : syntaxe et assemblage vus, c’est tout.
## Pas fait
- L’hôte qui disparaît d’un coup (`n_depart.js` écrit, jamais lancé). Vu seulement : un invité qui part.
- Hélicos : appel, arrivée et départ manqué vus pareils des deux côtés ; monter dedans jamais essayé pour de bon (l’essai cherchait au mauvais endroit, corrigé dans `n_fin.js`).
- À trois : bataille royale, zombies, infecté, escarmouche, suivante de kill confirmé (ratée une fois : les fichiers de plus26 ont été remplacés pendant l’essai).
- Véhicules à deux et portes sur la 2.6 : pas refaits (vus en 2.5 cet après-midi par l’équipe d’avant, `v25/amis/log/w5.log`). Il n’y a pas d’ascenseur dans le jeu.
- Le vrai lien, un vrai téléphone, une vraie ligne.
## Essais
- `bash fige.sh` d’abord (ma copie de la V2.6 du moment : elle peut être refaite pendant un essai), puis `bash tour_.sh <Go> <pages> <journal> 'script.js={ARG}' …` (passe par `v25/tour.sh`) ; journal dans `log/`. `touch sans_corr` : la base seule ; `rm base26` : la V2.5. Deux pages : 6 Go, trois : 8.
- Reprendre, dans l’ordre, un morceau à la fois (moins de 10 min chacun) :
```
bash fige.sh
bash tour_.sh 6 2 p1 'n_coupure.js={"cas":[{"s":10},{"s":10,"mort":"a"},{"s":28}]}' 'n_depart.js={"cas":[["survie","ligne","ferme"],["conf","","coupe"]]}'
bash tour_.sh 8 3 p2 'n_soir.js={"pages":["a","b","c"],"nom":"c entre pendant que les deux chargent","m":"duo","entre":"c","quand":14000,"s":15,"dur":6}'
bash tour_.sh 8 3 p3 'n_multif.js={"pages":["a","b","c"],"modes":["conf","inf","esc"],"joue":30}'
bash tour_.sh 8 3 p4 'n_fin.js={"pages":["a","b","c"],"carte":"ligne","armee":0,"fins":[],"exfil":1}'
bash tour_.sh 6 2 p5 'n_depart.js={"cas":[["duo","","ferme"]]}'
bash tour_.sh 6 2 p6 'n_voiture.js={}'
```
- `bash logique/va.sh tard.mjs` (ou `essai.mjs`) : le vrai réseau sans le jeu, sans mémoire. `python3 assemble_essai.py essai=1 avec=reseau out=reseau/essai_out data=v26/reseau/plus_essai` : ma partie avec les autres (copie de assemble26.py plus une ligne).
- `n_coupure` et `n_depart` jettent les paquets des deux pages avec iptables et le remettent à la fin ; après un arrêt brutal, regarder `iptables -S INPUT`.
- L’atelier rend la mémoire comme une vraie carte graphique : 1,1 Go par page au menu, 2 à 3,4 avec la grande map (4,4 avant). `n_multi.js … "encore":1` ne prouve la suivante que si la première s’est finie : prendre `n_multif.js`.
## Poser
Ajouter `'reseau':P('reseau')` à PARTS dans assemble26.py, après `collisions`, et `"reseau": true` dans pret26.json — après les essais ci-dessus.
