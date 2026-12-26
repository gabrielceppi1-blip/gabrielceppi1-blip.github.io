# TOUT : assemblage de Montambre 2 (en cours). S/v27/tout. `python3 outils/donnees_m2.py` (donnees) puis `DEV=1 python3 outils/monte.py` (programme) puis `python3 outils/lien.py` (lien d essai S/web/m2) puis `bash outils/page.sh <nom> <etapes> 6`.
1. Assemblage fait : Final26 + moteur 23 + jeu 77 + carte, 0 correction perdue.
2. Île branchée (neuf/ile_m2.js, kit, rendu, m2.js, outils/corr_tout.py) ; murs mesurés (etape murs, data/m2_murs.*), portes et coffres mesurés (etape mesure).
3. Vues dessinées en jeu (outils/etapes/vues.cjs, vues/a.jpg) : l île entière est belle et jouable ; partie de 59 bots en aveugle jusqu au bout (log/br1.log).
4. Placements avec étages, portes et coffres mesurés (322 coffres dont 33 dorés, 165 portes). Partie entière à 59 bots en page aveugle sur la vraie île, modèles qui vont et viennent : 0 erreur, 0 bloqué, 3,1 ms par pas (log/j1.log). Les 10 tyroliennes marchent.
5. Étages montés à pied jusqu en haut (11 bâtiments sur 13), coffre ouvert, pick-up sur 2 ponts : bons (log/p1.log).
6. Île finie (pret du 08:29), ombres légères, tir neuf (20 textes) dedans. Chargement jusqu au jeu : 28 s sur la machine d essai sans carte graphique (47 avant), arbres légers d abord, le reste après le saut. SAUVEGARDE : S/v27/tout + S/web/m2.
7. Neuf vues en jeu (etape br_vues, vues/b) : avion, chute, voile, train, tyrolienne, pont, étage, nuit, pluie ; 393 programmes, 0 raté. Ancienne Montambre et Quai 7 joués 1 min avec m2.js : 0 erreur (log/k2.log), Quai 7 depuis la map 2 aussi (log/k1.log).
8. CAUSE TROUVÉE de la boucle sans fin de sight : un pas de temps à peine négatif (-0,0005 s : première image du robot plus vieille que performance.now()) rend d un coup la place des bots « pas un nombre » (etape nan, log/s1.log). Corrigé dans tick.
9. Tour de train complet debout sur un wagon plat (log/t1.log), rochers, murets et barrières ôtés de la voie ; un toit de wagon dans un tunnel ne remonte plus sur la colline.
10. Clic Montambre 2 > Montambre > Montambre 2 : la page revient bien sur chaque map (log/x2.log). Tablier des ponts : l eau passait devant, corrigé.
11. Arrêt de 12 à 17 s trouvé à l arrivée au sol (programmes graphiques des maisons fabriqués d un coup) : en cours de correction (programmes préparés un par un avant de montrer un modèle).
