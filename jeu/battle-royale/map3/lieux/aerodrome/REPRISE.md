# REPRISE, VENT-DEBOUT (29 déc., 1er morceau : plan et bâtiments ; 35 étapes)
1. FAIT ET VU (planche.jpg, 10 vues, vraies matières) : plan simplifié (PLAN.md), 8 bâtiments et le sol (piste, voie, parking, rue, parvis) : pret/entrepot_vd_*. Script : donnees/bat29.py, places : donnees/plan29.py.
2. VU DEDANS : grand hangar, hall de l'aérogare, vigie. JAMAIS REGARDÉ dedans : hangars 2 et 3, pompiers, atelier, aéroclub, étage de l'aérogare, escalier de la tour ; façades arrière à peine.
3. DERNIÈRE CORRECTION : traînées noires autour des fenêtres (fonction claire de bat29.py) ; juger sur planche.jpg.
4. PAS PROUVÉ : rien en jeu ; marches, hauteurs sous plafond et passages jamais essayés ; versions de milieu et de loin jamais regardées ; ni flotte.py ni chemin des bots.
5. PAS POSÉ : pose.py, lieu_vd.py et verifie_vd.py lisent encore l'ANCIEN plan (plan_vd.py). Ne pas les lancer avant de les brancher sur plan29.py. Il faut un terrain plat à z = 0 (piste) sous entrepot_vd_sol.
6. RESTE LAID : intérieurs vides ; murs crème et parvis un peu sales ; façades arrière à l'ombre ; bords du béton nets sur l'herbe ; ni clôture ni portail le long de la route.
7. MORCEAU SUIVANT : avions, camions et objets (vrais modèles gratuits), aux places de plan29.PLACES ; puis pose ; puis contrôle.
8. PROCHAINE COMMANDE : cd /tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/donnees && python3 planche29.py (10 vues, 1 min) ; une seule vue : python3 vue29.py ../essai/x.jpg "u,v,z>u,v,z,champ"
9. REFAIRE : bash py.sh bat29.py [noms] (30 s) ; python3 lettres_vd.py ; python3 tole_vd.py ; python3 controle29.py avec le Python de blender/env (distances).
10. PIÈGES : « from outils_vt import * » remplace D par le dossier rue : garder D défini APRÈS (1er lancement écrit par erreur dans rue/pret, fichiers aussitôt rapatriés). La tôle « ind_ondulee » ne se peint pas : utiliser ind_vd_vert et ind_vd_creme.
11. IMAGES À LIVRER avec les modèles : pret/*.webp, batir/pret/im_*.webp, plus les tf_, vt_ et ind_ déjà dans le jeu ; manque.py liste les absentes. route.webp et route_relief.webp viennent du dépôt.
12. ANCIEN TRAVAIL (18 modèles du 28 déc., jamais mis dans la map) : essai/avant29, rien d'effacé.
