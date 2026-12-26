# TOUT : assemblage de Montambre 2 (en cours). S/v27/tout. `python3 outils/donnees_m2.py` (donnees) puis `DEV=1 python3 outils/monte.py` (programme) puis `python3 outils/lien.py` (lien d essai S/web/m2) puis `bash outils/page.sh <nom> <etapes> 6`.
1. Assemblage fait : Final26 + moteur 23 + jeu 77 + carte, 0 correction perdue.
2. Île branchée (neuf/ile_m2.js, kit, rendu, m2.js, outils/corr_tout.py) ; murs mesurés (etape murs, data/m2_murs.*), portes et coffres mesurés (etape mesure).
3. Vues dessinées en jeu (outils/etapes/vues.cjs, vues/a.jpg) : l île entière est belle et jouable ; partie de 59 bots en aveugle jusqu au bout (log/br1.log).
4. Placements avec étages, portes et coffres mesurés (322 coffres dont 33 dorés, 165 portes). Partie entière à 59 bots en page aveugle sur la vraie île, modèles qui vont et viennent : 0 erreur, 0 bloqué, 3,1 ms par pas (log/j1.log). Les 10 tyroliennes marchent.
