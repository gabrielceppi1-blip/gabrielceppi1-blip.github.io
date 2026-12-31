# GEANTES3 : memo (30 dec., FINI hors jeu)
1. Chaine : `kit/ajoute.py <pret> <data>` (24 modeles g3_, images g3_signes_col.webp ; sert aussi mt_plan_col.webp du metro), puis `pose_geantes3.pose(X)` APRES toutes les autres equipes. Ajoute aussi 8 nappes dans m2_voies sous le lieu GEANTES3 (partir d'un m2_voies neuf).
2. Reperes : O=(382.6,-72.1), cap 38, (u,v) de geantes/donnees/plan_gt.py. Entree u -19.5, v 0 (route p42, tracee gardee, repeinte en paves). Muret u -19.5..46, v +-36.5. Tables de contenu en haut du fichier (AIRE, JEUX, ENTREE, BASKET, PIED, JARDIN, SOLS).
3. **A retirer du reseau des bots : `liens_coupes.json` {liens, points}** (comme rues).
4. PIEGE : les bots n'ont qu'UN passage vers chaque tour (devant v +-23, u 11..18) : ne rien y poser, `controle_g3.py` le dit (bots_perdus, GROUPE COUPE).
5. Metro : 10 objets par bouche a 1,2 m libres autour ; le totem peut toucher un mur d'un cote (`contre`). Fleches : 2 par ville, aux carrefours.
6. Outils : `essai.py neuf` (repart de final/etat), `controle_g3.py`, `plan.py` (vue du dessus), `kit/fab_g3.py` puis `voir_g3.py` (planche kit.jpg), `fin.py` (nombres).
7. Refait si le terrain, une voie ou un batiment bouge : relancer essai + controle ; `cuit/7.npz` et `10.npz` = copies de rues/cuit.
8. Non pose : tv_depanneuse, gu_bagages, ca_linge (pas de place sans couper les bots ou toucher un objet). Rochers et buissons existants laisses : le muret s'interrompt la ou ils sont.
9. Pas prouve : 1,2 m de passage mesure seulement autour des bouches, pas au pied des tours ; totem de a1 a 14 m de la sortie ; rien vu dans le jeu ; devant du cabanon, du panier et de la depanneuse deduit (devant vers -y) ; hauteur des nappes calculee, pas vue.
