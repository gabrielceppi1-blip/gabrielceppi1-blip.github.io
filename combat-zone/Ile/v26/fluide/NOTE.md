# FLUIDITÉ. 26 déc.
## 1. corr_nets.json (4 textes, jeu.js) : À PRENDRE, peut partir seul
« Équilibré » pour qui n'a jamais choisi, ordinateur seulement. Prouvé dans la page dessinée : première visite ; compte 2.5 (« Sans » imposé) ; image rendue noire exprès à l'échauffement → « Sans », image revenue, choix enregistré ; visite suivante (état remis à la main) : reste « Sans ». 12 sortes de comptes hors de la page (outils/nets_node.mjs).
Pas prouvé : image normale en « Équilibré » dans un match ici, joueur qui rallume après un retour (file6.txt, jamais passé), vraie carte.
## 2. corr_gels.json (57 textes, par corr_gels.py) : PAS ENCORE À PRENDRE
S'applique avec toutes les parties (essai de 01:25 : 0 à reprendre), mais la version d'aujourd'hui n'a JAMAIS tourné dans une page. Seule une version d'avant a été mesurée. corr.json = les deux ensemble.
Dedans : formes des balles faites à côté de la page (solide.js, monde.js) ; départ du match préparé pendant le chargement (regles, largages, echauffe) ; matières finies avant la préparation des programmes ; herbe sans programme refait quand la qualité change ; écussons de l'atelier par tranches, jamais en match ; rues et herbe par tranches.
## Mesures (page aveugle, base d'avant Valbrune, UNE mesure de chaque, machine bien plus chargée pour « après » : pas les mêmes conditions)
| pire arrêt, ms | avant | après (version d'avant) |
|---|---|---|
| échauffement | 511 (7 de plus de 200) | 222 (1) |
| départ de l'avion | 197 | 159 |
| avion, chute, atterrissage, combats | 104 | 136 |
| chargement de la grande map | 658, en 58 s | 8 053, en 180 s (7,3 s d'attente de la carte logicielle) |
- Le gros arrêt au départ (5,8 s ici, sans doute les 3 à 5 s de l'autre équipe) vient de l'essai : page aveugle = image noire, veille_image.js refait tous les programmes. Une fois ce piège ôté de l'essai : 197 ms.
- Temps par image en Battle Royale : environ 82 % dans le dessin (three.js), 10 % à replacer les objets. Rien réduit.
Pas mesuré : petites maps, zombies (manches 1 à 5 et 20), Battle Royale entier, téléphone (tel.cjs, à faire : le démarrage est touché).
## Finir (S/v26/fluide, une seule page en file)
bash outils/base.sh (reprend Final26 et lien26) ; bash outils/essai_asm.sh fluide,fondu (rien n'est laissé)
Gels seuls : python3 outils/fab.py corr_nets.json corr_gels.json → neuf.dev.js ; avec le fondu : bash outils/tout.sh → tout.dev.js
Listes (une ligne par page) : PLAN=br PROFIL=1 MAXS=460 N=5 bash outils/une.sh b1 $PWD/base.dev.js ; la même avec n1 et neuf.dev.js ; PLAN=petites JEUX='[["mme",null,"usine"],["survie",null,"valbrune"]]' …
Puis : bash outils/file.sh 5 file1.txt ; lire : grep "GELS\|ERR" log/n1.out
