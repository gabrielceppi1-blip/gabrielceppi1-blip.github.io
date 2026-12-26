# Tir et déplacements au niveau de la partie filmée (26 déc.). S=/tmp/claude-0/s/676820219990/scratchpad ; J=S/v27/tir
## À livrer
- `corr.json` : 19 textes (écrit par `outils/fais_corr.py`, modifier la liste R là) : jeu.js et tir_main.js. Trouvés une fois dans v26/Final26, et encore après v27/jeu/corr.json ou v27/moteur/corr.json.
- `neuf/tir_recul.js` : le recul de l'œil par famille (table `VIF` : k = saut, r = vitesse du retour, c = part rendue au repos) et la croix du milieu.
## Tableau (vidéo : 30 i/s donc ±33 ms ; 8 extraits, 55 rafales, 534 coups ; chez nous : 60 i/s, champ 105)
| Sensation | Vidéo | Nous avant | Nous après |
|---|---|---|---|
| Lever l'arme à l'œil | 200 à 266 ms (mitrailleuse, viseur) | 117 à 200 ms selon l'arme | pareil (déjà plus vif) |
| Baisser l'arme | 166 à 200 ms | 117 à 217 ms | 100 à 184 ms |
| Zoom de la visée | ×1,29 (champ 80) | ×1,2 à ×1,8 (champ 105) | pareil |
| Saut de l'œil par balle, en visée | 0,37° | M4 0,23°, M249 0,21° | M4 0,36°, M249 0,33° |
| Retour après la rafale (250 ms) | environ 1,2° (le joueur aide) | 0,18° | M4 0,88°, M249 0,91° |
| Hauteur de l'œil quand part chaque balle | - | M4 0,78°, MP5 0,53° | 0,80°, 0,52° (même précision) |
| Éclair | 1 image pleine puis rien, éclaire les murs | 1re image déjà à 58 % | 1re image pleine, puis chute rapide |
| Roulis en courant (écart-type) | 0,25° | 0 | marche 0,11°, course 0,25° |
| Croix sans viser | s'ouvre | taille fixe | suit le vrai écart des balles + un coup à chaque tir |
| Fumée au canon | voile qui reste | 0,5 s | 0,74 s, pas plus épaisse |
| Marque de touche | 130 à 270 ms | 210 ms | pareil |
| Clic 100 ms trop tôt, coup par coup | - | PERDU (18 armes sur 20 essayées) | gardé 160 ms, part dès que l'arme est prête, jamais avant |
- Pompe, précision, gros pistolets : l'œil revient aussi entre deux coups (0,24 s) : le 2e coup est plus facile qu'avant (M870 : œil à 0,9° au lieu de 2,3° au départ des balles).
- En visée, la lumière de l'éclair est posée 1,1 m devant : elle éclaire les murs et presque plus le viseur (parties brûlées 19,8 % → 6,6 %).
## Vérifié (vraie page, lien26 + corrections)
45 armes sur 45 mesurées avant et après ; partie à plusieurs contre bots 90 s et zombies manches 1 à 3 : 0 erreur, 0 nombre faux ; `#verif` dessiné : 0 programme en échec ; bouton de tir de la manette (le même que le tactile) : clic trop tôt gardé.
## Pas vérifié / pas mesuré
- Pas essayé sur un vrai téléphone ni une vraie manette, ni entre deux joueurs en réseau.
- Vidéo : rechargement (environ 2,8 s à 0,2 s près), changement d'arme, course vers tir, saut, marques d'impact, sons au toucher : pas mesurés finement, rien changé. Pas de glissade vue dans la vidéo : la nôtre ne bouge pas.
- Le retour de 1,2° et le roulis de la vidéo contiennent la main du joueur.
## À décider par la coordination
- **Cadence** : l'attente entre deux balles est arrondie à l'image. À 60 i/s : MP5 84 ms au lieu de 68 (-19 %), Vector 67 au lieu de 55, MG42 67 au lieu de 50, M4 84 au lieu de 78 ; un écran plus rapide tire donc plus vite.
## Refaire
`python3 outils/fais_corr.py && python3 essai/monte.py`, puis `bash outils/page.sh <nom> sens,parties apres` ; `python3 outils/compare.py <nom>` ; dessiné : `VIDE= HASH='#verif' REDUIT=4 LARGE=960 HAUT=540 PHOTO=<dossier> bash outils/page.sh <nom> dessin apres 6`. Vidéo : `outils/flux.py`, `evts.py`, `coups.py`, `pas.py` sur S/video26/brut (original effacé).
- **Cadence corrigée ensuite** (26 déc., 20e texte de corr.json, shoot()) : le reste d’attente compte pour la balle suivante. Par calcul, même cadence de 30 à 240 images par seconde ; à revoir une fois dans la vraie page à l’assemblage.
