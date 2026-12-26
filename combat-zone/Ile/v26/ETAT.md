# État de la V2.6, partie par partie (tenu par l'assembleur) — 25 déc., 21:40 UTC
Déjà envoyé : lien de 18:20 (jeu.js 61b13bfa…). À envoyer : `S/web/lien26` de 20:47:16 (jeu.js 98cadbd9…, 764 Mo, plus gros fichier 22 Mo, « v2.6 », réseau -13). Commandes et règles : `PASSAGE_A.md`. Nouveautés : `NOTES_V26.txt` (sans les armes : à compléter).
| partie | état | prouvé | pas prouvé | Mo |
|---|---|---|---|---|
| charge, amis | dans la V2.5 | page du lien | à deux en 2.6 | 0 |
| industrie, maisons, ligne13 | dedans | LIGNE 13 manches 1 à 100, deux fins (atelier), bus, 33 places, 32 bâtiments, 10 vues ; manches 1 à 5, 21, 100 par le lien | vraie carte graphique | 23 |
| petites_maps | dedans | 17 cartes 40 à 45 s à l'atelier, 0 erreur ; 8 regardées ; Usine et Quai 7 par le lien | image du menu de La Cale encore de nuit | 32 |
| collisions | dedans, formes refaites à 18:20 | escaliers montés, descendus, remontés par le vrai corps : val_13, val_22, caserne_ind_1, san_01 (pareil en 2.5), pet_01, san_01 et fer_22 de LIGNE 13 | maison_val_18 : mon chemin partait sur le talus dehors, dedans pas encore repassé ; pet_09 : départ de l'essai bloqué | 0 |
| arme contre un mur | réparée (`liaisons26.json`, canon levé au lieu de sortir de l'écran) | vue à 70 et 36 cm, M4A1 et M9 | les 43 autres armes | 0 |
| lieux (pose) | dedans | quatre Battle Royale entiers à l'atelier, un entier par le lien | vus en image dans la 2.6 | 8,5 |
| armes | dedans, 10/10 | dix images, dix en main ; tir visé qui touche avec 6 | tir visé de VSS, MG42, Thompson, AKS-74U par le lien (cible déjà morte) | 6,6 |
| valbrune | annoncée prête, PAS dedans (mettre `true`) | non | tout | |
| poignees, caisses, fondu, fluide, reseau, beaute, routes | connues de assemble26.py, pas annoncées prêtes | non | | |
| deux_maps | attendre : habillage refait | non | | |
| fermes, skins | sorties de la 2.6 | | | |
## À savoir
- Neige sur goudron et dalles des petites cartes : vue à l'atelier en 2.5 et 2.6, réparée dans la 2.6 (quatre textes de sols2.js, `liaisons26.json`), revue sans neige dans le lien. Pas vue dans une image du lien 2.5.
- Les pages dessinées en images entières sont tuées par la limite de mémoire (« Ta carte graphique a lâché ») : passer par le lien avec `REDUIT=4`.
- Essai par clics après une partie de zombies : ma souris tombait sur « Jouer seul » (fenêtre de 480×270) et relançait LIGNE 13. Avec le bon bouton, le Battle Royale part. Pas vérifié à la taille d'un vrai écran.
- Manche 5 sans mort vu en 130 s d'essai, en 2.5 comme en 2.6 : cause pas cherchée.
