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
4. **Une équipe = un métier, et rien d'autre** (28 déc., « la semaine dernière c'était abusé ») : décor et modèles 3D, île, menus, fluidité, armes. Elle ne lit, ne cherche et n'essaie que dans son métier ; `essai.sh` bloque le reste (`METIER=…` ; `CHEF=1` pour toi seul). Aucune partie entière par une équipe : **toi seul, une fois, sur le travail de tous réuni**. 30 étapes, 3 images, compte rendu de 10 lignes. Toujours le modèle fort. Multi, zombies, Escarmouche : bloqués, on les refera plus tard à partir du Battle Royale.
5. Pas de travail de nuit ni de réveil programmé sans qu'il le demande. Pas de coups d'œil répétés : une seule attente longue.
6. Quand cette conversation devient longue (gros sujet fini), mettre les mémos à jour, envoyer sur GitHub et lui proposer d'en ouvrir une neuve : tout est ici, rien ne se perd.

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
- **En ligne** : https://gabrielceppi1-blip.github.io/combat/ (branche `main`, dossier `combat/`). Tout le monde a la **V2.6** (`jeu.js`). Deux adresses cachées ont la **V2.7** (`m2.js`) : `#m2` = Montambre 2 en Battle Royale, `#g2` = menu normal, multi avec les nouveaux graphismes.
- `jeu/*/code/` = exactement cette V2.7 en ligne (vérifié à l'octet). Le code de la V2.6 seule n'est plus à toucher : la V2.7 la remplacera.
- **28 déc., 2 h 20 : quatre équipes travaillent dans la conversation « Jeux combat zone »** (décor de l'île, bugs de l'île, menus et paramètres, fluidité ; dossiers `S/equipes/{decor,bugs2,menus,fluide3}`, consignes `S/equipes/CONSIGNES.md`). La V2.7 (md5 461f5f21) attend ses dernières preuves (`S/equipes/preuves.sh`), puis `python3 jeu/outils/publier.py --liste S/v27/v27/data/fichiers.json --en-ligne "…"` : elle va sur `#m2`, et on lui envoie le lien. Tant que cette ligne est là, ne rien modifier depuis une autre conversation.
- **Essayée le 28 déc. sur son PC (RTX 4070)** : l'île s'affiche en entier à la 2e visite, 60 images/s, ~15 s du clic à l'échauffement. Le jeu le laissait au réglage le plus pauvre (« prudence » 2 : ni bords lissés, ni reflets, images à 30 %) : réparé dans `carte3d.js` (`confiance`), pas encore en ligne. Il n'a pas encore essayé `#g2`.
- **Bugs : à la fin (28 déc.).** On les note dans `jeu/BUGS.md`, on ne les répare pas avant, sauf ce qui empêche d'ouvrir la V2.7.

## L'ordre du travail (décidé par lui)
**28 déc., 2 h 20 : uniquement le Battle Royale.** L'améliorer au maximum (Montambre 2 : maisons, architecture, barrières, décors, armes, graphismes, fluidité ; et aussi les menus, les paramètres du joueur, les bugs ; « notre ADN va être centré sur Battle Royale »). On oublie zombies, Escarmouche, multi et leurs maps : ne rien y faire. **Après**, tout ce qui aura été fait pour le Battle Royale sera repris, autant que possible, dans les autres modes.
1. **V2.7 = Montambre 2 finie**, livrée d'abord sur son lien `#m2`.
2. **Tous les bugs du Battle Royale** (`jeu/BUGS.md`).
3. V2.7 pour tout le monde : Montambre 2 remplace l'ancienne (plus de choix dans le menu, déjà prêt et essayé avec tous les modes : étape `ouverte`). Puis l'ancienne est **supprimée totalement** (code, images, données), une fois prouvé que ni le multi ni les zombies ni le menu ne s'en servent.
4. Continuer à embellir le Battle Royale ; personnages 3D refaits (images à lui montrer AVANT).
5. Reporter le tout dans les autres modes, quand il le dit.
6. Quand il le dit : téléphone (minimum Galaxy S10 et iPhone X), packs payants, balles traçantes, comptes, serveur, Google Play d'abord, Steam après.
But : que quelqu'un rachète le jeu d'ici 6 mois à 1 an.

## En attente de lui
Ses essais de `#m2` et `#g2` ; le nom du jeu (COMBAT NATION ou STRIKE MASTERS, LAST ZONE ou DROPZONE pour le Battle Royale, disponibilité non vérifiée) ; quelle grande fin garder ; un clip de pub d'essai (bots filmés par une caméra invisible, 10 à 20 s).

## Interdits
- **Aucun appel à ElevenLabs**, même pour un prix. Pas d'APK ni d'Unity pour l'instant.
- Aucune copie de map d'un autre jeu (Town, Nuketown, Shipment, Fortnite…), aucun modèle sorti d'un jeu. Modèles et sons : à nous, CC0 ou CC Attribution, jamais NonCommercial ; auteurs dans `combat-zone/CREDITS.md` et `jeu/menus/code/credits.js`. Ses vidéos et photos ne vont jamais dans le jeu ni sur GitHub.
- Ni sombre, ni violet, ni désert, ni néon, ni futuriste. Pas de noms français pour le jeu. Pas de mot géant dans les menus. Aucun gilet. Armes toujours en couleur.
- Un bot n'est jamais présenté comme un vrai joueur ; le compteur en ligne reste vrai ; aucun faux paiement.
- Ne plus proposer : mode « Test », les quatre skins de la V2.6, machines 2 et 3, réparations de l'ancienne Montambre.
- **Ne jamais casser le jeu en ligne** : rien n'est publié sans une vraie partie finie sans erreur sur le programme exact qu'on publie.

## GitHub
Travailler et pousser sur `claude/nice-goldberg-sjvjoy`. `main` : seulement `combat/`, par `jeu/outils/publier.py`. Pas de pull request sans demande. Jamais de clé ni d'information personnelle dans le dépôt.
