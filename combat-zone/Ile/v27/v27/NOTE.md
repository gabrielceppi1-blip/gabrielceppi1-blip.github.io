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
