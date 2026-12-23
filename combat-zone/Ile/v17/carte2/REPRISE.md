# Reprise de « carte2 » (deuxième map du Battle Royale, MONTAMBRE). À lire avant tout, puis LISEZMOI.md.
Repris le 23/12 à 14:04 UTC sur la V1.6 finie (v17/commun). À rendre au plus tard à 15:54 UTC.

## POUR FAIRE JOUER DES ROBOTS SUR LA MAP 2 (réponse à MESSAGE.txt de 14:35)
La map est choisie par `localStorage.cz_ile` ('2' = Montambre, '1' = l'île), lu AVANT que le jeu charge. Le plus simple : mon atelier le fait tout seul.
    mkdir -p <dossier à vous>/essais ; cp -r /tmp/claude-0/s/676820219990/scratchpad/v17/carte2/bis/Ile <dossier>/Ile ; ln -s /tmp/claude-0/s/676820219990/scratchpad/v17/carte2/f <dossier>/f
    export DOSSIER=<dossier> PORT=<port libre> AT=/tmp/claude-0/s/676820219990/scratchpad/v17/carte2/fab/outils/at.sh
    GENRE=aveugle bash $AT ouvrir ; bash $AT neuf mode=solo            # map 2 ; `neuf ile=1 mode=solo` pour l'île
    bash $AT run essais/robot.js s=95 'args={"m":"solo","seed":3,"sec":1800,"ms":80000,"vie":55}'
bis/Ile est la dernière copie qui marche (10 parties de robots entières à 14:13, 2 parties de bots suivies à 14:28 : aucun bot bloqué, 0 erreur). Avec vos propres sources assemblées : même atelier, vos Ile/ et f/ (il faut les fichiers *_2.* et plus_carte2.* de carte2/f).
Dans un vrai navigateur sans mon atelier : `page.addInitScript(()=>{localStorage.cz_ile='2'})` puis ouvrir la page.

## Ce qui marche (vu)
- `bash essais/refaire.sh` refait Ile/ (efface neuf/__pycache__, qui bloque le refaire commun). crochets.py passe entièrement sur v17/commun.
- Atelier à moi : fab/outils/at.sh (copie de at7.sh) + fab/outils/atelier6.cjs : ouvre TOUJOURS la map 2 (`neuf ile=1 …` pour l'île). `. moi.sh` donne AT.
- Photos du sol : `bash essais/vues.sh dossier nom:x,y,cap[,h[,pente[,fov]]] …` (y vers le nord, cap 0 = nord, 90 = est), puis essais/planche.py.
- fab/complet.sh refait tout (terrain, maisons, placement, montagnes, contrôles : 6 min) ; fab/suite.sh = depuis le placement (3 min).
- Air de la map (AIR2 dans iles.js, branché dans air.js) ; montagnes du fond refaites (neuf/horizon.py + horizon.js, ombre et ciel cuits dans le fichier, 2300 arbres hors du bord) ; eau turquoise à petites vagues ; sapins blancs dans la neige ; rien ne pousse sur la neige ni sur les falaises ; cours des maisons à la hauteur des routes ; choix de la map dans le menu (2 cartes + « Au hasard ») ; economie.js (moins de dessins : routes réunies, carrés du sol par 4, détails fins loin, véhicules loin réunis).
## En cours / reste
- MESSAGE.txt de 14:35 : gradins de la carrière en dents de scie, pente de neige vide (nord), chemin de la carrière vide.
- Images ile_1.webp et ile_2.webp du menu, nombre de dessins (essais/dessins2.js), 12 photos, 10 parties de robots sur la version finale.
