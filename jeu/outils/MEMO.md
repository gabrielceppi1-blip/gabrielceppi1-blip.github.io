# OUTILS (tout écrit dans `jeu/sortie/`, jamais envoyé sur GitHub)
| Je veux… | Commande (depuis la racine) |
|---|---|
| fabriquer le jeu | `bash jeu/outils/construire.sh` (3 s) ; avec le travail en attente : `--attente` (voir `en-attente/MEMO.md`) |
| le jouer ici | `python3 jeu/outils/serveur.py &` puis http://127.0.0.1:8761/#m2 ou `/#g2` |
| l'essayer avec un robot | `bash jeu/outils/essai.sh NOM ÉTAPES` en arrière-plan ; lire `tail -5 jeu/sortie/NOM.log` |
| trouver une photo, un modèle, un son | `python3 jeu/outils/fichiers.py ou MOT` ; `prendre DOSSIER` ; `lire NOM` |
| en mettre un nouveau | `python3 jeu/outils/fichiers.py ranger CHEMIN photos/armes` |
| préparer la mise en ligne | `python3 jeu/outils/publier.py [--fichiers NOM…]` (n'envoie rien) |
| mettre en ligne | la même avec `--en-ligne "message"`, après une vraie partie sans erreur |
| après avoir ajouté un fichier de code | `python3 jeu/outils/index.py` |
## Leçon du premier essai sur un vrai PC (28 décembre)
- **Toujours passer `tot`** (`TOT=1 VIDE= bash jeu/outils/essai.sh tot tot`) : un vrai joueur clique dès que le menu est là (« Le jeu se prépare… 17 % »), pas quand tout est prêt. Et regarder l'**échauffement** (`echauffement`), que les autres essais sautent.
- `AVANT="$(cat jeu/outils/gpu16.js)"` : imite un PC Windows, 16 images par matière au plus (la machine d'essai en permet 32).
- `temoin.js` écrit à l'écran, aux adresses cachées, ce que la carte du joueur refuse (F9 l'enlève). À retirer avant d'ouvrir la V2.7 à tout le monde.
- Son PC : 60 images par seconde en « Belle », 15 s du clic à l'échauffement.
## Essais utiles (`etapes/`)
`menu` · `partie` avec `MAPS=moulin,quai7 HASH=#g2 VIDE=1` : parties de multi entières · `br59` : Battle Royale à 59 bots sur l'île (`HASH=#m2 VIDE=1`) · `victoire`, `gagne` : gagner et revoir le menu · `porte161` : toutes les portes · `modes` : passer du multi aux zombies et à l'île · `vues`, `br_vues` avec `PHOTO=jeu/sortie/vues LARGE=1280 HAUT=720` : images · `bilan` : fluidité, triangles, dessins.
Une page prend 5 Go : une seule à la fois. `VIDE=1` va beaucoup plus vite. Machine sans carte graphique : le temps mesuré ici ne dit rien d'un vrai PC. Playwright : `/opt/node22/lib/node_modules/playwright`, déjà installé.
## Atelier de l'île (données de Montambre 2 : bâtiments, placements, murs, coffres)
2. `python3 $S/v27/v27/outils/donnees_m2.py` : 10 s, refait `$S/v27/v27/data/`.
3. Si un bâtiment a changé : effacer `data/m2_murs.bin` et `.json`, refaire 2, publier.py `--liste $S/v27/v27/data/fichiers.json`, puis `AVANT="window.M2_MESURE=1;window.M2_VIDE=1" VIDE=1 bash jeu/outils/essai.sh murs murs,mesure` (les murs, portes et coffres sont remesurés dans la page), refaire 2 puis publier.
Construire l'île ou une maison dans Blender : anciens scripts dans `combat-zone/Ile/v27/{carte,lieux,lieux2,dedans}/outils` ; Blender et les modèles bruts ne sont pas ici (`pip install bpy`), à remettre en route seulement si on en a besoin.
- **Photo à regarder ou à montrer = `REDUIT=1` (28 déc., erreur chère)** : sans lui, `essai.sh` divise toutes les images par 8 et enlève les niveaux de loin : murs « pixelisés », alors que le jeu est net. Le joueur a jugé la rue d'essai, et sans doute d'autres lieux, sur ces photos-là. `REDUIT=1` demande environ 10 Go : une seule page (`tour.sh 11`), 8 min avant la première photo, puis 40 s chacune ; `map3/rue/garde_mem.sh NOM` arrête la page si la mémoire manque.
- **Photo d'essai toute noire ou tache noire (28 déc.)** : pas un bug de la map. Le jeu saute un dessin tant que son programme n'est pas prêt (`FILE_` dans `carte3d.js`) ; un essai qui ne dessine que deux images photographie le noir. Attendre `cz.gl.file.Q.length===0 && !cz.gl.file.vol` avant la photo (fait dans `vues`, `contrats`, `shop`, `images_ct`). Détecteur de pixels cassés : étape `noir`.
- **Un serveur d'essai lancé par `flock … bash -c` garde les deux verrous** et bloque toutes les équipes : `essai.sh` ferme maintenant les fd 3, 4, 8, 9.
**Essayer après un envoi pas encore en ligne (30 déc.)** : `serveur.py` va chercher sur le SITE les fichiers qu'il n'a pas ; tant que GitHub n'a pas publié, il répond 404 et la page reste coincée. Ranger d'abord les fichiers de l'envoi dans `sortie/cache/f` (`git diff --name-only AVANT ENVOI -- combat/f`, `git show`).
