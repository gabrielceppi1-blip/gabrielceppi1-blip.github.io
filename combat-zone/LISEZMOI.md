# COMBAT ZONE : étape 1

FPS original, 2071. Cette étape est **hors ligne** : déplacements, une arme (« Braise 71 »), une map en cubes (« Cour des Citernes »).

## Installer (ordinateur PC ou Mac)

1. Dans **Unity Hub > Installs**, installe **Unity 6.3 LTS** (6000.3.x).
2. **Projects > New project** : version 6000.3, modèle **Universal 3D**, nom `CombatZone`. Clique sur **Create project**.
3. Copie le dossier `Assets/CombatZone` de ce kit dans le dossier `Assets` du projet créé.
4. Reviens dans Unity et attends la fin du chargement.
5. **Edit > Project Settings > Player > Other Settings > Active Input Handling** : choisis **Input System Package (New)**. Accepte le redémarrage si Unity le demande.
6. Menu du haut : **Combat Zone > Construire la scène de l'étape 1**.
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
| Revenir au départ | T | Select |
| Pause | Échap | Start |

## Test à faire (5 minutes)

1. **Sprint** : cours tout droit. La vitesse en haut à gauche monte à 7,6 m/s.
2. **Glissade** : en sprint, maintiens C devant le portique orange, face au départ. Tu passes dessous. Debout, tu es bloqué.
3. **Élan** : en pleine glissade, saute. La vitesse ne tombe pas d'un coup.
4. **Escalade** : à gauche du départ, monte les 3 blocs puis la citerne noire. Avance et maintiens Espace.
5. **Tyrolienne** : en haut de la citerne, regarde le câble et appuie sur E. Tu arrives sur la plateforme turquoise. Refais-le en sautant au milieu.
6. **Rampe** : à droite du départ, monte puis redescends en glissant. Tu accélères.
7. **Tir** : va au muret orange du fond. Vide un chargeur sur un mur : le recul monte, part à droite, puis à gauche, toujours pareil. Vise la tête orange des cibles : le repère de touche devient orange.

Dis-moi ce qui paraît trop lent, trop rapide ou bizarre.

## Régler sans coder

Après l'étape 6, les réglages sont dans `Assets/CombatZone/Data` : `Deplacements` (vitesses, saut, glissade…) et `Arme_Braise71` (dégâts, cadence, recul…). Reconstruire la scène ne les efface pas.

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
│   ├── Player     touches, caméra, boucle à 60 calculs par seconde
│   ├── Weapons    règles de l'arme, tirs, dégâts, effets et sons provisoires
│   ├── World      plan de la map, tyrolienne, cibles
│   └── UI         affichage de test
├── Editor         construction automatique de la scène
└── Tests          tests automatiques (Window > General > Test Runner > EditMode)
```
Créés par le menu : `Scenes`, `Materials`, `Data`.

## Vérifié et non vérifié

**Vérifié, hors de Unity** : les règles de déplacement et de l'arme passent les tests automatiques, dans un monde simplifié fait de boîtes droites. Le parcours d'escalade, le portique et la tyrolienne de la map sont faisables dans ce monde.

**Pas testé** : rien n'a été ouvert, compilé ni lancé dans Unity. Restent donc à vérifier la physique réelle, la rampe, la scène construite par le menu, la caméra, les touches, la manette, l'affichage, les sons, les sensations et la fluidité.

**Pas inclus** : les 3 accessoires par arme et les 7 autres armes, le tactile, les bots et le réseau. Les mouvements sont déjà calculés par pas fixes et rejouables, ce qui prépare la prédiction client de l'étape 4.
