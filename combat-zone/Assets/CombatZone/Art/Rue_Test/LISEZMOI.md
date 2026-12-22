# Rue_Test : à monter dans Unity (URP)

Une rue de 144 x 40 m, assemblée avec des objets Poly Haven (CC0) par `Modeles/rue_test.py`. Testée dans Blender, **jamais encore ouverte dans Unity**.

- `Rue_Test.fbx` : 1 589 objets, 241 modèles différents, environ 890 000 triangles. En mètres. Les objets sont déjà en place.
- `materiaux.json` : pour chaque matériau, ses images et réglages.
- `Textures/` : images 1k. `Ciel.hdr` : le ciel.

## À faire

1. Nouvelle scène `Assets/CombatZone/Scenes/Rue_Test.unity`. Ne pas toucher aux autres scènes.
2. Un script d'éditeur crée les matériaux URP/Lit depuis `materiaux.json` et les associe au FBX par leur nom :
   - `couleur` : Base Map (sRGB), multipliée par `teinte` si elle existe.
   - `relief` : Normal Map, format OpenGL (celui d'Unity).
   - `rugosite_metal` : image Poly Haven « arm » si son nom contient `_arm_` : rouge = occlusion, vert = rugosité, bleu = métal. Fabriquer l'image attendue par URP : métal dans le rouge, 1 - rugosité dans l'alpha. Pour `Route_rugosite.jpg`, tout est de la rugosité, métal = 0.
   - Données (relief, rugosité) : sRGB décoché.
   - `verre` : vitre sombre et brillante, opaque pour le téléphone.
   - `transparence` : Alpha Clipping (feuilles, grillage), sauf pour le verre.
3. Objets `COL_*` : Mesh Collider ou Box Collider, sans affichage. Sol, trottoirs, voitures et blocs de béton : collisions aussi.
4. Lumière : ciel `Ciel.hdr`, soleil bas et chaud (hauteur 38 degrés) dans l'axe oblique de la rue, une moitié à l'ombre. Lumière précalculée, sondes de lumière, sondes de réflexion pour les flaques et les vitres.
5. Image : SSAO, ACES ou Neutral, léger bloom, contraste et couleurs légèrement désaturées. Style militaire réaliste, pas de néon.
6. Joueur existant au point X = -4, au milieu de la route, regard vers les X positifs. **Vérifier l'axe** : dans Blender, la rue suit X, Z vers le haut.
7. Regarder le rendu dans la vue Jeu, le comparer aux images de référence, corriger, puis donner de vraies captures et le nombre d'images par seconde.

Pour le téléphone, ensuite : occlusion culling, GPU instancing, LOD, textures ASTC.
