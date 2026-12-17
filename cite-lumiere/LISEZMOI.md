# Cité Lumière (GLM STUDIO)

Jeu de construction de ville en 3D, en un seul fichier : `index.html` (il marche aussi sans internet).

Le jeu se joue en vertical, en plein écran. La 3D utilise three.js (licence MIT), rangé dans `vendor/three.min.js` et mis dans `index.html` par `build.py`.

## Modifier le jeu
Le code est dans `src/`. Après une modification :

```
python3 build.py
```

Cette commande refait `index.html`.

Pour tester vite, ajoute `?vite=60` à l'adresse : le temps passe 60 fois plus vite.

## Activer le mode en ligne (gratuit, environ 10 min)
1. Va sur https://console.firebase.google.com et crée un projet, par exemple « cite-lumiere ».
2. Dans **Authentication**, clique sur « Commencer », puis active **Anonyme**.
3. Dans **Realtime Database**, crée une base (Europe), en mode verrouillé.
4. Dans l'onglet **Règles** de la base, colle tout le contenu de `firebase-regles.json`, puis clique sur « Publier ».
5. Dans **Paramètres du projet**, ajoute une application **Web** et copie la valeur `apiKey`.
6. Copie aussi l'adresse de la base, qui ressemble à `https://cite-lumiere-default-rtdb.europe-west1.firebasedatabase.app`.
7. Mets ces deux valeurs dans `src/net.js`, dans `ONLINE = { apiKey: '...', dbUrl: '...' }`, puis lance `python3 build.py`.

Sans ces deux valeurs, le jeu fonctionne hors ligne avec 4 villes de démonstration.

## Application Android
Le jeu appelle `window.CiteNative`. C'est le même pont que `RempartNative` dans Dernier Rempart : pubs récompensées, achats, vibration et bouton retour.
