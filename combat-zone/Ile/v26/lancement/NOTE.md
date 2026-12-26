# lancement : chargements refaits (menu en quelques secondes, barre lisse, maps à la demande)
S=/tmp/claude-0/s/676820219990/scratchpad ; tout dans S/v26/lancement.
## Fabriquer
- `bash monte.sh` : `Code/` = Final26 + `corr.json` (écrit par `fais_corr.py`) + `neuf/` ; `jeu.dev.js`, `jeu.min.js`.
- `LANCE=1 python3 lien26.py` : lien d'essai `S/web/lienlance` (http://127.0.0.1:8771/lienlance/, serveur `serveur.cjs`, gzip comme GitHub).
- `bash run.sh <journal> <étapes>` : une page (par tour.sh). `LIGNE=100` débit Mb/s, `PROFIL_D=dossier` navigateur gardé (deuxième visite), `VOIR=10` où on en est, `G=8 VIDE=` dessinée, `VITE=1` sans attendre « prête », `TEL=1`.
## Ce qui change
- `neuf/facade.js` : le menu s'affiche avant sa 3D, sur une image légère (dernière vue du joueur, sinon `menu_vite.webp`).
- `lisse.js` (posé dans page.html par corr.json) : la barre. Le programme donne sa cible (`#barre` largeur), l'œil voit `#lisse`.
- `lien26.py`, `lien26.js`, `paquets.py` : versions à poser dans S/v26. Fichiers groupés ; ce qui est à une map n'est demandé que par elle.
- Échauffement : 1 min 20, 15 s quand les 60 y sont ; salle des zombies sans map.
## Poser (assembleur)
1. Dans `assemble26.py`, ajouter à PARTS, avant `'butin'` : `'lancement':P('lancement'),` (la partie n'y est pas connue ; `assemble_essai.py` est la copie avec cette ligne, essai du 26 : 48/48 avec fluide 4/4 et réseau 32/32, RIEN À REPRENDRE).
2. `cp S/v26/lancement/{lien26.py,lien26.js,paquets.py} S/v26/` et `"lancement": true` dans pret26.json, puis `tout26.sh`. Les deux vont ensemble : le programme nouveau a besoin du lien nouveau.
3. Prévoir environ 0,3 Go de disque : `web/lien26/f` = ce qu'on envoie (paquets + fichiers seuls), `web/lien26.f` = les fichiers un par un (liens durs, jamais envoyés). La première fois, lien26.py relie l'ancien `f` à `.f` : essayé sur un petit dossier seulement.
## Prouvé (26 déc., vraie page du lien d'essai, 100 Mb/s simulés)
Journaux : z1 (première visite), z2 (deuxième), z3 (dessinée), z4 (téléphone), z5 et z6 (mêmes essais sur lien26 d'avant), s1 (salle zombies, multi, ligne coupée, Échap, F5), duo/log (échauffement à deux, 0 faute), p1 (29 maps, 0 fichier manquant).
`node essai_barre.js` : la barre seule, horloge simulée, travaux qui bloquent la page.
## Reste
- Les maps ne sont pas plus rapides à construire : seule la bataille royale gagne à la première visite (téléchargement, sol fait pendant). La moitié du temps ici est la fabrication des programmes par la carte logicielle.
- Pas fait : formes des collisions et plans des maps zombies calculés d'avance (`plan()` 4 s ici d'un seul bloc, `octreeDoux`/`_Solid` 4 s), programmes des ombres préparés avant la première image (WebGLShadowMap, `tiede` ne les fait pas), intérieurs après le départ.
- z1 : 17 s d'attente d'un seul bloc sur la première petite map juste après une bataille royale (4,6 s avant, 9,6 s en deuxième visite) : cause pas prouvée, sans doute la file de la carte logicielle ; à revoir sur une vraie carte.
