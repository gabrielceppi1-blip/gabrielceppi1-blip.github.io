# SANG-FROID (hôpital), copie hopital29 : réparé d'après la vidéo du 29 déc. Pas en ligne, pas essayé dans le jeu.
1. UN SEUL SOL : méthode dans S/equipes/batir/UN_SOL.md. Plan des zones : essai/plan.png. Avant / après : planche.jpg (contient des images de sa vidéo : ne sort pas de ce dossier).
2. RÉPARÉ : trottoirs des bâtiments ôtés ; pelouses bordées ; bassin entier sur un sol plat ; bus sur la chaussée ; rue du garage refermée en boucle, rue de l'est finie en rond ; portails accrochés ; mur d'enceinte continu (11 morceaux) ; escaliers sans échafaudage ; étagères peintes ; pierre à la place du béton à trous.
3. ENLEVÉ : escaliers et terrasses de toit du garage et de la pharmacie (toits entiers maintenant ; celui de la pharmacie barrait l'allée d'honneur).
4. CHIFFRES : 64 portes, écart seuil-sol au plus 0,12 m jusqu'à 1 m, 0,14 à 0,18 m à 2 m pour 3 portes ; pente du sol dur 5 % en général, 14 m² au-dessus de 33 % ; 99 % du sol libre atteint à pied ; 972 points de bots reliés ; 8 coffres ; deux poses identiques ; FLOTTE 0.
5. RÉGLER : hauteurs et rues dans plan_sf.py (ZFIX, RUES, SEC), zones et portails dans lieu_sf.py (CLOS, PORTES_EN, PARCS), toits, murs et escaliers dans neuf_sf.py. bat_sf.py se refait par patch_bat.py, jamais à la main.
6. REFAIRE : `cd donnees && python3 patch_bat.py && bash tout29.sh [bâtiments changés]`, puis `bash vues.sh ../essai/x.jpg`.
7. POSER : `cd donnees && rm -f avant_sf.npz && bash py.sh pose.py <pret> <data>`, puis `bash py.sh ../../final/flotte.py <pret> SANG-FROID`.
8. RESTE : voir le lieu dans le jeu ; escalier du hall pas revu de près ; arbres plantés dans les dalles sans grille ; grandes dalles nues derrière le corps central ; coffre près d'un portail possible (placés par final/butin_lieux.py).
