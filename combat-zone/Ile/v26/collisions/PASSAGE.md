# Collisions, parties 1 et 2 (faites)
Fusion : `corr.json` (23 retouches : monde.js 11, jeu.js 10, ia.js 2 ; vues une fois dans v25/Final25, dans la V2.6 et avec pose, valbrune, deux_maps, armes, beaute : `python3 atelier/chocs.py`) + `neuf/collision_{formes,arme,gens}.js`. Rien dans data/. L'assembleur les prend déjà (partie « collisions », en dernier) : relancer assemble26.py, le Final26 de 14:58 a encore les anciennes, fautives.
Quand objets ou maps changent : `bash atelier/refait.sh plus26 <dossier du code>` (3 min, Node seul) refait neuf/collision_formes.js pour tout ce qui est posé, puis assembler encore.
Retouches : atelier/refait_corr.py les écrit depuis Final25 (jamais corr.json à la main), verifie.py regarde la syntaxe.
Mesures (atelier/node, DATA=plus26, APRES=1 avec nous) : mesure.mjs (tableau), marche.mjs (yo-yo), joints.mjs (glisser le long), dedans.mjs (étages et pièces atteints), arbre.mjs (troncs), mark.mjs (marches).
Pages : `v25/tour.sh 5 bash atelier/lance3.sh <journal> 'essai.js={}'` ; AVANT=1 sans nous. base26 = Final26 de 14:58 moins nos retouches.
