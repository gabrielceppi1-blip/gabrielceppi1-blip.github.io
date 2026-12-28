# CARTE GRAPHIQUE (carte4), 28 déc. : programmes par la file, images allégées. But tenu sur le calcul, PAS sur les triangles.
1. **Poser** : `python3 D/donnees/pose_code.py <dossier jeu>` : 8 fichiers (carte3d, ciel, monts3, terrain27, rendu, jeu, ile_m2, vitrine) et 2 outils. Essayé sur une copie de l'état reçu : même programme que le mien (743708d0). N'écrit rien si une ligne partagée a changé.
2. **Programmes hors de la file : 52 → 15.** Restent : 12 à l'ouverture du menu, 3 au chargement de l'île (lumière du ciel, faite une seule fois, elle ne peut pas attendre). `peint()` dans `carte3d.js` : si une image a besoin d'un programme absent, il prend sa place dans la file et l'objet apparaît quelques images plus tard. 2 à la fois au plus (mesuré).
3. **Règle « aucun pendant le jeu » : pas tout à fait.** En changeant de vue, 1 programme est encore arrivé après le chargement (2 à l'essai d'avant), par la file : l'image ne l'attend pas.
4. **Le 2048 x 2048 du menu** : c'était l'ombre du personnage, pas un dessin plein écran. Maintenant 1 image sur 2, 1 sur 6 pendant que la file travaille.
5. | Vue (V2.7 / avant / après) | Dessins | Triangles (milliers) | Points (millions) | Poids du calcul |
   |---|---|---|---|---|
   | Forêt | 402 / 301 / 266 | 1085 / 1175 / 1093 | 10,1 / 11,9 / 11,2 | 6,17 / 5,96 / 5,67 |
   | Plaine | 323 / 298 / 282 | 1095 / 1433 / 1414 | 14,5 / 13,1 / 11,8 | 7,29 / 6,70 / 6,15 |
   | D'en haut | 382 / 279 / 243 | 799 / 790 / 709 | 10,8 / 10,5 / 9,5 | 6,10 / 6,33 / 5,76 |
   | Bord de mer | 152 / 132 / 125 | 338 / 724 / 651 | 9,7 / 10,0 / 9,2 | 5,59 / 5,73 / 5,42 |
   Poids = points x instructions du vrai compilateur Windows, en milliards. But de 1,15 : tenu partout sur le poids et les dessins ; **raté sur les triangles en plaine (1,29) et au bord de mer (1,92)**, à cause de l'herbe (420 000 et 223 000) et des montagnes (186 000 et 114 000).
6. **Fait** : ciel dessiné en dernier, seulement où on le voit (points divisés par 2,4 à 9) ; montagnes hors du champ plus envoyées ; sol lointain en 1,5 à 2 fois moins de dessins et après le reste ; au-dessus de 75 images/s, l'ombre proche une image sur deux (écrit, pas mesuré). Arbres neufs : 25 dessins au pire (but 40).
7. **Le plus cher maintenant** : finition 2,64 (pareil que la V2.7), sol 1,1 à 1,6, arbres 0,4 à 1,0.
8. **Images** : `D/avant_apres.jpg` (gauche avant, droite après) : programme final, 4 vues, 0 erreur ; à l'œil pareil, couleurs moyennes identiques. Point par point ce n'est pas identique (vent, nuages, grain : 6 à 12 sur 255).
9. **Mesure à lire avec prudence** : fenêtre 960 x 540 ramenée à 1080p, réglage « Qualité » (image calculée à 0,77) ; herbe sous-estimée en points (brins plus fins qu'un point) ; ombres comptées en dessins et triangles seulement ; vues de la V2.7 choisies par la même règle, mais sur l'ancienne île.
10. **PAS prouvé** : aucun vrai PC, ni images/s, ni à-coups, ni partie, ni pluie, nuit, avion, autres maps. Que cela évite la perte de la carte : inconnu.
11. **Premier chargement (calcul, pas mesuré)** : programmes de l'île, 39 s à 2 à la fois, contre 10 à 20 s pour la V2.7 à 8 : **dépasse sans doute de 20 à 30 s**. Proposé, pas posé : `places()` dans `avant.js` à 4 derrière l'écran de chargement (environ 20 s), 2 au menu, 1 en jeu ; seulement après un essai réussi à 2. Les visites suivantes devraient être plus courtes (programmes gardés par le navigateur).
12. **Outil** : étape `trajet_bilan` + `outils/compte_image.js` (dans la pose), puis `D/compare.py`. **Suite** : herbe lointaine et montagnes plus simples (triangles), puis finition et sol. Budget dépassé : 48 étapes environ, 2 h (longue attente dans la file commune).
