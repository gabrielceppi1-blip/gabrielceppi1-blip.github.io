# DERNIER-RANG, l'ecole : NOTE DE FIN (29 dec., 2e morceau : ce qui habite le lieu, et la pose)
1. VU dans la visionneuse (`planche.jpg`, `essai/v7.jpg`, `essai/v8.jpg`) : ciel, portail, terrain de basket, cars, classe, bibliotheque, hall, refectoire, gymnase, salle de musique.
2. 177 objets poses : 137 dedans, 20 dehors, 20 arbres. Les pupitres vont par rangee de 3 (21 rangees = 63 pupitres, une rangee compte pour 1).
3. Vrais modeles neufs : pupitres, paniers, tapis, barres, buts, velos et rack, fourneaux, tables de cantine, bancs (`pret/er_kit`). Repris : manoir, hopital, transport. A nous : filets des buts, poteaux des paniers du gymnase.
4. Corrige : dalles de la cour deux fois plus petites, plafonds clairs, mur plein derriere les tableaux des classes du bout (change apres la derniere image regardee : verifie par la couleur des points, pas a l oeil), panneaux de porte en beton sale, cloture nord reculee de 1,3 m, bouts de rue en pente jusqu'a la vraie route.
5. Controle hors jeu : pose lancee 2 fois sur une copie de la map nue, meme resultat ; flotte.py : aucune ligne a nous ; `marche_er.py` : toutes les pieces du batiment principal, du gymnase et de la cantine atteintes.
6. Bots : un seul groupe relie, dehors, rez-de-chaussee, etage, combles et tribune.
7. PAS PROUVE : rien en jeu. Raccord de la rue avec la vraie route, arbres, herbe, terrain, fluidite, coffres : jamais vus (la visionneuse n'a ni terrain ni arbres).
8. JAMAIS VU : direction, secretariat, salle des profs, infirmerie, combles, cuisine, vestiaires ; modeles de loin.
9. RESTE LAID : salle de musique et etages peu garnis ; talus d'herbe raide (62 degres au pire) entre la cloture nord et la route ; ardoise bleue a l'ombre ; internat sage. Batiment principal lourd (environ 100 000 triangles de pres).
10. A VERIFIER PAR LE TRANSPORT : des lettres de marque semblent encore se lire a l'arriere des cars (`cf_car`, `cf_car2`).
11. REFAIRE (`donnees/`) : `bash tout1.sh` (SANS=1 saute la conversion des modeles) ; `bash tout_er.sh` (copie, bots, 2 poses, controle) ; `bash py.sh controle_er.py` ; `python3 vue_er.py NOM "vues"`.
12. FICHIERS : `plan_er.py` (places), `lieu_er.py` (terrain), `verifie_er.py` (bots, coffres), `fab_er.py` (modeles), `pose.py`. `ecris1.py` et `ecris2.py` ont servi une fois : ne pas les relancer.
13. POSER : ajouter « ecole » a la liste de `final/pose_lieux.py`, dans les noms lances avec le python de Blender (PYB), avant « transport ». Le plan change = relancer `verifie_er.py` avant `pose.py`.
14. Images de base non copiees par pose.py, car absentes de nos dossiers (`ind_peint`, `ind_larmee`, `ind_toile`, `ind_grille`, `kit_ardoise`) : elles doivent deja etre au jeu.
