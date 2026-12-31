# EN LIGNE
Sans serveur à nous : `lien.js` (PeerJS), jusqu'à 4 joueurs, celui qui crée la salle fait la partie (`reseau.js`). Recherche publique : `recherche.js`, vrais ms : `ligne.js`. Compteur vrai : `presence.js`.
## Décisions
Pas de faux joueurs : le jeu dit que les places libres sont des bots. Recherche vivante, joueurs qui arrivent un à un. Tout le monde ensemble, PC et téléphone.
## Vitesse (31 déc.)
L'hôte fait l'heure de la partie : ce que l'image n'a pas eu le temps de jouer est rattrapé par petits pas (`rattrape` dans `jeu.js`, et l'horloge d'à côté quand la fenêtre est cachée ou couverte). Mesuré par `duo` : 1,0 s de jeu par seconde à 8 images/s, cachée ou couverte.
## Reste
Jeu à trois jamais bien réglé. Même ciel pour deux joueurs : le message part, jamais vérifié avec deux vrais ordinateurs. Vrai serveur : quand il le dira.
