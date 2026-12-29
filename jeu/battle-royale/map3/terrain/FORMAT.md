# FORMAT DE LA NOUVELLE MAP (équipe terrain) : ce qui est où
Cadre : N = 2561 points de côté, 1 par mètre, R = 1280 ; x est, y nord, z du moteur = -y ; ligne 0 = nord. **Hauteurs : bas = -16, haut = 260** (lire `bas` et `haut` dans m2_carte.json, plus jamais 150 en dur). Mer à 0.
`m2_sol.bin.gz` = 14 plans d'un octet, N x N chacun : 0-1 hauteur (écarts d'un point à l'autre, octet bas puis haut), puis
- 2 `sol.R` TERRE nue · 3 `sol.G` SABLE (plages, fond de rivière) · 4 `sol.B` ROCHE · 5 `sol.A` TON du revêtement, seulement là où `ombre.A` > 0 : 0,05 pavé clair, 0,2 trottoir, 0,33 gravier, 0,62 béton, 0,9 à 1 asphalte (128 = rien)
- 6 `ombre.R` creux (255 = plein jour) · 7 `ombre.G` SOUS-BOIS (sous les arbres seulement) · 8 `ombre.B` NEIGE (crêtes) · 9 `ombre.A` part de VOIE ou de DALLE, 0 à 255 : les dalles des lieux ont des bords flous, trouées de terre et d'herbe
- 10 `masque.R` HERBE : 0 rien · 60 à 120 herbe RASE · 170 à 255 herbe HAUTE (bandes au pied des talus, des routes, des lieux, des arbres) · 11 `masque.G` creux fort · 12 `masque.B` ombre d'un arbre · 13 `masque.A` GRAVIER : bord des routes et plaques de gravier
Les plans 2, 3, 4, 8, 10, 13 et 9 sont des poids à mélanger, en taches de 2 à 6 m à bords flous.
`m2_carte.json` : comme avant ; `lacs`, `champs`, `bat`, `etages` vides ; un seul cours d'eau `riviere` [x, y, niveau]. `m2_jeu.json` : comme avant, plus `petits` (les 28 petits lieux), `zone.depart` = centre et rayon du premier cercle, `zone.etapes` vide (calculé par le programme). `travail/H1.f32` : hauteurs brutes en mètres (float32, ligne 0 = nord).
