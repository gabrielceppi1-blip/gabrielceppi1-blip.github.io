# LA CAMPAGNE HABITÉE (demande du joueur, 29 déc., vers 12 h 30)
Ses mots : « des panneaux d'affiches publicitaires, fais-les pas toi-même que ça se voit ; quelques stations essence ; des cabanons de jardin, parfois un petit peu à gauche, à droite, des petits buissons ; tu rends la map vivante, cohérente » ; puis : « fais le maximum pour qu'elle soit grave vivante ».
S = /tmp/claude-0/s/676820219990/scratchpad. Dossier : D = S/equipes/campagne. Règles communes : S/equipes/REGLES_29DEC.md (points 9, 10, 11), S/equipes/MAP_REDUITE.md (cercle de 1000 m : tout reste dedans).
**Attention, la même personne a refusé en décembre 11 900 objets semés partout.** Donc aucun objet seul au hasard : que de petites SCÈNES composées, qu'on comprend d'un coup d'œil, espacées d'au moins 90 m, au bord des chemins et des routes.

## Modèles choisis (vignettes : S/equipes/libres/planche_vie1.jpg, planche_vie2.jpg)
| clé | nom | auteur | licence | identifiant Sketchfab | rôle |
|---|---|---|---|---|---|
| cabanon4 | Wooden Garden Shed | Poligonik | CC Attribution | 9211065317ae4705b4b42bcb336585a4 | cabanon de jardin en bois |
| cabanon1 | Worn Shed PBR Game-Ready | donnichols | CC Attribution | be6edd62e55a4f9a99da940fc164a5b9 | cabanon bleu à petite véranda |
| cabane3 | Wooden Cabin | donnichols | CC Attribution | c90674a377864ac1b8fd141ad1917ee3 | cabane en planches grises |
| cabane4 | Wooden Log Cabin | donnichols | CC Attribution | 21bf3df011b147598cdb43fea839cef7 | cabane en rondins |
| cabane2 | Dog House Free | donnichols | CC Attribution | fc9e3897b3564f36be62748aaf46adb5 | niche |
| cloture5 | Wooden fence Building Farm | Mehdi Shahsavan | CC Attribution | 3a1e2a4bcbcf4a66a465e34e8ac5fb8f | clôture de bois à deux lisses |
| cloture6 | Wooden Fence (game ready asset) | Aparicio Silva 3D | CC Attribution | 1514b58714ba4532af673b69804a1755 | clôture de branches |
| brouette4 | Wheelbarrow | 33V1 | CC Attribution | 21d35a8beafb4492a00fbf56cb5d32f0 | brouette |
| brouette2 | Gardening Tools | TeenWolf | CC Attribution | eacf394c1cbf496ca2c77373504ffaac | outils de jardin |
| affiche5 | Metal Billboard Advertising Single Sided [Free] | JoTrain The Aussie 🇦🇺 | CC Attribution | 33c164cf9e4346d1b48eb0c49cb2643f | grand panneau d’affichage en métal, sa face reçoit une affiche |
| affiche_b4 | Bill Board | VertexForge | CC Attribution | 2c189952dba64982b2eb2b4f26f35fcd | panneau « maison à vendre » (fausse agence, effacer le téléphone) |
| motel3 | Gasstation Sign - 2048px² | Mark Peters | CC Attribution | 11416edc56e941b7b10bcc87a6dc0ee7 | enseigne de station « Gasoline » : seulement si aucune vraie marque |
| station1 | Abandoned Soviet gas station | olegolegperepelica | CC Attribution | 76f8b45993f14303a5071e456b668290 | pompes bleues et petit kiosque de station |
Buissons : d'abord ceux déjà dans le jeu, sinon arbustes CC0 de Poly Haven ; jamais de boules lisses.
**Les affiches** (« fais-les pas toi-même que ça se voit ») : 24 VRAIES affiches imprimées des années 1936 à 1943, libres de droits (Bibliothèque du Congrès, collection WPA Posters, « No known restrictions on publication »), choisies par le chef : `S/equipes/campagne/affiches/retenues.json` (planche : `affiches/planche.jpg`). Couper les bords noirs et les bandes de couleur, garder le grain du papier, 512 x 768 au plus, un peu passées au soleil. Jamais une affiche écrite par nous. Citer : « WPA Posters, Library of Congress, domaine public ».

## Les scènes (environ 34 en tout)
1. **10 cabanons** : chacun avec SON petit monde différent (carré de potager et brouette ; tas de bois et billot ; corde à linge ; barque retournée près de l'eau ; ruches ; niche et clôture ; atelier de vélo ; épouvantail). On entre dans au moins 6 d'entre eux, un coffre ou une arme possible dedans.
2. **2 petites stations d'essence** au bord des grandes routes, loin de PLEIN-PHARE et de la station du centre : petit kiosque fait par nous avec le kit, 2 pompes, enseigne, une voiture. Nettement plus petites que PLEIN-PHARE.
3. **8 grands panneaux d'affichage** le long des grandes routes, tournés vers la route, plus 10 affiches en ville sur de vrais murs aveugles (en ville : le faire avec l'équipe du mobilier, liste dans `D/murs.json`).
4. **8 aires de bord de route** : table de pique-nique et arbre ; vieux tracteur dans un champ ; calvaire de pierre ; abri de berger ; petit pont de bois sur un ruisseau ; tas de bottes de foin ; barrière de champ ; arrêt de bus de campagne.
5. **Buissons et haies** : en bouquets de 5 à 9, contre les clôtures, les murs et les cabanons, et en haies basses le long de certains champs ; ils servent d'abri. Ne pas toucher à l'herbe, aux arbres ni au terrain déjà en place, il les trouve géniaux.
## Contraintes
Un seul `pose.py <pret> <data>`, après tous les lieux et avant « transport », relançable sans doubler. 8 Mo au plus. Aucun objet à moins de 6 m d'une route sans raison, jamais sur la chaussée, jamais sur un point de bot. flotte.py : 0 ligne à nous. Auteurs notés dans CREDITS_AJOUT.txt. Rien de sombre, aucune vraie marque.
