# SECRETS 4 : des choses qu'on a envie de raconter à un pote
Lis `../SOIR.md`, `map3/quetes/MEMO.md` (3 quêtes déjà là : cave à carte d'accès, clé du chantier, cabine qui sonne), `map3/cachettes/` et `../idees/MEMO.md` pour ne rien refaire, et `jeu/battle-royale/code/quetes*.js` avec Graphify.
Ajoute **5 secrets**, chacun avec un indice visible, un lieu fini et une récompense. Idées du chef, prends les meilleures ou mieux :
1. **Le code des affiches** : 4 chiffres cachés, un sur 4 des grands panneaux publicitaires (`r3_pub_*`), ouvrent un coffre-fort dans un bureau (chiffres tirés à chaque partie).
2. **La station oubliée du métro** : une porte de service dans le tunnel, un quai abandonné, des affiches anciennes, une rame rouillée, une arme en or.
3. **Le passage du manoir** : une bibliothèque qui coulisse quand on tire le bon livre, un escalier, un laboratoire de campagne.
4. **La salle radio** : 3 antennes à régler dans la map (phare, grande antenne, observatoire), puis un largage privé.
5. **Le trésor de la péniche** ou la crypte sous la chapelle, avec une carte au mur qui montre où creuser.
Règles : marche en solo, duo et trio, avec bots, sans bloquer personne ; le secret se remet à zéro à chaque partie ; aucun texte trop long à l'écran ; un joueur qui ignore tout ne voit rien de cassé ; en ligne, l'hôte décide (regarde comment les quêtes d'aujourd'hui font). Récompense forte mais pas gratuite (temps, bruit, alarme).
Droit d'écrire dans le dépôt : `jeu/battle-royale/code/quetes*.js` et un module neuf si besoin (copie de travail d'abord, `node --check`, essai node des règles, aucun commit). Décor : `pose_secrets4.py` et `kit/` (préfixe `s4_`). Rendu : la liste exacte, pour le chef, de comment jouer chaque secret en 5 lignes, et une étape d'essai `jeu/outils/etapes/secrets4.cjs` qui les joue tous par le code du jeu.
