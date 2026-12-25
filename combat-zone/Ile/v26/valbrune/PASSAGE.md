# Passage de l'équipe Valbrune (V2.6). S=/tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v26/valbrune
## Refaire
`node outils/pose.mjs outils/valbrune.table [autre.table …]` -> neuf/pose_data.js (toutes les cartes données d'un coup), log/pose.txt, log/plan_<carte>.svg
puis `python3 outils/corr.py` -> corr.json (vérifie chaque texte, une fois) et essai/ (copie de Final25 avec nos changements).
Variables : BASE (code de base), RAYON (recherche d'une place, m, 9), DETAIL=1 (poids des paquets).
`node outils/coupe.mjs maison_val_01` : coupe de ce qui arrête un corps dans un modèle.
## Table (une ligne par chose)
`carte <id> <fichier>` · `R <ancien> x y <modele> <face> <intacte|abimee|ruine>` · `M <modele> x y <face> <etat>` · `O <objet> x y` · `P <objet> x y [deg]` · `V largeur trottoirG trottoirD x,y …` (rue) · `S trottoir x,y …` (place) · `D sorte x y l h` · `loin modeles…` · `air {…}`
Ligne 13 et petites cartes : faites ailleurs, outil pas rendu plus général.
## Fusion
Copier neuf/ville25.js et neuf/pose_data.js dans le code ; appliquer corr.json (10 textes : cartes.js, monde.js, rue.js, air.js, peaux25.js) ; copier data/ dans les données (maisons V2.6 utilisées : plus_maison_*, lum_*, kit_enseigne26_*).
Contrôles du programme : bord de carte, maisons à 1,1 m l'une de l'autre, postes, rues, portes (dehors 1,4 m), trous d'obus, puis parcours à pied sur les vraies formes d'arrêt (0,8 à 1,5 m, corps de 0,6 m) : postes, portes et pièces du bas. Une maison sans place est déplacée (dit) ou refusée (dit).
Limites : Ligne 13 et petites cartes pas essayées ; une carte faite de fonctions (cartes.js MADE, carte_bus) demande à vérifier la lecture de `o` ; les meubles ajoutés par le jeu et les étages ne sont pas dans le contrôle à pied.
