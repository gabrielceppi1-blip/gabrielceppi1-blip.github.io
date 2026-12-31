# FEUILLE DE ROUTE, dictée par le joueur (28 déc. 2026, 10 h 35). Cet ordre remplace les anciens.
## CE QUE LE CHEF PEUT FAIRE SEUL (joueur, 29 déc., 22 h 30)
« La 1, 2, 3, tu peux le faire sans moi sans problème. La 6 pareil. Même la 7. Tout le reste, on doit le voir ensemble avant que tu commences. » Numéros de la liste donnée ce soir-là, une fois la V3.3 et la V3.4 livrées :
- **SEUL, dans cet ordre** : 1. petites retouches (mots des contrats sur la carte, parking de l'école, meubles des cabanons) ; 2. bugs et réglages (avion, parachute, duel, shop, fin de partie) ; 3. finesse du Battle Royale et 80 joueurs ; 6. menu refait complètement (bêta, bouton « Donner mon avis ») ; 7. armes (tri et dégâts).
- **CARTE BLANCHE SUR LE BATTLE ROYALE (joueur, 29 déc., 23 h 18)** : « tu as carte blanche pour faire de ce Battle Royale un jeu à 10 millions de téléchargements ». Donc idées à moi dans la map, le rythme, les réglages, la finesse, sans demander ; tout noter dans `battle-royale/map3/remplit/MES_IDEES.md` et le rapporter à chaque version. Ce qui décide d'un jeu pareil, à garder en tête : les dix premières minutes, la fluidité sur un téléphone moyen, l'envie d'inviter un ami. La ligne suivante reste vraie.
- **ENSEMBLE AVANT DE COMMENCER** : 4. skins (images d'abord) ; 5. maps du multi et des zombies, plaques en multi ; 8. vrai serveur ; 9. monnaie, packs, passe de combat ; 10. téléphone, Google Play, Steam.
- Faire seul ne veut pas dire mettre en ligne : une version part quand il le dit (la V3.3 et la V3.4 ont déjà son accord).

On ne passe à l'étape suivante que quand celle d'avant est finie. **Étape en cours : 1.**

1. **TOUTE LA MAP** : les 24 grands lieux et les 28 petits. Rien d'autre avant.
2. **Bugs, textures, réglages**, et que tout corresponde au rythme de sa vidéo d'exemple (`battle-royale/CAP.md`) : arrivée en avion, parachute, fin de partie, duel, shop. S'inspirer du rythme et du ressenti ; jamais copier map, modèles, noms, textes ou logos d'un autre jeu.
3. **La finesse** : les finitions du Battle Royale. Dedans : **80 joueurs** au lieu de 60 (repérage en bas de `battle-royale/PLAN_MAP3.md`).
4. **Les skins** (personnages 3D refaits, images à lui montrer AVANT).
5. **Maps du multi, puis maps des zombies** : refaites sur les nouvelles bases, nouveaux graphismes et textures, quitte à supprimer toutes les anciennes. **Système de plaques en multi.**
6. **Le menu, refait complètement** : jouer, passe de combat, opérateurs, etc.
7. **Les armes** : supprimer celles qui ne servent à rien, garder les normales ; revoir les dégâts, « on meurt un peu trop vite parfois ».
8. **Un vrai serveur** : Battle Royale à 2 et à 3 vrais joueurs. **Quatuor : affiché grisé, « À VENIR »** ; d'autres choses aussi en « À venir ».
9. **Monnaie et packs** : redessiner une vraie monnaie avec le vrai nom du jeu ; packs avec armes, montres, couteaux, etc. **Passe de combat : 1 500 points gagnés au maximum, 1 800 grand maximum** (on gagne trop aujourd’hui). Relevé le 28 déc. : le passe donne déjà 1 500 au total (30 paliers, `menus/code/menu.js`), donc le trop-perçu vient d’ailleurs (niveaux, missions, exploits) : à compter à ce moment-là.
10. **Les contrats et le colis stratégique : avancés, dans la prochaine version** (sa demande, ci-dessous). **Puis le shop à refaire** (« n'oublie pas de me refaire le shop »).
11. Déjà prévu avant, toujours valable après : téléphone (Galaxy S10, iPhone X), Google Play, puis Steam.

## Les contrats (dictés le 28 déc. de 10 h 35 à 11 h ; À METTRE DANS LA PROCHAINE VERSION, en cours : `battle-royale/code/contrats.js`)
- **Une petite carte par terre, bien indiquée**, qu'on ramasse. 4 ou 5 au maximum de chaque sorte. Toutes **affichées sur la carte de la map** et à l'écran quand on est près.
- Quand on en prend un : **un beau panneau à droite**, avec une image, le chrono et ce qu'il faut faire. « Fais-le bien. »
- **CHASSE À L'HOMME** : le jeu tire quelqu'un **vraiment au hasard** ; 3 à 4 minutes pour l'éliminer ; seul le chasseur voit une **zone orange approximative** ; 2 000 à 5 000 $ au hasard. Raté : la cible touche la moitié. Cible tuée par un autre avant : **1 000 $ quand même**. Si c'est nous qui mourons : l'équipe d'en face touche 1 000 $.
- **CIBLE PRIORITAIRE** : le contraire, **c'est nous qu'on chasse**, on le sait et c'est marqué à l'écran. Survivre paie. En équipe : l'équipe doit protéger la cible.
- **SÉCURISATION DE ZONE** : tenir une zone **1 min 30**, en 3 à 4 minutes au plus. Dès qu'on est dedans, une **fusée** part en l'air avec un grand flash, sa traînée part exactement de nous, et **toute la map le voit**. Au milieu, **un coffre verrouillé** qui s'ouvre à la fin : l'argent (3 000 à 4 000 $), des plaques et **une arme légendaire par joueur de l'équipe** (duo : 2 fois plus, trio : 3 fois plus). Tué dans la zone : c'est le tueur qui gagne.
- Les bots prennent aussi ces contrats : une chasse sur nous ou un ami, une zone tenue qu'on peut aller reprendre.

## Le colis stratégique (28 déc., 10 h 45 ; À METTRE DANS LA PROCHAINE VERSION, en cours : `largages.js`)
- **Indiqué sur la map et sur l'écran du joueur.**
- Vers la fin (exemple : 18 joueurs restants), à **l'avant-avant-dernière zone**, **tous les colis tombent en même temps** : **un par équipe** (solo : un chacun ; duo : un pour deux ; trio : un pour trois).
- Un **bip** et une **annonce** disent que les colis stratégiques tombent et qu'on entre dans les dernières zones.
- Dedans : **les armes de son arsenal, avec leurs atouts**. Les atouts marchent **uniquement** avec ces armes-là, reçues par le colis.
- Quand tous les joueurs de l'équipe se sont servis, le colis disparaît : **les sangles qui le tenaient tombent au sol**.
- Aujourd'hui (`largages.js`) : un avion lâche 5 ou 6 colis pour tout le monde, une ou deux zones avant la dernière. À changer : un par équipe, tous ensemble, plus tôt, bip, annonce, sangles. L'annonce se fait avec une voix déjà enregistrée ou un texte : aucun appel à ElevenLabs.
