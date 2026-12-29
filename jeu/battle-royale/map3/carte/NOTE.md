# CARTE GRAPHIQUE (carte3), 28 déc. : chargement en douceur, limite d'images, mesure avec le vrai compilateur de Windows. PAS fini : le travail par image.
1. **Poser** : `python3 D/donnees/pose_code.py <dossier jeu>` (essayé sur une copie de R à 29b762f : même programme que le mien, 6a7be8fa ; n'écrit rien si une ligne partagée a changé). 14 fichiers + 3 outils + `outils/fxc/`.
2. **Le coupable des 27 s est trouvé et déjà enlevé** : le relief des montagnes (RELIEF) = 9 221 instructions, 35 s avec le compilateur de Microsoft (d3dcompiler_47 sous Wine, ici) ; 27 s sur le PC. L'outil dit donc vrai. Lu d'avance, il ne coûte plus que 0,06 s.
3. | Mesuré | V2.7 | Nouvelle map avant moi | Après moi |
   |---|---|---|---|
   | Le plus long programme (machine chargée, à lire à 2 près) | Sol 5,2 s | Sol 3,3 s | inchangé |
   | Instructions, tous programmes (412 à 421 mesurés, 15 refusés par l'outil) | 192 000 | 191 000 | inchangé |
   | Ciel, nuages, cube, montagnes | 0,4 / 1,1 / 1,5 s / - | 0,4 / 0,7 / 0,6 / 0,4 s | inchangé |
   | Programmes à la fois dans la file | 8 permis | 8 permis | **2 au plus (mesuré)**, 1 en jeu |
   | Fils de calcul au pire (compté dans le code, 2 par programme) | 3 + 6 + 16 + tous les sons d'un coup : les 32 | pareil | **1 + 3 + 4 + 1 = 9** |
   | Mémoire de la carte (demandée, écran 480 x 270) | 1,54 Go | 1,72 Go | pas recompté ; un écran 1080p ajoute, estimé, 0,1 à 0,2 Go |
   | Nuages, points calculés par image | 21 800 | 38 200 | 19 100 |
4. **Changé** : `carte3d.js` : `file()` (tout ce qui passe par compileAsync : 2 à la fois, 30 ms de repos), `bandes()` (images du sol de 26 Mo par bandes de 3 Mo), `chauffe()`, `JOURNAL`. Nuages : bruit par 4 tranches, première image du ciel par 8 à 12 morceaux au lieu de 240 d'un coup. Montagnes : un seizième par image. Sons ouverts un par un. Ouvriers : 3 pour les images, 1 pour les fichiers (cette ligne-là passe par `publier.py`).
5. **Limite d'images** : 30, 60, 90, 120, 144, sans ; 120 par défaut (ceux qui étaient à « sans » passent à 120 une fois), 60 dans les menus, 30 si une autre fenêtre est devant, rien si l'onglet est caché. Régulier : un tour d'écran sur n. Un écran 144 Hz reste donc à 144, un 165 Hz descend à 82.
6. **Si la carte lâche** : une seule relance, plus légère ; journal dans `localStorage.cz_journal`, celui de la fois d'avant (si elle a mal fini) dans `cz_journal_avant` : heure, étape, 60 dernières demandes.
7. **Prouvé** : programme exact 6a7be8fa (version lisible) ouvert sur l'île de 2560 m, 2 vues, 333 programmes dont 0 raté, 0 erreur ; couleurs moyennes identiques avant/après, images regardées côte à côte (`tmp/im/cote.jpg`, prise un réglage de nuages plus tôt ; le final est comparé par le calcul).
8. **PAS prouvé** : rien sur un vrai PC. Limite d'images, relance et journal après une vraie perte : écrits, jamais déclenchés. Aucune partie jouée. Que cela évite l'écran bleu : inconnu.
9. **Le premier chargement sera plus long** : 148 s de calcul de programmes ici, faits par 2 au lieu de 8 (en partie derrière le menu). Peut dépasser les 10 s permises. Si c'est trop : `places()` dans `avant.js`, 2 → 3.
10. **PAS FAIT, pour l'équipe neuve, dans l'ordre** : a) 51 programmes sur 361 sont encore fabriqués hors de la file, au premier dessin (« ! » dans le journal ; plusieurs en une seconde pendant « île 2/3 », sans doute les ombres) ; b) le bilan par image (ciel, herbe, sol, ombres, eau, finition) et le but de 1,15 fois la V2.7 : rien compté sauf les nuages ; c) herbe : jusqu'à 1,4 million de triangles vus par herbe3, rien allégé ; d) ciel en demi-résolution : non fait ; e) menu : une image de 2048 x 2048 redessinée environ 110 fois au chargement ; f) taches et lecture du sol : 3 à 4 s de processeur.
11. **Outil** : `outils/fxc/mesure.py <carte.json> <dossier>` ; carte.json vient de l'étape `trajet_carte` avec `journal_carte.js`. Wine et la bibliothèque sont dans `D/tmp/fxc` (à garder). Traduction par glslang et spirv-cross, pas par ANGLE : proche, pas identique.
12. J'ai créé l'étape `trajet_image` (chargement + 2 photos) pour comparer les images : les étapes `vues` sont réservées aux autres métiers.
13. **ESSAI PRUDENT SUR SON PC, avec son accord, un palier à la fois, arrêt au premier signe** (à chaque palier : `cz_perte` vide, `JSON.parse(localStorage.cz_journal)`, nvidia-smi, processeur total) :
    - Palier 0 : fermer le reste, régler la limite à 30.
    - Palier 1, menu seul, 2 min : `enCours` 2 au plus, processeur sous 40 %, carte sous 50 %, pas de « carte perdue ».
    - Palier 2, chargement de l'île seul, sans jouer : durée, `horsFile`, aucun programme de plus de 5 s, mémoire sous 4 Go.
    - Palier 3, 10 s sur place à 30 images/s, puis quitter : images régulières, carte sous 60 %. Ensuite seulement 60, puis 120.
    - Si la page ou le PC s'arrête : rouvrir et lire `cz_journal_avant` AVANT toute autre chose, et ne pas recommencer.
