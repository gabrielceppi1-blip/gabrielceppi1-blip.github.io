# Passage de R3 (lien de la V2.5), 25 déc. S=/tmp/claude-0/s/676820219990/scratchpad
À lire après `S/v25/PASSAGE_R2.md`. Tout est notre propre dessin.
## Commandes
- `bash S/v25/tout25.sh` (1 min 30) : assemble (`assemble.py`), construit le lien, et le même programme avec ses noms (`S/ile/jeu25.dev.js`, pour les profils).
- `bash S/v25/fin25.sh` : le lien seul → `S/web/lien25/` (index.html, jeu.js, f/ ; 733 Mo, plus gros fichier 22 Mo). Ce qui n’a pas changé est gardé (`S/web/lien25.json`).
- `bash S/v25/livre25.sh` : remplace `combat/` sur main et pousse. JAMAIS lancé par nous. Copie par liens (`cp -rl`) : il faut quand même environ 1 Go libre pour git.
- `S/v21/livre21.sh` et `fin21.sh` : les modèles. Pas de grosse page unique : `lien25.py` met les fichiers directement.
## Le lien (`lien25.py`, `lien25.js`)
- Images entières sur ordinateur ; un téléphone prend les petites (329 Mo) et se passe du relief, comme en 2.1. `CZ_LEGER` n’est mis que sur téléphone.
- Chaque fichier porte le nom de son contenu (f/<14 lettres>) : jamais un vieux fichier avec un nouveau programme ; `liste.json` et `jeu.js` portent leur empreinte.
- Ordre : le menu (104 Mo), les autres corps, le monde, les sons. Qui attend un fichier (`la()`) l’a avant les autres.
- Sur demande seulement (105 Mo) : autres tenues, arènes, matières qui ne servent pas dans la vallée. Règle dans `lien25.py`, d’après `monde25.txt` (fichiers lus par le menu et la vallée) et `menu25.txt` (lus avant le menu). Une nouvelle image lue sans attendre (`bytes()` sans `la()`) ne doit pas y entrer.
## Réparé
- NaN : l’essai appelait `cz.draw(1/30)` sans l’heure ; les mains se balancent avec `sin(now/900)`. Le jeu, lui, donne toujours l’heure : le joueur ne l’a jamais eu. `draw` prend l’heure tout seul, gardes sur aim, kick, run, bob, swap, recoil, sur les mains et sur la lampe du tir. 4 matchs, 17 870 images, 0.
- Ligne lente : `executions.bin` et `nat_sol0.webp` lus avant d’être arrivés : la partie ne se préparait jamais. Le premier est avec le menu, le second est attendu (monde.js). Les corps du menu sont attendus aussi (heros.js).
- Carte lente : le menu se dessinait sans laisser de temps à la construction (850 s ne suffisaient pas). Tranches plus longues, et menu dessiné une fois sur quatre sous 11 images par seconde (avant.js).
- Crédits : 10 armes et 13 véhicules CC BY manquaient dans le jeu ; ajoutés (credits.js). `S/v25/credits_v25.md` : à coller dans `combat-zone/CREDITS.md` au moment de livrer.
- Exécutions : 1 sur 50 « victime vivante » : celui qui exécute est tombé avant le coup ; la victime est alors libre, c’est la règle. 50 sur 50 quand il ne tombe pas (`exe50.js`).
## Essais de la vraie page
- `node S/v25/page25.cjs <url> <journal> [L H]`, serveur `python3 -m http.server 8725` dans `S/web`. `VIDE=1` rien n’est dessiné, `REDUIT=8` petites images pour la carte logicielle, `PLAN=br,zombies,multi,voir,memoire0` (fichiers `S/v25/etapes25/`), `RETIENS=25` ligne lente, `PROFIL=1` et `DEV=S/ile/jeu25.dev.js` profil, `PHOTO=dossier`. `chaine.sh` : tout à la suite.
- Une seule vraie page à la fois.
## Prouvé (lien du 05:43, skins de 05:10 dedans, 0 erreur)
- Rien dessiné, une seule page : lancement → menu → Battle Royale (clic « Solo », départ après 30 s de recherche de joueurs) → avion → chute → sol → 37 m à pied → 7 coups ; zombies Ligne 13 (clic « Seul ») ; partie rapide par le clic ; équipe contre équipe à l’usine. Tout dessiné : pick-up conduit, dehors et du siège, camions garés, Montambre.
- Ligne lente simulée (25 s de retard) : prête, 0 erreur.
## Mesures (480×270, rien dessiné, même machine partagée)
| | 2.1 | 2.5 |
|---|---|---|
| Mo reçus avant le menu / avant la première partie | 52 / 187 | 104 / 613 |
| Menu visible / prête | 7 s / 51 s | 13 à 18 s / 97 s |
| Travail de la page pendant le chargement | 43 s | 68 s |
| Tas + tampons, prête | 142 + 917 Mo | 221 + 1 685 Mo |
| Programmes de la carte, prête | 461 | 491 (zombies 820, puis équipe 882) |
- Avec le dessin par le processeur : prête en 208 s (avant : jamais).
## Reste
1. Mémoire : 1,7 Go de tampons dans la page. Gros postes : formes brutes des fichiers (environ 850 Mo, gardées par `A[n].bin`, monde.js:91) et copies des formes déjà sur la carte (environ 250 Mo). Piste : `onUpload` comme fond.js pour les maisons ; attention aux formes partagées avec les arènes (`shapes`).
2. 613 Mo avant la première partie : 1 min 40 à 50 Mbit/s, 4 min à 20.
3. Entrée en zombies : 290 programmes nouveaux d’un coup ; 27 s de blocage ici (carte logicielle), pas mesuré sur une vraie carte ni en 2.1.
4. Vitres du supermarché à 30 m : cherchées deux fois, façade jamais dans l’image (`etapes25/sup.cjs`) ; roues vues sur 2 camions garés sur 10 : bonnes.
5. Pas prouvé : zombies et équipe avec le dessin ; vitesse sur une vraie carte ; téléphone ; les deux grandes fins depuis ce lien ; lumière du soir (la vallée reste en plein jour).
