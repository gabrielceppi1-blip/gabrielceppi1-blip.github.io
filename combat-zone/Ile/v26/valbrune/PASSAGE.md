# Passage de l'équipe Valbrune (V2.6). S=/tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v26/valbrune
## Refaire
`python3 outils/donnees.py` (maisons V2.6 citées dans la table -> data/) ; `node outils/pose.mjs outils/valbrune.table [autre.table …]` -> neuf/pose_data.js, log/pose.txt, log/plan_<carte>.svg ;
`python3 outils/corr.py` -> corr.json (chaque texte trouvé une fois dans S/v25/Final25) et essai/ (copie de Final26 avec nos changements) ; `python3 outils/verif.py` ; `outils/bundle.sh`.
Variables : BASE (code lu par pose.mjs), RAYON (recherche d'une place, 9 m), DETAIL=1 (poids des paquets).
## Table (une ligne par chose)
`carte <id> <fichier>` · `R <ancien> x y <modele> <face> <intacte|abimee|ruine>` · `M <modele> x y <face> <etat>` · `O <objet> x y` (ôter) · `P <objet> x y [deg]` · `V largeur trottoirG trottoirD x,y …` (rue) · `S trottoir x,y …` (place) · `D sorte x y l h` · `C rue g|d sortes…` (clôtures le long de la rue n°, à trous) · `arbres n` · `buissons n` · `terre 0..1` · `loin modeles…` · `air {…}` (sans effet si AIRS a une ligne pour la carte)
Autre carte : écrire sa table, la donner avec les autres à pose.mjs ; les cartes de cartes.js/carte_ville.js passent par refait(). Pas essayé ailleurs.
## Fusion
Copier neuf/ville25.js et neuf/pose_data.js ; appliquer corr.json (13 textes : cartes, monde, vitres, rue, air, nuit, peaux25 — le dernier est « déjà là » si la partie maisons est passée) ; copier data/ (plus_maison_*, lum_*, kit_enseigne26_*, carte_valbrune.webp = image du menu, remplace l'ancienne).
## Essais (sous S/v25/tour.sh)
`outils/atelier.sh aveugle bash outils/robots.sh <journal> 'essai.js={…}'` (essais dans atelierB/essais) ; `outils/deux.sh` deux joueurs ; `REDUIT=2 outils/atelier.sh leger node outils/vues2.mjs liste feuille.jpg` images. Résultats : log/*.log.
Limites : les meubles ajoutés par le jeu et les étages ne sont pas dans le contrôle à pied de pose.mjs (ils le sont dans portes.js et rondes.js).
