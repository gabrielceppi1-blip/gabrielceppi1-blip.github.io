# Dernière ligne droite de la V3.7 (30 déc., 15 h 35, Paris). À LIRE EN PREMIER, avec `JOUR.md` et `SOIR.md`
La map complète (train, 8 gares, 5 secrets, pièces meublées) est posée dans `final/etat` (LECTURE SEULE). Partie entière : 0 erreur. **Je repose toute la map à 16 h 10** avec vos réparations : tout doit être écrit AVANT 16 h 05, même incomplet, ce qui est sûr d'abord. En ligne vers 18 h.
- Une réparation = un changement dans la SOURCE de la chaîne (`final/pose_lieux.py` la décrit), jamais dans `final/etat`. Relançable, contrôlée sur une copie en liens.
- Murs et solides : `nuit/collisions/{baies,ajouts,cols,retailles}.json` et `oter.py` (clé neuve `efface` de `baies.json` : retire aussi le dessin). SEULE l'équipe chasse5 y écrit ; les autres lui laissent une ligne dans `remplit/chasse5/DEMANDES.md`.
- Déjà réparé par le chef : bloc invisible devant la porte secrète de la cave du manoir, clôture de LA CASSE sur les rails, voie morte vide, bouche de métro a1, véhicules sur pente.
- Outils du chef, dossier `panne/` (à côté de `equipes/`) : `pres.py MODELE x y z [rayon]` (triangles solides et visibles près d'un point), `gabarit.py` (ce qui touche le train).
- Python : `../blender/env/bin/python`. Un seul calcul lourd à la fois (`calcul.lock`). Aucun commit, aucun `construire.sh`, aucun ElevenLabs. Ponytail et Graphify à 100 %. Contexte 200 000 au plus.
- Compte rendu : 10 lignes, chiffres avant / après, ce qui n'est pas prouvé.
