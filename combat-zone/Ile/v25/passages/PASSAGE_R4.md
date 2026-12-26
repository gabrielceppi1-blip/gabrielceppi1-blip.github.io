# Passage de R4 (chargement et mémoire du lien V2.5), 25 déc. S=/tmp/claude-0/s/676820219990/scratchpad
À lire après `S/v25/PASSAGE_R3.md`. Corrections de R4 : `dernier.json` à partir de la 41e, `neuf/reserve.js`, `lien25.js`, `lien25.py`, `presse25.txt`. Avant R4 : `dernier.r3.json`, `lien25.r3.js`, `lien25.r3.py`.
## Fait
1. **Deuxième visite** (`lien25.js`) : chaque fichier reçu est rangé dans le navigateur (Cache Storage « combat-zone », clé = nom de contenu). Lu là d’abord : taille puis empreinte vérifiées ; sinon téléchargement normal. Les noms sortis de la liste sont effacés au lancement. `persist()` à la fin, jamais sur Firefox (il ouvrirait une fenêtre). `window.CZ_COFFRE` : lus, mis, ôtés, mauvais, non (raison du refus).
2. **Mémoire** (`reserve.js`) : les formes brutes (462 Mo ouvertes) se referment 15 s après la dernière lecture ; le fichier plié reste (162 Mo) et se rouvre sans réseau. `ouvre()` les prépare hors de la page avant une carte ; en dernier recours ouverture immédiate (20 à 500 ms, notée dans `W.RESERVE.hate`). Les armes restent ouvertes. `geometry()` copie au lieu de garder une vue sur tout le fichier. Sol, rues : copie rendue après l’envoi à la carte.
3. **Entrée dans un mode** : rien n’est plus dessiné entre deux cartes (81 programmes sur 293 ne servaient qu’à une image perdue, sans les lampes) ; `chauffe()` prépare matière par matière (`tiede`, 24 à la fois) ; collisions de la carte faites par morceaux (12 à 16 s d’un bloc avant) ; La Cale : lampes posées avant la préparation (pas essayé dans une page).
4. **Première partie plus tôt** : à la première visite 757 images du monde arrivent petites, la partie peut commencer, puis les entières prennent leur place (sols, couleurs, reliefs ; `presse.js`, `grandit`). Liste : `presse25.txt` (images vraiment passées par `tex()`, tirée d’une page avec `PRESSES=`). Une image qui ne passe pas par `tex()` ne doit pas y entrer. `window.CZ_ENTIER=1` coupe tout cela.
## Mesures (480×270, rien dessiné, machine partagée, avec traces ; le temps dépend de l’autre agent)
| | 2.1 | 2.5 de R3 | 2.5 de R4 |
|---|---|---|---|
| Mo avant le menu / avant la première partie | 52 / 187 | 104 / 613 | 104 / 387 |
| Deuxième visite : fichiers demandés | | tous après 10 min | 0 (6 Mo : page, programme, liste) |
| Tampons au sol en bataille royale | | 1 780 Mo | 1 340 à 1 380 Mo (1 560 juste avant ramassage) |
| Tampons, retour au menu | | 1 880 Mo | 1 340 Mo après ramassage |
| Tampons en zombies | | 1 842 Mo | 1 410 à 1 590 Mo |
| Programmes nouveaux en entrant en zombies | pas mesuré | 297 | 224 |
| Plus long blocage en entrant en zombies | pas mesuré | 37 s (et 12 s) | 15 à 20 s (et 1,2 à 1,5 s) |
| Plus long blocage, petite carte | | 2,0 s | 0,5 à 3,5 s |
- Au moment « prête » les tampons montent encore à 1,9–2,0 Go (formes ouvertes + pliées), puis redescendent en 15 s.
## Prouvé
- `coffre25.cjs <url>` : 8 cas (première, deuxième, 4 fichiers abîmés + vieux nom, rien de permis, refus, ouverture sans réponse, lecture sans réponse, plus de place) ; `coffre25.cjs <url> petits` : 757 images, petites puis entières.
- `page25r4.cjs` (TRACE=1, DOSSIER= pour garder le navigateur entre deux visites) : ligne lente RETIENS=25, menu → bataille royale → menu → zombies → menu → usine → menu → bataille royale, 0 erreur, 757 images entières posées, 0 ratée (`r4d.log`) ; le lien reconstruit : usine → bataille royale (marche dans les quatre sens) → zombies → bataille royale, 0 erreur (`r4e.log`).
- `essai_r4/` : image échangée = image entière au point près, aucune erreur de la carte ; une copie faite avant garde la petite.
## Reste
1. Blocage de 20 s en zombies ICI : une seule question à la carte (programme d’ombre, 7 ms tout seul) attend que la carte logicielle finisse les 200 autres ; elle n’a pas `KHR_parallel_shader_compile`. Derrière l’écran de chargement. À mesurer sur une vraie carte : objectif « moins de 1 s » PAS prouvé. Dans `r4e.log` ce blocage n’est plus là (1,5 s), mais un AUTRE de 15,3 s suit le clic : pas un appel à la carte (tous sont chronométrés), donc du calcul dans `enter()` ; absent de `r4d.log`, cause pas trouvée. Piste : profil (`PROFIL=1`) entre le clic et `chauffe()`, `plan()` et `skinOf()` d’abord.
2. 387 Mo et pas 300 : formes 167, menu 104. Suite possible : fichiers de formes que la vallée ne lit pas (`brut()` lit sans attendre : à faire avec `la()` avant).
3. Mémoire : formes pour les balles (`vue` de solide.js) 430 Mo, le plus gros poste ; images gardées 80 Mo.
4. Pas prouvé : tout dessiné avec R4, téléphone, vraie carte, La Cale.
