# The patch note of V1.6 on the live page. python3 notes16.py
import json
p='/tmp/claude-0/s/676820219990/scratchpad/direct/etat.json';d=json.load(open(p))
A=["Tout ce qui est dans la V1.5, juste au-dessus : la V1.6 contient les deux.",
"Le grand saut graphique. Lumière : cinq vrais ciels, brume dorée vers le soleil, rayons entre les arbres, flaques qui reflètent tout.",
"La nature : dix sortes d’arbres (érables dorés et rouges, bouleaux, chênes, sapins, pins…), hautes herbes, fougères, feuilles mortes, rochers moussus, montagnes enneigées au fond.",
"Les maps zombies refaites : murs fissurés, crépi qui tombe sur les briques, rouille, tags, routes abîmées, intérieurs sales, câbles et linge aux fenêtres.",
"Les zombies : onze corps au lieu de cinq, de vrais visages, plusieurs façons de marcher, de courir et de tomber. Du vrai sang au sol et sur les murs.",
"Les soldats du salon, ultra réalistes, sont maintenant dans les parties.",
"La manche 50 : un seul boss gigantesque, LE BÉHÉMOTH, 4,60 m de haut, qui saute, frappe le sol et lance des rochers, avec 5 hélicos et sa barre de vie tout en haut de l’écran.",
"La grande fin de la manche 100 : véhicules de partout, une quinzaine d’escouades en parachute, boucliers, miniguns, sacs à dos énormes, la base montée sous tes yeux, les avions de chasse, les bombes, le colonel qui te serre la main.",
"L’affichage en partie refait dans le style des menus : carte carrée, boussole en haut, vie, argent et munitions bien lisibles.",
"Une musique d’orchestre pendant le chargement et contre le boss.",
"Un réglage « Ultra » pour les gros PC : ombres plus fines, plus d’herbe, plus de détails au loin."]
C=[
"Une centaine de murs, de toits, de cartons et de troncs étaient lus comme du métal : ils brillaient comme des miroirs. Ils ont retrouvé leur vraie couleur.",
"À plusieurs : le jeu d’un copain se figeait pour toujours si l’hôte avait déjà vu la manche 50.",
"Les soldats et les joueurs avaient des trous dans le corps quand on les voyait de loin. Le zombie sans torse est réparé aussi.",
"Grand écran : ta vie était cachée par d’autres textes, et la boussole écrite par-dessus d’autres panneaux.",
"Le film du boss se jouait derrière l’armurerie si elle était ouverte, ou montrait un mur au lieu du géant.",
"Le boss tué en plein saut restait accroché dans le ciel, et ses cadeaux ne tombaient jamais.",
"Passer la grande fin arrêtait aussi la partie : tu peux maintenant choisir de continuer à la manche 101.",
"Les taches de sang restaient suspendues en l’air quand le bus repartait.",
"Une caisse flottait sur la carte de nuit, et on passait à travers des chaises empilées.",
"Les bots de l’île poussaient contre les parois des conteneurs du port.",
"À la manette, l’écran de fin de la guerre ne répondait à aucun bouton."
]
for n in d['notes']:
    if n.get('v')=='V1.6' or n.get('version')=='V1.6': n['a']=A;n['c']=C
    print({k:(v if not isinstance(v,list) else len(v)) for k,v in n.items()})
json.dump(d,open(p,'w'),ensure_ascii=False)
