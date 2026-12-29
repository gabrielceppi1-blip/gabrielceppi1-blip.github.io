# MARÉE-BASSE, la plage : REPRISE (29 déc.) : bâti, reste la dernière pose d'essai
1. BÂTI (4 constructions) : jetée de 84 m et pavillon à huit côtés (café, terrasse) ; 12 cabines rayées, 4 ouvertes ; phare de 22 m, escalier rond, galerie, maison du gardien ; poste de secours. Promenade, lanternes, bancs, 4 parasols, 8 transats, 3 barques retournées.
2. VU par moi : essai/v2.jpg (avant les dernières retouches). planche.jpg montre les retouches, PAS encore regardée par moi : garde-corps blancs du pavillon, barque bleue, poteaux du poste de secours, bord de la terrasse du phare, dessous de l'escalier du phare.
3. CONTRÔLE de marche, dernier état : atteints 6 endroits sur 14 ; pas atteints : poste de secours, devant, poste de secours, dedans, galerie du phare, lanterne du phare, cabine 2, cabine 5, cabine 8, cabine 11 ; bots : 468 points 1225 liens, plus grand groupe 468 isoles 0 groupes de moins de 4.
4. AVANT les retouches : flotte.py 0 ligne à nous ; près de 89 500 triangles de près, 48 000 au milieu, 8 100 de loin ; 2 poses : m2_carte.json DIFFÉRENT (9 objets de la jetée doublés, elle sort du contour). Corrigé dans pose.py (`dans`), correction PAS prouvée.
5. PROCHAINE COMMANDE : `cd /tmp/claude-0/s/676820219990/scratchpad/equipes/plage/donnees && bash tout_mr.sh && bash py.sh controle_mr.py` ; les deux lignes de 6 sommes doivent être identiques et « lignes a nous 0 ». Puis effacer essai/etat (200 Mo) et donnees/avant_mr.npz, renommer cette note NOTE_FIN.md.
6. HAUTEUR : z local 0 = 5,40 m. La mer est SUPPOSÉE à 0 ; sinon changer `sable` (plan_mr.py) et `fond` (bat_mr.py).
7. portes_libres.py répond « PORTES 0 » : il ne reconnaît pas nos portes, ce n'est pas une preuve ; la preuve est la marche du point 3.
8. RESTE LAID : joints en grands carrés sur la jetée ; crépi gris nuageux dans le phare et la maison ; grande table de salle à manger dans le café.
9. REFAIRE : `python3 images_mr.py` ; `bash py.sh bat_mr.py [jetee cabines phare secours sol kit herbe]` ; `python3 vue_mr.py NOM "vues"` ; `chaine2.sh` fait tout.
10. PIÈGES : images bo_* prises dans ferme/, parasol dans fete/ ; vue_mr.py lève tout de 11 m (sol gris de la visionneuse).
11. POSER : « plage » avant « transport » dans les arguments de pose_lieux.py ET dans les noms lancés avec le python de Blender (PYB).
