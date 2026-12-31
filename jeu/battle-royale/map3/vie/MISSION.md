# CE QUI BOUGE : la map vit toute seule (« fais le maximum pour qu'elle soit grave vivante », joueur, 29 déc., vers 12 h 30)
S = /tmp/claude-0/s/676820219990/scratchpad. Dossier : D = S/equipes/vie. À faire dans le programme, léger, sur une copie de S/equipes/final/jeu ; rendre un `pose_code.py` relançable. Tout s'arrête au-delà de 150 m (180 m pour les grandes choses) et rien ne coûte plus de 0,3 ms par image en tout.
1. **Feux de circulation** : vert, orange, rouge, chaque carrefour cohérent (matières `feu_rouge`, `feu_orange`, `feu_vert` du mobilier).
2. **Ailes du moulin, grande roue et manèges, faisceau du phare, girouettes, roue du concasseur, aimant de la casse** : tournent ou se balancent doucement. Les collisions ne bougent pas : seulement ce qu'on ne peut pas toucher.
3. **Fumée** aux cheminées (maisons, usine, gare, cabanons), vapeur sur 3 ou 4 bouches d'égout en ville.
4. **Drapeaux, linge, toiles des étals, guirlandes** au vent du jeu.
5. **Pigeons** sur les places : s'envolent quand on approche (utile en partie : ça trahit un joueur) ; mouettes au port et à la plage, corbeaux dans les champs.
6. **Lumières** : fenêtres et lampadaires qui s'allument quand il fait sombre.
7. **Sons de lieu** avec ceux déjà dans le jeu ou CC0 : oiseaux, vent, cloche de la place à l'heure pleine, eau de fontaine, goutte dans les tuyaux, musique de manège au loin. Aucun appel à ElevenLabs. Jamais assez fort pour cacher des pas.
