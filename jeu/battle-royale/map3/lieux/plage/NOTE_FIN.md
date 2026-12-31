# MARÉE-BASSE, la plage : NOTE DE FIN (29 déc.) : fini, prêt à poser
1. BÂTI : jetée de 84 m et pavillon à huit côtés (café, terrasse) ; 12 cabines rayées, 4 ouvertes ; phare de 22 m et maison du gardien ; poste de secours ; promenade, lanternes, bancs, 4 parasols, 8 transats, 3 barques retournées.
2. MARCHE : 14 endroits sur 14 atteints, aussi avec un contrôle plus dur (marche de 0,25 m au lieu de 0,5 m, `essai/strict.py`). Bots : 485 points, un seul groupe.
3. CE QUI BLOQUAIT : cabines, linteau trop bas (2,03 m, maintenant 2,25) ; secours, bord du toit à 2,09 m et porte de 2,05 m (maintenant 2,39 et 2,27, ponton élargi de 0,3 m) ; phare, le palier du haut couvrait l'escalier (2,06 m de libre), et un garde-corps barrait l'arrivée (enlevé).
4. RÈGLE À RETENIR : le contrôle demande 2,25 m libres au-dessus du plancher. `bash py.sh ../essai/diag.py <pret>` donne, pour chaque endroit pas atteint, le point et la hauteur qui bouchent.
5. POSE : 2 fois sur une copie, 6 sommes identiques ; flotte.py 0 ligne à nous. Triangles : 75 500 de près, 44 900 au milieu, 7 700 de loin.
6. IMAGES : planche.jpg. Carrés dans le sable, l'herbe et l'eau : vus dans la visionneuse seulement, pas vérifiés dans le jeu.
7. PAS PROUVÉ : rien n'a été essayé dans le jeu ; la mer est SUPPOSÉE à 0 (sinon changer `sable` dans plan_mr.py et `fond` dans bat_mr.py). portes_libres.py ne reconnaît pas nos portes.
8. RESTE LAID : bordages des barques peu visibles ; enseigne « SECOURS » à moitié cachée par l'auvent ; taches sombres sous l'escalier du café.
9. POSER : « plage » avant « transport » dans les arguments de `final/pose_lieux.py` (déjà dans la liste PYB). Plan changé = `cd donnees && bash tout_mr.sh && bash py.sh controle_mr.py`, puis effacer essai/etat et donnees/avant_mr.npz.
10. REFAIRE : `python3 images_mr.py` ; `bash py.sh bat_mr.py [jetee cabines phare secours sol kit herbe]` ; `python3 vue_mr.py NOM "vues"`.
