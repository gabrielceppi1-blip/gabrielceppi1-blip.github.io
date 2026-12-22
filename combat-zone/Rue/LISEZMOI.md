# La rue, jouable sans Unity

Un seul fichier HTML à ouvrir dans un navigateur sur PC (Chrome ou Edge). Il n'est pas dans le dépôt : il se refabrique.

1. `exporter.py <échantillons> lum` (Python avec bpy) : calcule la lumière de l'immeuble ouvert.
2. `exporter.py` : exporte la rue de `rue.blend` (fait par `Modeles/rue_test.py`), avec les collisions.
3. `textures.py` : réduit les images en WebP. Le ciel (`ciel.webp`) et la lumière (`lumiere.webp`) sont stockés en racine carrée.
4. esbuild sur `jeu.js` (three.js 0.170), puis `fabriquer.py <dossier> <jeu.min.js> <sortie.html>`.

Les scripts attendent un dossier de travail avec `rue/` et `web/`.
