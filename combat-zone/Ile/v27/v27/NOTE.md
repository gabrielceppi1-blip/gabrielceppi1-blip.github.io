LIVRABLE 1 : S/web/v27_livrable1, +1.7 Mo sur le site (982 Mo -> 983 Mo : l'ile deja en ligne, 27,8 Mo, est remplacee), preuves : partie entiere a 59 bots 0 erreur (log/b3), 21 portes sur 22 (log/d1), Moulin et Quai 7 jusqu'au bout 0 erreur (log/d2), passages multi / Escarmouche / zombies / ile avec le vrai fichier m2.js, 980 programmes 0 rate (log/e1).
Poser : `python3 S/v27/v27/outils/pose.py S/web/v27_livrable1 S/enligne/combat` (essaye a blanc le 27 sur une copie du site : pareil a l'octet). Actif seulement aux adresses #m2 et #g2 ; tout le monde garde le jeu d'aujourd'hui (jeu.js pareil a l'octet).
Zombies : ancienne lumiere rendue (ordre du 27 dec. ; ligne lieux_g2.js dans UN, corr_tout.py).

# V2.7 ASSEMBLÉE : l'île Montambre 2, le multi, les zombies et le tir dans UN programme (26 déc.). S = /tmp/claude-0/s/676820219990/scratchpad ; V = S/v27/v27 ; on n'écrit que dans V
## Le lien d'essai
http://127.0.0.1:8761/v27/#m2 (sur l'île) ou #g2 (jeu normal, petites maps en nouveau). Dernier état prouvé mis de côté : S/web/v27_garde (outils/garde.sh).
## Comment c'est fait
- `outils/monte.py` : Final26 + beauté + base + tir + carte + corrections de tout, PUIS celles de multi (`corr_multi_src.json`, `rendu_retouches.json`, `multi_neuf/`), PUIS `UN` (corr_tout.py) : ce qui fait vivre les deux ensemble.
- Deux faiseurs d'image dans la page : celui de l'île (neuf/m2.js) et celui des petites maps (multi_neuf/g2.js). `RN.R` = celui qui sert ; `RN.ile` = on est sur l'île ; `RN.m2` = la grande map de cette page est Montambre 2. Téléphone : les petites maps gardent l'ancienne image.
- `outils/prends_multi.py` reprend la dernière version de v27/multi (à refaire puis monte.py, lien.py).
- Une seule adresse à changer : `window.M2_OUVERTE` (posé par lien.py --normal) ouvre le choix à tout le monde.
## Refaire
1. Île : `cp S/v27/carte/pret/* pret/ ; cp S/v27/carte/neuf/*.js S/v27/carte/outils/corr27.json carte_neuf/ ; python3 outils/donnees_m2.py` ; si un modèle a changé : effacer data/m2_murs.*, donnees_m2.py, lien.py, `AVANT="window.M2_MESURE=1;window.M2_VIDE=1" bash outils/page.sh murs murs,mesure 5`, donnees_m2.py.
2. `DEV=1 python3 outils/monte.py && python3 outils/lien.py`
## Étapes
- 11 h 05 : île neuve posée (158 fichiers, murs et mesure refaits), enseignes repeintes (outils/signes.py), programme commun construit ; 9 vues de l'île regardées, 0 erreur (log/a1, vues/P1.jpg).
- 27 dec. 9 h 27 : portes, multi, passages entre cartes prouves ; LIVRABLE 1 mis de cote.
- 27 dec. 23 h 10, VICTOIRE vue (log/p5, vues/vic_planche.jpg) : un robot non protege gagne sur l'ile (0 mort, 15 elimines, 10 min 52). A partir de 25 vivants, les bots avaient 1 point de vie, DANS L'ESSAI SEULEMENT (gagne.cjs) ; sans cette aide, il finit au mieux 7e. L'ecran de victoire s'affiche (Dernier en vie, 1er, elimines, temps, Relancer), dure 8 s, puis le menu revient, et une nouvelle partie part a 60.
- PORTES : 152 portes sur l'ile (161 comptait autre chose), toutes s'ouvrent, calcul des deux cotes (log/p4 porte161, p5 porte70). Celle qui « ne s'ouvrait pas » (maison_gra_21) est le 2e battant d'une porte double : l'essai l'avait deja ouverte avec le premier. Rien a corriger.
