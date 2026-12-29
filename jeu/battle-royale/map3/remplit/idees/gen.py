import re
T=open('pose.txt').read();ou={m[1]:(m[2],m[3]) for m in re.finditer(r'   (.+?) : en (-?\d+),(-?\d+)',T)}
D={'LA GRANDE ANTENNE':"une antenne radio rouge et blanche de 60 m tenue par des câbles, dans un champ près de CLAIR-ALLÉE. On la voit de très loin, on se bat autour du grillage et du local ; un coffre est dedans.",
'LE PHARE DE L ILOT':"un vieux phare de 31 m sur l'îlot, avec la cabane du gardien et sa barque. Une seule route pour y aller : facile à tenir, difficile à quitter. Un coffre.",
'LES TROIS EOLIENNES':"trois éoliennes de 42 m en ligne sur la hauteur, à l'ouest de FORT-SILENCE. On s'y repère de partout, et on s'abrite derrière les pieds et les caisses. Un coffre.",
'LE TRAIN TOMBE DU PONT':"quatre wagons ont basculé du pont du chemin de fer : un plante du nez dans la pente, un est couché dans la rivière, les caisses sont partout. La voie reste libre. Un coffre.",
'LE CANON GEANT':"un canon de 31 m monté sur rails, oublié sur un bout de voie avec ses obus, près du TERRAIN VAGUE. Un mur d'acier pour se cacher, un coffre à côté.",
'LE SOUS-MARIN ECHOUE':"un vieux sous-marin rouillé de 52 m, couché sur la plage à l'est de MARÉE-BASSE, avec le camp de ceux qui le vident. Un coffre dans le camp.",
'LA TOUR EN RUINE':"une vieille tour de garde couverte de mousse, dans une enceinte de pierre à moitié tombée. Un coffre.",
'L ANGE DE PIERRE':"une statue d'ange de 14 m avec son socle, sur une place fleurie entre PLEIN-PHARE et MORTE-LUNE. Un lieu de rendez-vous qu'on reconnaît tout de suite. Un coffre au pied.",
'LA BOMBE GEANTE':"une énorme bombe qui n'a pas explosé, plantée dans un champ près de VERTIGE, entourée de barrières et du camp des démineurs. Un coffre.",
'LA PENICHE EN TRAVERS':"une péniche de 42 m coincée en travers de la rivière, près de l'autoroute : elle sert de pont de secours. Un coffre sur la rive.",
'LE CAMION DANS LA RIVIERE':"un camion a raté le pont au nord et a fini le nez dans l'eau, sa cargaison sur la rive. Un coffre à fouiller."}
O=['# CE QUE J\'AI AJOUTÉ DE MOI-MÊME : LES GRANDS REPÈRES','']+['- **%s** (%s, %s) : %s'%(n.replace(' L ILOT'," L'ÎLOT").replace('L ANGE',"L'ANGE"),*ou[n],t) for n,t in D.items() if n in ou];non=[n for n in D if n not in ou]
if non: O+=['','Pas encore sur la carte : '+', '.join(non)+'.']
open('RAPPORT.md','w').write('\n'.join(O)+'\n');print(len(ou),'reperes ; pas poses :',non)
