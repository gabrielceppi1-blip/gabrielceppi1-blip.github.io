# Version d'essai (téléphone et PC, sans Unity)

Elle utilise les mêmes règles, bots, déplacements et arme que le projet Unity (`../Assets`), avec un affichage 3D léger.
Elle sert à juger les sensations de jeu. La version finale reste celle d'Unity.

Fabrication, depuis ce dossier :

1. `dotnet publish -c Release`
2. `python3 fabriquer.py three.module.min.js CombatZone.html` : la page pour PC
3. `CLE=... android/fabriquer_apk.sh <build-tools 36> <android.jar 35> CombatZone.html <clé> CombatZone.apk`

La clé de signature n'est pas dans ce dépôt, et ne doit jamais y être.

Les modèles sont fabriqués avec Blender par les scripts de `../Modeles`. L'île est décrite dans `../Assets/CombatZone/Runtime/Royale/CityPlan.cs`.

Différences avec Unity : Unity n'a pas encore le Battle Royale. Ici, pas de manette et boutons tactiles fixes.
