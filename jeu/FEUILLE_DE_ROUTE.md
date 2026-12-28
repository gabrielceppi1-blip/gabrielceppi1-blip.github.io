# FEUILLE DE ROUTE, dictée par le joueur (28 déc. 2026, 10 h 35). Cet ordre remplace les anciens.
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
10. **Les contrats en cartes au sol et le colis stratégique** (ci-dessous). Sa place dans l'ordre n'est pas dite : proposé à l'étape 3, avec les finitions.
11. Déjà prévu avant, toujours valable après : téléphone (Galaxy S10, iPhone X), Google Play, puis Steam.

## Les contrats, règles communes (28 déc., 10 h 45)
- Un contrat est **une petite carte posée par terre, bien indiquée**, que l'on ramasse.
- **4 ou 5 au maximum de chaque sorte** sur la map.
- Quand on ouvre la carte de la map, **les contrats y sont affichés**.
- Deux noms : **PRIME** (la traque) et **SÉCURISATION** (la zone à tenir). Il y en avait d'autres, il ne se souvient plus : lui en proposer un ou deux, à nous.
- Aujourd'hui ce sont des téléphones qui sonnent (`contrats.js`) : à remplacer par les cartes.

## Contrat PRIME (la traque)
- Le jeu choisit une personne au hasard : la trouver et la tuer en **3 à 4 minutes**.
- Récompense au hasard **entre 2 000 et 5 000 $**.
- Seul le chasseur voit où est la cible, et seulement **une zone orange approximative**, jamais l'endroit exact.
- Raté : c'est **la cible qui gagne, moitié moins**, elle n'avait qu'à se cacher.
- En équipe : la cible est une personne au hasard, son équipe doit la protéger.

## Contrat SÉCURISATION (la zone à tenir)
- Quand on est dans la zone, une fusée part en l'air avec un grand flash, et **sa traînée montre exactement où on est**.
- Tenir jusqu'au bout : **3 000 à 4 000 $**.
- Si quelqu'un nous tue pendant qu'on est dedans : c'est **le tueur qui gagne 3 000 à 4 000 $**.

## Le colis stratégique (28 déc., 10 h 45)
- Vers la fin (exemple : 18 joueurs restants), à **l'avant-avant-dernière zone**, **tous les colis tombent en même temps** : **un par équipe** (solo : un chacun ; duo : un pour deux ; trio : un pour trois).
- Un **bip** et une **annonce** disent que les colis stratégiques tombent et qu'on entre dans les dernières zones.
- Dedans : **les armes de son arsenal, avec leurs atouts**. Les atouts marchent **uniquement** avec ces armes-là, reçues par le colis.
- Quand tous les joueurs de l'équipe se sont servis, le colis disparaît : **les sangles qui le tenaient tombent au sol**.
- Aujourd'hui (`largages.js`) : un avion lâche 5 ou 6 colis pour tout le monde, une ou deux zones avant la dernière. À changer : un par équipe, tous ensemble, plus tôt, bip, annonce, sangles. L'annonce se fait avec une voix déjà enregistrée ou un texte : aucun appel à ElevenLabs.
