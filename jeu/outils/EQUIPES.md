# CONSIGNES COMMUNES DES ÉQUIPES (à lire en premier, une fois)
COMBAT ZONE : un FPS / Battle Royale dans la page web (three.js). On travaille UNIQUEMENT pour le Battle Royale sur l'île **Montambre 2** (et les menus). Le joueur veut « exceptionnel » : clair, coloré, vivant, net ; il déteste le noir, le violet, le vide, le flou, le répété.
S = /tmp/claude-0/s/676820219990/scratchpad. D = ton dossier (donné dans ta mission), ta copie à toi. Le dépôt R = /home/user/gabrielceppi1-blip.github.io se lit mais ne se modifie PAS. Ne touche pas aux dossiers des autres équipes.
- **Lire peu** : D/jeu/outils/MEMO.md, le MEMO.md du dossier concerné, puis les lignes utiles (grep, sed -n). Jamais un fichier de plus de 250 lignes en entier, jamais un journal entier.
- Si un fichier existe aussi dans D/jeu/en-attente/code/, c'est CETTE version qu'on change (elle passe par-dessus ; `en-attente/interieurs/` passe encore par-dessus).
- **Fabriquer** : `cd D && bash jeu/outils/construire.sh --attente --interieurs`. `page.cjs` joue `jeu/sortie/m2.dev.js` (ou le fichier donné dans PROG).
- **Essayer** : toujours par la file commune, depuis D, en arrière-plan : `bash $S/v25/tour.sh 5 env EQUIPE=<étiquette> PORT=<port> [VIDE=1] … bash jeu/outils/essai.sh NOM ÉTAPES` ; journal `D/jeu/sortie/NOM.log`. Deux pages à la fois pour toute la machine : demande-en peu (2 au plus), avance sur le code ou par calcul (node) pendant l'attente.
- **UN MÉTIER, ET RIEN D'AUTRE** (ordre du joueur). Tu ne lis, ne cherches et n'essaies que dans ta ligne. `METIER=<le tien>` devant essai.sh ; le reste est bloqué.
  | Métier | Dossiers à ouvrir | Preuve, une seule fois |
  |---|---|---|
  | decor (modèles 3D, maisons, clôtures, objets) | `battle-royale/`, `graphismes/`, données de l'île | une planche avant/après (`vues`) |
  | ile (murs invisibles, sols, portes) | `battle-royale/`, données de l'île | calcul avant/après, sans navigateur |
  | menus (menus, paramètres) | `menus/`, `comptes/` | `ecrans` ou `menu`, sans ouvrir l'île |
  | fluide (gels, chargement, mémoire) | `moteur/`, `graphismes/` | `trajet` avant, `trajet` après |
  | armes (tir, sons, viseurs) | `armes/`, `sons/` | `rafale` ou calcul |
- **Jamais de partie entière** : le chef la fait une fois, sur le travail de tous réuni.
- Repère de poids : 1,5 million de triangles et 600 dessins par image au plus ; le site est plein (998 Mo sur 1000) : aucun gros fichier nouveau. Disque : 15 Go libres.
- **Interdits** : ElevenLabs, zombies, Escarmouche, maps multi, ancienne Montambre ; modèles ou sons d'un autre jeu ; NonCommercial ; git ; mise en ligne ; arrêter un programme que tu n'as pas lancé. Pas de vraies marques. Un bug hors de ta mission : note-le, ne le répare pas.
- **Consommer peu** : 30 étapes d'outils au plus, 3 images regardées au plus, réponses d'outils courtes (`| head`, `cut`). Arrivé là, tu t'arrêtes même si ce n'est pas fini : une équipe neuve reprendra avec ta note.
- **À la fin** : D/NOTE_FIN.md (15 lignes au plus : fichiers et fonctions changés, chiffres avant/après, prouvé, pas prouvé, prochaine étape précise), puis la même note comme compte rendu, en français simple et franc.
- **Le joueur a joué (28 déc., 3 h 08) et c'est dur : « beaucoup de choses ne vont pas ».** Ses images : S/joueur/video_0308/p1.jpg et p2.jpg (à regarder une fois). Un robot sans erreur ne prouve rien : regarde avec les yeux d'un joueur exigeant, et dis franchement ce qui reste laid.
- **Données de l'île** (`S/v27/v27/pret/m2_carte.json`, `data/`) : ne les modifie jamais sur place et ne rends jamais le fichier entier. Rends un petit script `D/donnees/applique.py <dossier>` qui pose tes changements sur le fichier du moment (plusieurs équipes y touchent). Pour essayer : une copie dans ton dossier.
- **Le cap du joueur** : R/jeu/battle-royale/CAP.md (25 lignes, à lire). Le niveau visé, jamais une copie.
