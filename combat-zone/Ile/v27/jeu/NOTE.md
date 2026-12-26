# Systèmes de jeu de MONTAMBRE 2. S=/tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v27/jeu
## L'idée
Montambre 2 = la page se recharge avec `localStorage.cz_ile='3'` ; `m2j_base.js` dit alors `M2=true`, les fichiers `m2_*` prennent les noms simples (`prend`), les mesures changent (DEMI 768, plans, zone). `M2=false` : tout est comme avant (les corrections ne changent que des nombres remplacés par des noms qui valent la même chose).
## Fichiers
- `corr.json` (écrit par `outils/fais_corr.py`, qui vérifie chaque texte dans Final26, avec les corrections du moteur, et avec le lancement).
- `neuf/m2j_base.js` M2, OUVERTE (à mettre à true le jour J), tailles, zones (PHASES2), SOL2 ; `m2j_zone.js` contour, cercles, places de fin, avion ; `m2j_horaire.js` + `m2j_train.js` (fait à partir de train.js) ; `m2j_tyro.js` ; `m2j_chemins.js` bots (routes, postes, sommets) ; `m2j_carte.js` carte, noms, marque de saut ; `m2j_choix.js` choix dans le menu.
- `data/` : `m2_placements.json`, `m2_hauteur.bin` (outils/donnees.py, à refaire quand v27/carte/pret change), `m2_plan.webp` (outils/plan_carte.py), `m2_lieux.json` (portes et coffres mesurés, étape `mesure`).
## Essais
- `bash outils/verif.sh` (5 s, sans page) : 1000 zones, avions, horaire du train, tyroliennes, filet des routes.
- `python3 essai/monte.py` puis `bash outils/page.sh <journal> menu,voies,br59 5` (vraie page, sol simple + boîtes, rien de dessiné) ; attendre : `bash outils/attends.sh <journal>.log 580`.
- Le sol simple est `essai/corr_sol.py` : il n'est PAS à livrer (l'équipe carte a le sien).
