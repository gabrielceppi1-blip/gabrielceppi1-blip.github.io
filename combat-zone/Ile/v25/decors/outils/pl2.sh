D=/tmp/claude-0/s/676820219990/scratchpad/v25/decors; V=$D/vues; L=(); a(){ [ -f $V/$1.jpg ] && L+=("$V/$1.jpg=$2"); }
a s1 "Station Corvanne : prix, auvent, boutique (remplace la station)"; a s2 "Pompes à trois tuyaux, compteurs, arceaux, caniveau et grille"; a s3 "La boutique : rayons pleins des produits de l'équipe O, frigos"; a n3 "La même au crépuscule, lampes allumées"
a o1 "L'ancienne station Huiles Granval, fermée depuis longtemps"; a k1 "Garage Trévanne : deux rideaux, quatre portes"; a k2 "Pont élévateur, fosse, établi, moteur au bout de sa chaîne"; a q1 "Le marché de Clervallon, à sa vraie place"
a q2 "Étals, guirlande, bâche tombée"; a potager "Le potager des Trois-Granges et sa serre"; a r1 "Le camp de réfugiés de L'Anse-Grise"; a f1 "Le poste de contrôle détruit, route du camp Valtour"
a st1 "Le stade des Tilleuls, Vieux-Malrive"; a w1 "Le wagon renversé au bord de la voie"; a u1 "Panneaux de route, tous dessinés par nous"; a u2 "Abribus, tableau d'avis, fontaine, cabine"
python3 $D/outils/planche.py $D/log/.d2.jpg "Montambre 2.5 : stations, garage, rues et petits lieux" 2 "${L[@]}" && mv $D/log/.d2.jpg /tmp/claude-0/s/676820219990/scratchpad/v25/vues/decors2.jpg
