# ROBOTS (S/v27/robots) : 50 robots testeurs, en cours
Relancer : `cd S/v27/robots/outils; python3 monte.py; NEUF=1 VERSION=x bash robots.sh nom portes,butin,objets,maisons,marche,atterrir,routes,tyro,audit` puis `python3 liste.py x`.
Trouvé : (1) AUCUNE des 161 portes ne s'ouvre (portes.js, arrive() s'arrête à la 1re porte dont le fichier manque) ; (2) 7 portes cachées par « Ouvrir le shop » (jeu.js, offer) ; (3) phare et îlot perdu hors du bord du jeu : on est rejeté 35 m en arrière (placements, zone/bord). Les trois réparées dans corr.json et poses.json.
Partie entière à 59 bots : 799 s de jeu en 40 s, 0 erreur, 0 bloqué, pas d'entassement.
