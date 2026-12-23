# vue3 (vue à la troisième personne) : reprise
Début : 14:49 UTC le 23/12. À rendre au plus tard à 16:39 UTC.
- 14:52 : lecture des sources (rien d'écrit encore).
- 15:05 : PLAN CHOISI. Nouveau module neuf/vue3.js (V3) : corps = corps des matchs (perso.js, 1er niveau, 20 000 triangles, images déjà en mémoire) monté sur un vrai squelette (SkinnedMesh, 22 os à plat), pose calculée chaque image ; les bras suivent par IK les mains de la 1re personne (gants de GUNS.G, cachés) : tout ce que font les mains (recharges, plaques, bandage, grenade…) vient donc tout seul. Le groupe `hands` passe de `lens` (caméra) à `epaule` (scène) en 3e personne.
- Mouvements : outils/mouvements.py écrit f/vue3.json + f/perso_vue3.bin (tirés de anim.bin). FAIT.
- Crochets dans jeu.js (oeil, corps, vise, touches H = vue, J = épaule), menu.js, compte.js, perso.js (accès aux corps).
- Tirs : V3.vise(1) met la caméra à l'épaule du joueur, tournée vers le point que montre la croix ; V3.vise(0) la remet. Rien d'autre à changer dans shoot/toss/explosif.
- 15:14 : LE CORPS MARCHE du premier coup (blind : essais/t1.js sans erreur ; photos : vues/b1.jpg). MINI BANC sans le jeu (10 s, 500 Mo) : `node banc/b.cjs banc/a1.json vues/b1.jpg` (feuille de poses, voir banc/*.json) : s'en servir pour régler les poses. essais/voir1.sh = vraies photos dans le jeu (attend une place).
- 15:20 : vrai jeu (page aveugle) : essais/t1.js (états), essais/tirs.js (tirs au même point que la croix à 1 mm près ; caméra jamais dans un mur sur 60 endroits), essais/temps.js (moins de 0,1 ms par image). Plus de fichiers de données (tout est lu dans anim.bin). RESTE : robots dans tous les modes, vraies photos, réglages/menu, eau (NAGE), manette, chute/voile en vrai.
