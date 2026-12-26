# COMBAT ZONE : étapes 1, 2, 3 et 5

FPS original, 2071. Tout est **hors ligne** pour l'instant.

- **Étape 1** : déplacements, une arme (« Braise 71 »), une map en cubes (« Cour des Citernes »).
- **Étape 2** : match par équipe contre des bots, score, manches.
- **Étape 3** : écran tactile avec boutons déplaçables, 3 niveaux graphiques, résolution qui s'adapte pour viser 60 images/s.
- **Étape 5** : battle royale « Dernier Signal » hors ligne, map de 1,5 km, 10 bots.

## Installer (ordinateur PC ou Mac)

1. Dans **Unity Hub > Installs**, installe **Unity 6.7 LTS** (6000.7.x).
2. **Projects > New project** : version 6000.7, modèle **Universal 3D**, nom `CombatZone`. Clique sur **Create project**.
3. Copie le dossier `Assets/CombatZone` de ce kit dans le dossier `Assets` du projet créé.
4. Reviens dans Unity et attends la fin du chargement.
5. **Edit > Project Settings > Player > Other Settings > Active Input Handling** : choisis **Input System Package (New)**. Accepte le redémarrage si Unity le demande.
6. Menu du haut : **Combat Zone**, puis **étape 1 (entraînement)** **étape 2 (match 3 contre 3)** ou **étape 5 (battle royale, 10 bots)**.
7. Appuie sur **Play** (le triangle), puis clique dans l'image.

## Touches

| Action | Clavier / souris (AZERTY) | Manette |
|---|---|---|
| Bouger | Z Q S D | Stick gauche |
| Regarder | Souris | Stick droit |
| Sprint | Maj gauche | Clic stick gauche |
| Saut, escalade (maintenir) | Espace | Bouton du bas |
| Glissade (maintenir) | C ou Ctrl gauche | Bouton de droite |
| Tyrolienne | E | Bouton du haut |
| Tirer / viser | Clic gauche / droit | Gâchettes |
| Recharger | R | Bouton de gauche |
| Revenir au départ (entraînement) | T | Select |
| Tableau des scores (match) | Tab | Croix haut |
| Carte (battle royale) | M | Croix droite |
| Soin / Impulsion (battle royale) | H / G | Croix bas / RB |
| Pause | Échap | Start |

## Test de l'étape 1 (5 minutes)

1. **Sprint** : cours tout droit. La vitesse en haut à gauche monte à 7,6 m/s.
2. **Glissade** : en sprint, maintiens C devant le portique orange, face au départ. Tu passes dessous. Debout, tu es bloqué.
3. **Élan** : en pleine glissade, saute. La vitesse ne tombe pas d'un coup.
4. **Escalade** : à gauche du départ, monte les 3 blocs puis la citerne noire. Avance et maintiens Espace.
5. **Tyrolienne** : en haut de la citerne, regarde le câble et appuie sur E. Tu arrives sur la plateforme turquoise. Refais-le en sautant au milieu.
6. **Rampe** : à droite du départ, monte puis redescends en glissant. Tu accélères.
7. **Tir** : va au muret orange du fond. Vide un chargeur sur un mur : le recul monte, part à droite, puis à gauche, toujours pareil. Vise la tête orange des cibles : le repère de touche devient orange.

## Test de l'étape 2 (10 minutes)

Règles : 3 contre 3, manches de 3 minutes. La première équipe à 15 éliminations gagne la manche. 2 manches gagnées = match gagné. Retour en jeu après 3 secondes. La vie remonte après 5 secondes sans dégât.

1. **Départ** : compte à rebours de 3 secondes. Tu peux regarder, pas bouger ni tirer.
2. **Bots** : tes alliés sont turquoise avec leur nom et « [BOT] ». Les rivaux sont orange.
3. **Tir** : touche un rival, sa vie baisse. Touche un allié : rien ne se passe.
4. **Score** : chaque élimination ajoute un point et une ligne en haut à droite.
5. **Élimination** : laisse-toi toucher. Tu reviens au bout de 3 secondes.
6. **Tableau** : maintiens Tab.
7. **Fin** : joue jusqu'à la fin d'une manche, puis du match. Un nouveau match démarre tout seul.
8. **Bots bloqués ?** Regarde s'ils montent la rampe et la citerne, et s'ils prennent la tyrolienne.

Dis-moi si les bots sont trop forts ou trop faibles, et ce qui paraît bizarre.

## Test de l'étape 3 (téléphone)

À faire une fois que l'étape 2 marche sur l'ordinateur. Il faut le module Android ou iOS dans Unity Hub, puis **File > Build Profiles > Build And Run**.

- Pouce gauche : bouger. Pousse loin pour sprinter. Pouce droit : regarder. Le bouton TIR permet aussi de viser en glissant.
- Touche le chrono en haut pour la pause : déplacer les boutons, les remettre, changer les graphismes.
- Vérifie les images par seconde affichées en haut à gauche, pendant un match complet.

## Test de l'étape 5 (15 minutes)

1. **Largage** : clique sur la carte pour choisir ton point de chute, puis **LANCER LA CAPSULE**.
2. **Butin** : marche sur les cubes orange qui tournent. Plus ils sont gros, plus ils sont rares.
3. **Objets** : maintiens H pour te soigner. Appuie sur G pour l'Impulsion, un grand bond en avant.
4. **Tempête** : maintiens M. Cercle orange : zone actuelle. Cercle blanc : prochaine zone, annoncée 60 secondes avant.
5. **Retour** : si un allié est éliminé, va à une antenne (grand rayon turquoise) et maintiens E 6 secondes. Chacun peut revenir une seule fois.
6. **Final** : la dernière antenne s'allume vers 12 min 30. Tiens-la 45 secondes, ou sois la dernière équipe en vie.

## Régler sans coder

Une fois une scène construite, les réglages sont dans `Assets/CombatZone/Data` : `Deplacements` (vitesses, saut, glissade…) et `Arme_Braise71` (dégâts, cadence, recul…), `Match` (durée, score, manches), `DernierSignal` (tempête, soins, antennes, numéro de map), `Bot_Facile`, `Bot_Normal` et `Bot_Difficile`. Pour changer le niveau d'un bot, clique dessus dans la scène et change **Config** dans **Bot Controller**. Reconstruire la scène ne les efface pas.

## Si ça bloque

| Problème | Solution |
|---|---|
| Le menu « Combat Zone » n'apparaît pas | Ouvre **Window > General > Console** et envoie-moi la première ligne rouge |
| Tout est rose | Le projet n'a pas été créé avec le modèle **Universal 3D** |
| Aucune touche ne répond | Refais le point 5, puis clique dans l'image du jeu |
| Erreur « Unity.InputSystem » | **Window > Package Manager > Unity Registry > Input System > Install** |

## Arborescence

```
Assets/CombatZone
├── Runtime
│   ├── Movement   règles de déplacement, réglages, lien avec la physique Unity
│   ├── Player     joueur et bots : vie, touches, caméra
│   ├── Match      score, manches, retours en jeu
│   ├── Bots       décisions des bots, chemins
│   ├── Signal     battle royale : map, tempête, butin, antennes
│   ├── Touch      boutons tactiles
│   ├── Graphics   niveaux graphiques, résolution adaptative
│   ├── Weapons    règles de l'arme, tirs, dégâts, effets et sons provisoires
│   ├── World      plan de la map, tyrolienne, cibles
│   └── UI         affichage de test
├── Editor         construction automatique des scènes
└── Tests          tests automatiques (Window > General > Test Runner > EditMode)
```
Créés par le menu : `Scenes`, `Materials`, `Data`.

## Vérifié et non vérifié

**Vérifié, hors de Unity** : les règles de déplacement et de l'arme passent les tests automatiques, dans un monde simplifié fait de boîtes droites. Le score, les manches, les bots et les règles du tactile aussi. Les bots savent parcourir tous les chemins de la map, sauf la rampe qui n'existe pas dans ce monde. Sur 8 manches simulées entre bots normaux, les deux camps sont à égalité (213 éliminations contre 215). Trois battle royales complets ont aussi été simulés jusqu'à la victoire. Ils durent environ 8 minutes à 11 joueurs.

**Pas testé** : rien n'a été ouvert, compilé ni lancé dans Unity. Restent donc à vérifier la physique réelle, la rampe, la scène construite par le menu, la caméra, les touches, la manette, le tactile, les niveaux graphiques, l'affichage, les sons, les sensations et la fluidité.

**Pas inclus** : les 3 accessoires par arme et les 7 autres armes, la capture de la Zone, le buggy et tout le réseau (étapes 4 et 6). Dans le battle royale, tout le monde commence avec la Braise 71 de base. Les mouvements sont déjà calculés par pas fixes et rejouables, ce qui prépare la prédiction client de l'étape 4.
