# The V2.5 industry pack, thickness of the walls put right
`tableau()` (v25/industrie/outils/kiti.py) turned the sides, the top and the sill of every opening INTO the wall: the game draws only fronts, so one saw no thickness at doors and windows.
**To take over**: copy `pret/*` over `v25/pret/industrie/`. Same names, places, collisions, levels, loot, lamps, pictures. The 44 other models of the pack have no such face and stay as they are.
**How**: a plain rebuild was tried first: `baraque_ind_1` and `cargo_ind` came out the same to the byte, `entrepot_ind_1` and `controle_ind` did not (delivered before the last touch of the tools). So the delivered files are kept and only the wrong triangles are turned in them, with shade and lamp light worked out anew for their true side (`outils/retourner.py`). A face that would lie on another one that already looks the same way is left alone (2 in `controle_ind`).
**Checked** (`outils/comparer.py`, every model, every level): no triangle more or less or elsewhere, same tints, same shade on all the others, same collisions to the byte, same sheet. The line in kiti.py itself is NOT changed: `droit()` in retourner.py is the right one for later builds.
The house tools (v22/maisons/outils/kit.py) turn these faces the right way: nothing to rebuild there. Not tried in the game.

| model | near + meuble before | after | moyen before | after | far before | after | faces turned |
|---|---|---|---|---|---|---|---|
| baraque_ind_1 | 17808 | 17808 | 3612 | 3612 | 50 | 50 | 236 |
| baraque_ind_2 | 17820 | 17820 | 3622 | 3622 | 50 | 50 | 236 |
| baraque_ind_3 | 17808 | 17808 | 3612 | 3612 | 50 | 50 | 236 |
| cargo_ind | 15636 | 15636 | 4715 | 4715 | 822 | 822 | 116 |
| caserne_ind_1 | 33813 | 33813 | 8692 | 8692 | 426 | 426 | 748 |
| controle_ind | 8014 | 8014 | 2984 | 2984 | 706 | 706 | 206 |
| depot_ind_2 | 56688 | 56688 | 7200 | 7200 | 174 | 174 | 236 |
| entrepot_ind_1 | 34967 | 34967 | 4912 | 4912 | 168 | 168 | 192 |
| entrepot_ind_3 | 37005 | 37005 | 4912 | 4912 | 168 | 168 | 192 |
| poste_radar_ind | 6692 | 6692 | 1902 | 1902 | 564 | 564 | 64 |
| poste_route_ind | 13602 | 13602 | 822 | 822 | 130 | 130 | 60 |
| poste_route_ind_2 | 13600 | 13600 | 822 | 822 | 130 | 130 | 60 |
| prefa_double_ind_1 | 6458 | 6458 | 1496 | 1496 | 496 | 496 | 120 |
| prefa_double_ind_2 | 6132 | 6132 | 1230 | 1230 | 428 | 428 | 88 |
| prefa_double_ind_3 | 6132 | 6132 | 1230 | 1230 | 428 | 428 | 88 |
| prefa_ind_1 | 3000 | 3000 | 630 | 630 | 218 | 218 | 44 |
| prefa_ind_2 | 3076 | 3076 | 642 | 642 | 218 | 218 | 44 |
| usine_ind | 78548 | 78548 | 11568 | 11568 | 220 | 220 | 344 |

Without such a face, unchanged: barrage_ind, bunker_ind_1, bunker_ind_2, chalutier_ind_1, chalutier_ind_2, cheminee_ind, citerne_ind_1, citerne_ind_2, citerne_ind_3, concasseur_ind, conteneur_ind_a, conteneur_ind_b, conteneur_ind_c, conteneur_ouvert_ind, cour_acierie_ind, cour_camp_ind, cour_piste_ind, cour_port_ind, cour_radar_ind, depot_ind_1, entrepot_ind_2, gabions_ind, grue_basse_ind, grue_haute_ind, grue_quai_ind, guet_ind, hall_acier_ind, halle_peage_ind, halle_scierie_ind, hangar_ind_1, heliport_ind, herissons_ind, jetee_ind, mirador_ind, quai_ind_1, quai_ind_2, sacs_sable_ind, silo_ind_1, silo_ind_2, silo_ind_3, silo_ind_4, tente_ind_1, tente_ind_2, tuyaux_haut_ind.
