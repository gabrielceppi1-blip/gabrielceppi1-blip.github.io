# MULTI
**Modes** (`modes.js`, `modes_plus.js`) : mêlée générale, match par équipe, recherche et destruction, Kill confirmé (nom à garder), Infecté, 24/7, Escarmouche (2 contre 2, armes au sort, drapeau à la fin), Tournoi (8 équipes de 2). Standard ou Hardcore (`dur.js`). Bombe à 25 éliminations (`series.js`).
**Maps** : 19 petites. 17 dans `cartes.js` (quai7 bourg depot9 gare scierie hameau usine marche chantier base port cite ferme ruines casse cale lilas), plus `moulin` et `fonderie` dans `deux_*.js`, pour le 24/7. 8 lieux d’Escarmouche : `cartes_esc.js`, `lieux_esc.js` (cloitre rotonde serre toits chai train palace theatre).
## Décisions
- La partie ne s'arrête jamais (Échap ouvre le menu, on continue de vivre). Départ bloqué pendant le chrono de 3 s. Vote de la map en 15 s : deux maps et une surprise. Personne en grand soldat dans le salon.
- Maps toutes à nous. Atouts, classes et niveaux d'armes : ici seulement, pas en Battle Royale.
## Nouveaux graphismes (adresse `#g2`)
- `g2.js` : la nouvelle lumière posée sur chaque map ; `lieux_g2.js` : réglages d'une map ; `matieres_g2.js` : murs et sols de près ; `../graphismes/code/lots.js` : moins de dessins. Le ciel est le même pour tous (`numero.js`).
- Toutes les maps tournent, 0 erreur. Escarmouche : ciel neuf seulement (lumière cuite). Zombies : ancienne lumière, exprès.
- Dans `en-attente/` : murs jamais noirs, dalles de La Fonderie, grande ombre dessinée par morceaux.
## Reste
Grands murs flous de près (Cité, Ruines) ; sapins à grosses palmes (Scierie) ; Coude-à-Coude : cadres et fenêtres qui flottent, tache blanche au sol ; textes de map qui disent une heure alors qu'elle est tirée au sort ; passer sous 500 dessins (Marché, Cité, Ruines, Bourg) ; deux ordinateurs voient-ils le même ciel ? (jamais essayé)

## Mis de côté (28 déc., « maps multi plus belles » retiré de la V2.7)
`plus-tard/` : murs nets de Cité et Ruines (`murs_nets.patch`, code jamais essayé dans la page), les images à prendre (`multi_vues.cjs`) et tout pour reprendre (`NOTE.md`).
