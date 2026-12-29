# COMBAT ZONE : tu reprends ce projet (mémo du 28 décembre 2026)
Un FPS dans la page web : Battle Royale, multi, zombies. Tu es la suite directe de la conversation d'avant : tu connais ses choix, tu travailles comme elle à la fin, pas comme au début. **Ce projet n'a rien à voir avec la série TikTok du mémo global : ignore-la ici.**

## Lui parler
- Français, tutoiement, **très court**, zéro jargon. Il est sur téléphone et dicte : « note avant », « mon timbre » = Montambre ; « les bots », « les modes » = souvent tes équipes ; « V6 » = V1.6.
- **Ne jamais le faire répéter.** Faire ce qu'il dit, en grand, du premier coup. Chercher soi-même ce qui est moche. Proposer un choix, pas une liste.
- Dire l'heure vraie, prévenir si elle bouge. Dire franchement ce qui n'est pas vérifié. Pas d'images ni de fichiers entre-deux : une version finie, sauf s'il doit valider (plan, personnages).

## Consommer peu (sa demande la plus forte : la semaine dernière, la limite a sauté deux fois)
1. **Lire peu** : ce mémo, puis SEULEMENT le `MEMO.md` du dossier concerné, puis les lignes utiles (grep, `sed -n`). Jamais un fichier entier de plus de 250 lignes, jamais un journal entier.
2. **Faire soi-même** les petites demandes. Une équipe seulement pour un gros morceau ; **2 en même temps au maximum**, plus s'il le demande (28 déc. : il en veut 3 ou 4 pour finir la V2.7).
3. **Une équipe = une tâche = une note.** Tâche finie : l'équipe écrit ce qu'elle a appris dans le `MEMO.md` du dossier (10 lignes au plus, remplacer l'ancien, ne pas empiler) et s'arrête. La tâche suivante part avec une équipe **neuve** qui lit cette note. Ne jamais relancer une vieille équipe. **Une équipe qui consomme trop (40 étapes, ou environ 250 000 de mémoire) écrit sa note même si ce n'est pas fini, et une neuve reprend** (ordre du 28 déc.).
4. **Une équipe = un métier, et rien d'autre** (28 déc., « la semaine dernière c'était abusé ») : décor et modèles 3D, île, menus, fluidité, armes. Elle ne lit, ne cherche et n'essaie que dans son métier ; `essai.sh` bloque le reste (`METIER=…` ; `CHEF=1` pour toi seul). Aucune partie entière par une équipe : **toi seul, une fois, sur le travail de tous réuni**. **Ordre du 28 déc., 11 h 05 : plus d'essais en jeu par lieu** (« ça te fait rien réparer et il y a toujours des bugs »). Une équipe bâtit, passe le contrôle hors jeu `map3/flotte.py`, écrit son mémo et rend. **Les gros essais se feront à la fin, une fois toute la map posée : un maximum, avec bots, et tout réparer.** Avant une mise en ligne : une seule partie entière, pour ne pas casser le jeu. 30 étapes, 3 images, compte rendu de 10 lignes. Toujours le modèle fort. Multi, zombies, Escarmouche : bloqués, on les refera plus tard à partir du Battle Royale.
5. Pas de travail de nuit ni de réveil programmé sans qu'il le demande. Pas de coups d'œil répétés : une seule attente longue.
6. Quand cette conversation devient longue (gros sujet fini) : mettre les mémos à jour, envoyer sur GitHub et **lui dire de faire `/compact`** avec le texte à coller (sa demande du 28 déc.). Une équipe qui prend trop de place : mémo, puis équipe neuve.

## Où est quoi
| Besoin | Dossier |
|---|---|
| Multi, Escarmouche, tournoi, 24/7, toutes leurs maps | `jeu/multi/` |
| Battle Royale, Montambre et Montambre 2, zone, butin, shops, train | `jeu/battle-royale/` |
| Zombies, manches, grandes fins, Ligne 13, Valbrune | `jeu/zombies/` |
| Menus, écrans, affichage en jeu | `jeu/menus/` |
| Comptes, niveaux, prestige, boutique, packs, noms | `jeu/comptes/` |
| Personnages, mains, animations, déplacements | `jeu/personnages/` |
| Armes, tir, viseurs, atouts, établi, stand de tir | `jeu/armes/` |
| Bots | `jeu/robots/` · En ligne `jeu/en-ligne/` · Véhicules `jeu/vehicules/` · Sons `jeu/sons/` |
| Lumière, ciel, pluie, eau, arbres, sols, murs | `jeu/graphismes/` |
| Cœur du jeu, chargement, mémoire, collisions | `jeu/moteur/` |
| Fabriquer, essayer, mettre en ligne | `jeu/outils/` (lire son `MEMO.md` avant de s'en servir) |
| Travail fini le 27 au soir, pas encore posé | `jeu/en-attente/` |
| **Photos, modèles 3D, sons, vidéos, polices** | `fichiers/` : la liste est dans `fichiers/INDEX.md` |
Chaque dossier : `MEMO.md` (décisions, état, reste), `FICHIERS.md` (rôle de chaque fichier), `code/`. `fichiers/` est lourd (1 Go) et n'est pas descendu au départ : `python3 jeu/outils/fichiers.py prendre photos/armes`. `combat-zone/` : le journal mot à mot (`DEMANDES.md`, à fouiller avec grep seulement), les crédits et l'atelier Blender de l'île. Tout le reste d'avant (V1 à V2.6) a été supprimé le 28 déc. à sa demande ; en cas de besoin réel : `git show ed8e3fb:combat-zone/…`.

## Où on en est
- **À LIRE EN PREMIER : `jeu/battle-royale/map3/ETAT.md`** (lieux faits, en cours, à faire, chaîne, prochaine version), puis `jeu/FEUILLE_DE_ROUTE.md` (l'ordre du joueur).
- **En ligne** : https://gabrielceppi1-blip.github.io/combat/ (branche `main`, dossier `combat/`). **V2.8.9.7 du 28 déc., 20 h 55 UTC (md5 10389a15), partie entière sans erreur** : vrai porte-conteneurs, locomotives, wagons, rails de la gare. Avant : **V2.8.9.6 du 28 déc., 18 h 15 UTC (md5 b2f65bba), partie entière sans erreur** : 62 sortes d'objets (voitures, bus, camions, bateaux, trains, conteneurs, rue) en vrais modèles gratuits, station essence neuve (`map3/transport/NOTE.md`). Quand il dit « envoie la map » ou « la carte », il veut l'IMAGE de la carte : `map3/CARTE.jpg`. Avant : **V2.8.9.5 du 28 déc., 16 h 48 UTC (md5 744ea66b)** : la rue d'essai en vrais immeubles gratuits a pris la place du milieu de VERTIGE ; il la visite (touche O, lieu VERTIGE), attendre son avis. Avant : **V2.8.9.4 du 28 déc., 12 h 46 UTC (même programme, md5 6ac88485), partie entière finie sans erreur** : bus et camionnettes garés dans le sens de la rue. V2.8.9.3 : stade et centrale en plus, toute la map nettoyée et rangée (11 900 objets semés retirés). V2.8.9.1, 12 h 50 = V2.8.9 + mode test du Battle Royale sur la touche O (voler, aller à un lieu, voir à travers les murs, bots et zone au choix) + affiches nettes en ville. V2.8.9 : 7 grands lieux (port, forteresse, centre-ville, usine, gare, entrepôts réparés, chantier), contrats, colis stratégique, nouveau shop, **visite libre sans bots ni zone**. Envoyée AVANT la fin des essais sur son ordre exprès (« mets tes essais et donne-moi la map en même temps, il y aura toujours des bugs, je t'envoie des photos ») : **pour les prochains envois de map, il suffit que ça charge sans erreur ; les essais tournent pendant qu'il visite.** Retour arrière : `git revert` du dernier envoi sur `main`. Le joueur a joué la V2.8 : « juste folle, incroyable », ça tourne chez lui ; ne plus lui parler de son PC. Chaque lieu fini s'ajoute par `S/equipes/final/pose_lieux.py` (copie dans `map3/`). Une seule version, plus d'adresse cachée. **Site à environ 851 Mo sur 1000** (`--retirer ../place/donnees` à garder à chaque envoi).
- **Plus jamais de multiversions ni d'adresse cachée** (ordre du 28 déc. ; aucun joueur ne voit encore le jeu) : tout va directement dans le vrai jeu, `python3 jeu/outils/publier.py --normal [--liste …] --en-ligne "…"`, après une vraie partie (`br59`) sans erreur sur le programme exact.
- `jeu/*/code/` + `jeu/en-attente/` = la V2.7 en ligne + ce qui attend la prochaine vraie partie (clôtures, sols, menus). **À 2 h 45 la carte du joueur a lâché 3 fois : voir la première ligne de `jeu/BUGS.md`**, réparé à 3 h, à confirmer par lui.
- **28 déc., 4 h 30 : ON NE FAIT PLUS QUE LA NOUVELLE MAP, d'après ses vidéos : `jeu/battle-royale/PLAN_MAP3.md`** (et `CAP.md`, `ANALYSE_VIDEOS.md`). **D'abord la carte jouable : terrain, ciel, herbe, programme à 2048 m ; les quartiers ensuite.** Tout le reste (petits bugs, multi, zombies) est oublié pour l'instant. Équipes dans la conversation « Jeux combat zone », dossiers `S/equipes/` ; tant que cette ligne est là, ne rien modifier depuis une autre conversation. L'accès à son PC est branché : essais et photos en 1 minute.
- **Numéro de version (règle du joueur, 28 déc.)** : à chaque ajout mis en ligne, +.1 : V2.8 → V2.8.1 → … → V2.8.9 → V2.8.9.1. Le grand numéro ne change que quand on change vraiment de version (la nouvelle map = V2.8) : `publier.py` le fait tout seul, `--version 2.9` pour un grand numéro.
- **Vrais modèles 3D gratuits (28 déc., 14 h, « c'est ce que je t'ai toujours demandé »)** : ne plus fabriquer à la main un véhicule, un bateau, un meuble ou un objet de rue ; chercher d'abord un modèle CC0 ou CC Attribution (`map3/libres/cherche.py`, Sketchfab et Poly Haven). Bâtiments compris. Pas d'Unity.
- **CHANGEMENT DE MÉTHODE (28 déc., 14 h) : nos bâtiments faits à la main sont refusés aussi.** « À part le terrain, le ciel, l'herbe et les arbres, tout est dégueulasse ; les immeubles font tout petit ; ça fait pas guerre, pas Battle Royale ; 10 heures de travail et 36 % de mon abonnement perdus. » Les 5 équipes sont arrêtées (travail gardé dans `S/equipes/`). **Une seule équipe à la fois** : d'abord UNE rue d'essai en vrais immeubles gratuits (`map3/rue/MISSION.md`), photos avant / après au joueur, et RIEN d'autre tant qu'il n'a pas dit oui. Ensuite les mêmes vrais modèles prennent la place des nôtres, lieu par lieu, aux mêmes endroits. Jouable dès l'iPhone X et le Galaxy S10.
- **« Écarte rien du tout » (28 déc., 13 h 45)** : on prend tout modèle vraiment libre, vraies marques comprises (logo effacé, modèle gardé). Seule exception, une copie sortie d'un autre jeu ou d'un film : on trouve un vrai modèle libre du même objet.
- **Photos pour le joueur : toujours `REDUIT=1`** (28 déc.) : sans ça l'outil divise les images par 8 et il voit des murs pixelisés qui n'existent pas dans le jeu.
- **NE PAS SURCHARGER (28 déc., 13 h 10, sa critique la plus forte sur la map)** : quelques beaux bâtiments lisibles, des rues et des places dégagées, peu d'objets et tous rangés en lignes ; vu du ciel on comprend tout. Plus aucune règle de distance de vue. Regarder chaque lieu vu du ciel (`map3/dessus.py`) avant de l'accepter.
- **Rien ne flotte, vérifié par moi aussi (28 déc., 10 h 10, wagon du port refusé : roues couleur bois, pas de rails)** : `map3/flotte.py` contrôle chaque objet posé, `map3/butin_lieux.py` place coffres et butin au sol contre un mur, `pose_lieux.py` lance les deux ; puis `map3/ma_verif.sh NOM lieux…` : je regarde les photos en jeu moi-même avant d'accepter un lieu.
- **VISITE LIBRE (28 déc., 11 h 20)** : le Battle Royale est sans bots ni zone, le temps qu'il visite et regarde (`VISITE` dans `regles.js`, détail dans `map3/ETAT.md`). Les remettre seulement quand il le dit.
- **À la fin seulement : 80 joueurs sur cette map** (détail en bas de `PLAN_MAP3.md`).
- **Mises en ligne groupées (28 déc., 10 h 25)** : pas une version par lieu. On attend 2 ou 3 lieux finis de plus, puis un seul envoi ; le numéro compte les ajouts (port + 2 lieux = V2.8.4).
- Son PC (RTX 4070) : 60 images/s, ~15 s du clic à l'échauffement. F9 en partie = cadre TÉMOIN (il s'ouvre seul si une pièce est refusée ou si le sol manque).
- **Bugs : à la fin (28 déc.).** On les note dans `jeu/BUGS.md`, on ne les répare pas avant.

## L'ordre du travail (décidé par lui)
**28 déc., 10 h 35 : l'ordre complet est dans `jeu/FEUILLE_DE_ROUTE.md`, il remplace ce qui suit en cas de désaccord.** Map entière → bugs, textures, réglages, avion, parachute, fin, duel, shop → finesse → skins → maps multi et zombies refaites → menu → armes → serveur → monnaie, packs, passe. Deux contrats à ajouter (traque, zone à sécuriser).
**28 déc., 2 h 20 : uniquement le Battle Royale.** L'améliorer au maximum (Montambre 2 : maisons, architecture, barrières, décors, armes, graphismes, fluidité ; et aussi les menus, les paramètres du joueur, les bugs ; « notre ADN va être centré sur Battle Royale »). On oublie zombies, Escarmouche, multi et leurs maps : ne rien y faire. **Après**, tout ce qui aura été fait pour le Battle Royale sera repris, autant que possible, dans les autres modes.
1. **Ce que veut dire « garder la première » (28 déc., 3 h 25, corrigé par lui)** : garder tous ses **fondamentaux** : bugs déjà corrigés, plaques, duel sur un bateau, points, système des armes, déplacements, bots, réglages, menus (liste dans `battle-royale/DEMANDES_BR.md`), et **refaire tout ce qui se voit** (map, maisons, modèles 3D, pavés…) : **que des modèles NEUFS et de bien meilleurs graphismes, « le niveau des maisons, tout, tout, tout »**. Ne jamais reposer un ancien modèle sur l'île. Même île, 9 shops, 2 hélicos. L'ancienne Montambre et ses modèles partent du site : ça fait la place des neufs (le site est plein). Il trouve l'île « bac à sable, un peu dégueu » : la remplir et l'embellir avec du neuf.
**Le cap à atteindre : `jeu/battle-royale/CAP.md`** (sa vidéo d'exemple du 28 déc.) : à lire avant tout travail sur la map, les combats ou l'affichage.
2. **Tous les bugs du Battle Royale** (`jeu/BUGS.md`).
3. Embellir le Battle Royale au maximum ; personnages 3D refaits (images à lui montrer AVANT).
4. Reporter le tout dans les autres modes, quand il le dit.
5. Quand il le dit : téléphone (minimum Galaxy S10 et iPhone X), packs payants, balles traçantes, comptes, serveur, Google Play d'abord, Steam après.
   - Google Play : il a DÉJÀ un compte Play Console **professionnel** (jeu « Dernier Rempart » envoyé en production le 17/12) : pas de test à 12 personnes à lui demander.
   - Sortie en **bêta** (son choix) : bêta ouverte Google Play, Playtest Steam, puis accès anticipé avec skins. Dans le jeu, accepté le 29/12, à faire au moment du menu (feuille de route), pas avant : « BÊTA » à côté du nom, message au premier lancement, bouton « Donner mon avis » avec note de la carte en fin de partie.
But : que quelqu'un rachète le jeu d'ici 6 mois à 1 an.

## En attente de lui
Ses essais de la V2.7 (tir, sons) ; le nom du jeu (COMBAT NATION ou STRIKE MASTERS, LAST ZONE ou DROPZONE pour le Battle Royale, disponibilité non vérifiée) ; quelle grande fin garder ; un clip de pub d'essai (bots filmés par une caméra invisible, 10 à 20 s).

## La première partie décide de tout (joueur, 28 déc., 13 h 45)
« Un joueur arrive, il commence à jouer, il est dégoûté, il ne rouvre jamais le jeu. Un mec qui aime, il a envie d'inviter son pote, qui invite ses potes. » **Donc : mieux vaut un lieu en moins qu'un lieu brouillon. Un lieu n'entre dans la map finale que si un inconnu qui y atterrit aurait envie de le montrer à un ami** : vu du ciel il est clair, à pied il est beau et cohérent comme dans ses vidéos (`ANALYSE_VIDEOS.md`, § 9), rien ne flotte, rien de flou, rien de vide sans raison. Pas de lancement ni d'invitation de joueurs tant que LUI ne dit pas que c'est bon. À soigner en premier le jour venu : les dix premières minutes d'un nouveau (chargement, avion, premier atterrissage, première arme, premier combat, retour) et le bouton pour inviter un pote.

## Interdits
- **Aucun appel à ElevenLabs**, même pour un prix. Pas d'APK ni d'Unity pour l'instant.
- Aucune copie de map d'un autre jeu (Town, Nuketown, Shipment, Fortnite…), aucun modèle sorti d'un jeu. Modèles et sons : à nous, CC0 ou CC Attribution, jamais NonCommercial ; auteurs dans `combat-zone/CREDITS.md` et `jeu/menus/code/credits.js`. Ses vidéos et photos ne vont jamais dans le jeu ni sur GitHub.
- Ni sombre, ni violet, ni désert, ni néon, ni futuriste. Pas de noms français pour le jeu. Pas de mot géant dans les menus. Aucun gilet. Armes toujours en couleur.
- Un bot n'est jamais présenté comme un vrai joueur ; le compteur en ligne reste vrai ; aucun faux paiement.
- Ne plus proposer : mode « Test », les quatre skins de la V2.6, machines 2 et 3, réparations de l'ancienne Montambre.
- **Ne jamais casser le jeu en ligne** : rien n'est publié sans une vraie partie finie sans erreur sur le programme exact qu'on publie.

## GitHub
Travailler et pousser sur `claude/nice-goldberg-sjvjoy`. `main` : seulement `combat/`, par `jeu/outils/publier.py`. Pas de pull request sans demande. Jamais de clé ni d'information personnelle dans le dépôt.
