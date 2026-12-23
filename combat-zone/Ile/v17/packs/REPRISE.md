# PACKS (boutique) : où j'en suis
Commencé à 14:49 UTC, à rendre à 16:39 UTC au plus tard.
## Plan
- neuf/packs.js : les 12 packs (données), 12 camouflages dessinés (ajoutés à CAMOS), 12 tenues (ajoutées à TENUES et TEINTES), emblèmes, cartes de joueur.
- neuf/montres.js : 6 modèles de montres en 3D, l'heure de la partie sur le cadran ; la manche de la vue première personne prend le motif de la tenue.
- neuf/boutique.js : page des packs (bannière du pack du jour, « le pack comprend », grille), page d'aperçu en 3D, achat, équiper ; pages Montres et Cartes de la caserne.
- crochets.py : petits crochets dans camos, compte, menu, vitrine, heros, jeu.
- images : pack_<id>.webp (grande image), fond_<id>.webp (carte de joueur), heros_buste_<tenue>.webp, faites dans l'atelier puis composées par essais/compose.py.
## Fait
(rien encore)
15:07 : neuf/packs.js, neuf/montres.js, neuf/boutique.js et crochets.py écrits ; page aveugle : achat, équiper, aperçu marchent (essais/base.js, 0 erreur). Labo sans le jeu : `node essais/labo/labo.cjs "x.jpg::montres(['crete'])"` (motifs, emblèmes, montres).
Les heros_buste_<pack>.webp de f/ sont des BOUCHE-TROUS : à refaire avec essais/tirage.js (page vraie) puis essais/compose.py (pack_*.webp, fond_*.webp).
ATTENTION : pendant les photos, f/ contient des liens vers donnees/beau (liste dans essais/beau.txt) : les enlever avant de rendre.
15:17 : essais/tirage.js (page vraie, essais/quoi.json dit quoi) → essais/tires/*.webp ; essais/compose.py → f/pack_*.webp et f/fond_*.webp (très beau). Problème : la page vraie perd son contexte 3D sur le pack « marais » (en cours de recherche, essais/dbg2.js). f/ contient des copies « beau » des armes (liste essais/beau.txt) À ENLEVER avant de rendre.
