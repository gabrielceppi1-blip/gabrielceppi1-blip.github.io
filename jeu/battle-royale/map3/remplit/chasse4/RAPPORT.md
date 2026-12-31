# chasse4 (30 déc., 10 h 40 à 11 h 15 UTC, hors jeu)
Même marche avant / après (223 000 départs, 16 600 km) sur final/etat, puis tri modèle par modèle :
- Contacts invisibles (manèges qui tournent à part) : 1840 -> 383 (estimé : le lot exact livré n'a pas été remarché en entier, sauf les chemins de bots).
- Faces de murs traversées : 953 -> 636 m² livré ; 60 m² si on accepte les 82 modèles écartés, mais 60 d'entre eux barrent 156 chemins de bots.
- Points où on passait sous la map (métro) : 29 -> 4. Sans sortie : 127 -> 129 sur l'essai (modèle le plus proche écarté ; non remesuré sur le lot livré).
Livré dans nuit/collisions : cols.json (165 objets au solide = dessin simple), retailles.json (88 modèles, dont le pavé des 5 entrées de métro). Retour : sauve_avant_chasse4/.
**À BRANCHER** : `reseau.py <pret>` (301 murs fantômes de m2_reseau, 688 m) après la pose du réseau.
Reste : `a_reprendre.json` (modèles prêts, refaire les chemins de bots puis les reposer) ; `points_enfermes.json` (44 bots / butins enfermés) ; RESEAU 86 contacts ; id_phare, id_sousmarin.
