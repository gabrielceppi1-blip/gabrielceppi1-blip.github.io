# Cité Lumière (GLM STUDIO)

Jeu de construction de ville en 3D, en un seul fichier : `index.html` (il marche aussi sans internet).

Le jeu se joue en vertical, en plein écran. La 3D utilise three.js (licence MIT), rangé dans `vendor/three.min.js` et mis dans `index.html` par `build.py`.

## Modifier le jeu
Le code est dans `src/`. Après une modification :

```
python3 build.py
```

Cette commande refait `index.html`.

Pour tester vite, ajoute `?vite=60` à l'adresse : le temps passe 60 fois plus vite.

## Activer le mode en ligne (gratuit, environ 10 min)
1. Va sur https://console.firebase.google.com et crée un projet, par exemple « cite-lumiere ».
2. Dans **Authentication**, clique sur « Commencer », puis active **Anonyme**.
3. Dans **Realtime Database**, crée une base (Europe), en mode verrouillé.
4. Dans l'onglet **Règles** de la base, colle tout le contenu de `firebase-regles.json`, puis clique sur « Publier ».
5. Dans **Paramètres du projet**, ajoute une application **Web** et copie la valeur `apiKey`.
6. Copie aussi l'adresse de la base, qui ressemble à `https://cite-lumiere-default-rtdb.europe-west1.firebasedatabase.app`.
7. Mets ces deux valeurs dans `src/net.js`, dans `ONLINE = { apiKey: '...', dbUrl: '...' }`, puis lance `python3 build.py`.

Sans ces deux valeurs, le jeu fonctionne hors ligne avec 4 villes de démonstration.

## Application Android
Le jeu appelle `window.CiteNative`. C'est le même pont que `RempartNative` dans Dernier Rempart : pubs récompensées, achats, vibration et bouton retour.

## Faire l'APK Android
Le dossier `apk/` contient le projet Android (Capacitor). Avec Node 24, Java 21 et le SDK Android :

```
cd apk
./faire_apk.sh
```

Il faut aussi la clé de signature (`cle-cite-lumiere.jks` + `keystore.properties`) dans `apk/`.
Elle n'est pas sur GitHub : garde-la bien, elle sert à faire les mises à jour sans perdre la partie des joueurs.

## Nouveautés 5.7

- **Modèles 3D d'artiste** : maisons, immeubles, tours, commerces, usines, services (police, pompiers, clinique,
  école), château d'eau, centrale, déchets et voitures viennent des packs gratuits de **Kenney** (City Kit
  Suburban, Commercial, Industrial, Roads, Car Kit). Couleurs de façades à la française, auvents à la couleur
  de chaque enseigne, jardinières et arbres sur les parcelles.
- **Routes du pack Kenney** : virages, carrefours avec passages piétons, culs-de-sac arrondis.
- **Plus rien ne se construit tout seul** : le joueur pose lui-même ses maisons et ses commerces.
  Les zones à peindre sont retirées (les anciennes parties sont nettoyées au chargement).
- **Demande de commerces** : un nouveau commerce demande 100 habitants de plus par commerce déjà posé ;
  la carte du menu affiche la demande et explique quand il en manque.

Crédits : modèles 3D de Kenney (www.kenney.nl), licence CC0 (domaine public, utilisation commerciale libre).

## Nouveautés 5.6

- **Image plus claire et plus gaie** : ciel bleu, herbe plus verte, ombres moins dures, couleurs plus vives le jour.
- **Routes arrondies** : virages en courbe, trottoirs avec bordure blanche, ligne au milieu qui suit le virage,
  passages piétons aux carrefours. **Parcelles** en dalle arrondie avec un rebord clair.
- **Bâtiments plus gais** : façades crème, pêche, menthe, bleu ciel ; volets et portes colorés (formes inchangées).
- **Menus refaits** : thème clair, boutons ronds en relief, fiches blanches arrondies, bouton Construire orange.
- **Usines et commerces** : les produits en arc de bulles rondes autour du bâtiment, la production dans un plateau
  en bas (Libre, en cours avec anneau de progression, prêt à récolter, + pour une place de plus), bouton « Tout ».
- **Caméra** : le zoom s'arrête à hauteur des toits.
- **Ville crédible sans perdre d'IPS** : police, pompiers et ambulances patrouillent autour de leur caserne,
  des habitants vont à pied à la mairie, à l'école, au marché et dans les commerces.
- Le suivi de voiture avec un nom est retiré.

## Nouveautés 5.5

- **Tous les bâtiments principaux refaits dans Blender** (scripts dans `blender/`, faits pour ce jeu) : maisons et villas,
  maisons de ville, immeubles en pierre à mansarde (3 variantes), tours d'habitation et de bureaux en modules empilés,
  boutiques et magasins, ateliers, entrepôts, usines à sheds (brique ou tôle, avec silos), grande usine,
  mairie (fronton, colonnes, beffroi à dôme), caserne de pompiers, commissariat, clinique, école, entrepôt.
  Formes arrondies et profondes, ombres douces calculées dans Blender, matières sans couture faites dans Blender
  (pierre, enduit, brique, tuiles, ardoise, zinc, béton, tôle ondulée). Aucune image ni aucun modèle d'un autre jeu.
- **Toucher un bâtiment** : il rebondit comme de la gelée, une onde de couleur part au sol, quelques étincelles, petit son.
- **Poser un bâtiment** : il tombe du ciel, rebondit, soulève de la poussière, avec un « boum » et une petite secousse.
- **Plus fluide sur tablette** (depuis 5.4.1) : forêt allégée, qualité qui baisse toute seule, niveau « Économie ».
- Les autres bâtiments (parcs, gare, aéroport, stade…) gardent leurs modèles d'avant.

## Nouveautés 5.4

- **Usines en vraie 3D** : grand hall en bardage métal, toit en dents de scie vitré, quais de chargement avec camions,
  silos, tuyaux, tapis roulant, cheminée en béton qui fume, bureaux sur le côté.
- **Nouvelle fenêtre des usines et des commerces** : à gauche ce qui est en cours (barre de progression, bouton Accélérer,
  Récolter), à droite tout ce qu'on peut fabriquer avec la recette (ce qu'on a / ce qu'il faut, en rouge si ça manque).
- **Fenêtres en creux** : en qualité « haute », les fenêtres des façades ont de la profondeur quand la caméra tourne.
- **Immeubles sculptés** : balcons avec garde-corps en fer, avancées vitrées sur plusieurs étages, corniches à deux niveaux.
- **Maisons détaillées** : toits qui dépassent avec une vraie épaisseur, perron avec auvent et poteaux, garage avec porte,
  cheminées, et les voitures garées ont la même forme que celles qui roulent.

## Nouveautés 5.3

- **Façades en vraies photos** sur les immeubles, les bureaux et les tours : briques, béton, verre, avec le relief et les reflets des vitres
  (textures Facade006, 018A, 019A, 020A, 021A, 022A, 024A, 025A d'ambientCG, licence CC0, ambientcg.com).
- Les étages et les fenêtres tombent juste : balcons et corniches s'alignent sur les étages de la photo.
- **La nuit**, les fenêtres allumées suivent les vraies fenêtres de la photo (lumière chaude, froide ou bleutée d'écran).
- **Toits équipés** : clims à ventilateur, gaines, aérations, cages d'escalier, verrières, antennes.
- Compteur d'images par seconde (IPS) en haut de l'écran, à masquer dans Réglages (5.2.1).

## Nouveautés 5.2

- **Nouveau rendu réaliste** : la lumière est calculée à chaque pixel, les vitres et les voitures reflètent le ciel.
- **Coins sombres** (occlusion ambiante) entre les murs, le sol et les toits, ombres plus longues, couleurs moins « jouet ».
- **Relief** sur les façades (fenêtres en creux, appuis en saillie, briques) et sur les toits.
- **Toits-terrasses sombres** avec membrane et taches, comme en vrai.
- **Herbe photographiée** (sparse_grass, Poly Haven, CC0).
- **Arbres ajourés** : feuillage fait de centaines de feuilles, on voit à travers.
- **Voitures profilées** : capot, pare-brise incliné, vraies roues, vitres brillantes.
- La nuit garde ses fenêtres allumées et ses lampadaires.

## Nouveautés 5.1

- **Matières photo** : murs, toits, routes et herbe ont un vrai grain (textures libres CC0 de Poly Haven, mélangées à nos dessins).
- **Immeubles moins cubiques** : immeubles en L, tours d'angle, attiques en retrait, rez-de-chaussée vitrés, corniches, tours de bureaux étagées.
- **Ombres au pied des bâtiments** et lumière plus naturelle (moins délavée).
- **Arbres plus naturels** (feuillages en grappes, verts moins criards).
- **Menus sombres semi-transparents**, façon jeu de gestion, avec des icônes fines.
- **Déplacer en restant appuyé** : appui long sur un bâtiment (mairie comprise) pour le déplacer du doigt. Les quartiers gardent leur nom.
- **Écran plus propre** : étiquettes de carte discrètes, au plus 4 alertes de zone à l'écran.

## Nouveautés 5.0
- Image plus réaliste : lumière douce, ombres, reflets sur l'eau, effet « maquette », réglage de qualité.
- Bâtiments détaillés, rues vivantes (arbres, lampadaires, piétons), petites usines refaites.
- Zones à peindre (habitations, commerces, industrie) : les bâtiments poussent seuls selon la demande.
- Cartes d'info : bonheur, pollution, électricité, eau, déchets, circulation.
- Mairie : budget avec curseurs d'impôts et de dépenses, 9 règles à activer, quartiers avec un nom (renommables).
- Horloge de la ville (jour et nuit), pause, vitesse ×1 / ×2 / ×3.
- Messages des habitants, et possibilité de suivre une voiture en la touchant.

## Nouveautés 4.5
- Première version avec le nouveau rendu (sans les zones).

## Nouveautés 4.2
- Design plus sobre et plus « pro » : une seule police (Inter), moins de couleurs, boutons plats, barre du bas plus claire.
- Fiche à gauche dans les menus ronds : on touche un objet et on voit tout de suite ce qu'il consomme (« 2 Bois · tu as 1 »), son temps et le stock.
- Maisons en boutons ronds : objets demandés autour de la maison, récompense affichée, et un objet manquant t'emmène à l'usine ou au magasin qui le fabrique.
- Couleurs claires : mairie bleue, usines marron, magasins de toutes les couleurs.
- Vraie autoroute à 2 × 2 voies : terre-plein central, glissières, grands lampadaires, portique bleu « Centre-ville », elle arrive en courbe à travers les collines puis se resserre en entrant en ville.
- Les voitures ont un vrai trajet : elles arrivent par l'autoroute, roulent jusqu'à une maison, un magasin ou une usine, rentrent dedans, puis d'autres en ressortent et repartent par l'autoroute. Sur l'autoroute, elles doublent à gauche et se rabattent.
- Police, pompiers, ambulance, bennes et bus sortent de leur bâtiment et patrouillent.
- Les pièces et les gemmes défilent dans le compteur quand elles arrivent.
- Passage de niveau : grand éclat doré avec « NIVEAU X », puis la fenêtre de récompense.

## Nouveautés 4.0
- La ville n'est plus une île carrée : grande campagne autour (collines, forêts, rochers, chemins de terre, montagnes au loin), plage avec parasols, phare, et une autoroute avec des voitures qui arrivent en ville sous un panneau « Bienvenue à … ».
- Écran d'accueil : la ville tourne en 3D derrière le logo, puis la caméra plonge sur la mairie.
- Pose d'un bâtiment plus claire : tout le décor devient blanc, seul le bâtiment reste en couleur avec un cadre jaune (rouge si la place ne va pas), un message dit pourquoi, et les boutons ✕ / ✓ suivent le bâtiment.
- Bulles au-dessus des usines et des magasins : anneau vert qui avance pendant la fabrication, « zzZ » quand ils ne font rien.
- Usines et magasins : le décor s'assombrit, les objets à fabriquer s'affichent en ronds à gauche du bâtiment, les places de production à droite, le nom en bas avec ‹ › pour passer au suivant. Le bouton « i » ouvre la fiche complète.
- Terrains à acheter : petits boutons « + » et une seule ligne pointillée autour de la ville, à la place des panneaux « À VENDRE ».

## Nouveautés 3.0 et 3.1
- Jeu en horizontal (l'appli Android reste en largeur).
- Ciel, nuages, mer animée, couchers de soleil, vue au ras des rues.
- Grues, chantiers qui montent, confettis, avion à banderole, oiseaux, plage.
- Onglet « Loisirs » : école, cinéma, musée, stade (beauté et impôts en plus).
- Coups durs dès le niveau 8 : incendie (les pompiers protègent), tempête, tornade. On répare avec des objets ou des gemmes.
- Défi de la semaine (tâches à 3 étoiles, classement, récompenses le lundi).
- Pass du maire : 25 paliers par mois, ligne gratuite et ligne en or (120 gemmes).
- Aéroport (niveau 12) : remplis les 6 caisses de l'avion cargo.
