"""textes_mo.py : noms et cases de la planche des panneaux (2048 x 1024) et des affiches (1536 x 1408). Un seul endroit pour les noms."""
W,H=2048,1024
SIG=['parking','passage','interdit','enfants','priorite','rondpoint','bus','statinterdit','vitesse','danger','croix','hopital']
LIEUX=['VERTIGE','CENT-MARCHES','MORTE-LUNE','VENT-DEBOUT','SANG-FROID','DERNIER-RANG','GRAND-FRISSON','BÉTON-FRAIS','PORT-ROUILLE','FORT-SILENCE','BRAISE-NOIRE','GARE-MINUIT','COUP-FRANC','HAUTE-TENSION','TÔLE-FROIDE','CLAIR-ALLÉE','BONNE-AFFAIRE','PLEIN-PHARE','MARÉE-BASSE']
RUES=['BOULEVARD DU GUET','RUE DES TROIS-CLOCHES','RUE HAUTE','RUE DU PUITS','RUE DES TANNEURS','RUE DU MARCHÉ','RUE DE LA VERRERIE',"RUE DE L'HÔPITAL",'RUE DE LA GARE',"RUE DE L'ÉCOLE",'AVENUE DU STADE','PLACE DES CENT-MARCHES']
HOP=['HÔPITAL >','< HÔPITAL','URGENCES >','< URGENCES']
AFF=[1,6,9,11,18,20,22,25,34,35,41,44,48,50,40];AW,AH=1536,1408
def case(k,i):
    if k=='sig': return i*170+1,1,168,168
    if k=='ent': return i%6*341,171+i//6*83,340,82
    if k=='dir': return i%6*341,504+i//6*45,340,44
    if k=='dist': return i*102,685,100,44
    if k=='rue': return i%6*341,731+i//6*73,340,72
    if k=='hop': return i*341,879,340,84
    return dict(dos=(1380,880,130,130),bois=(1520,880,260,130))[k]
def uv(k,i=0):
    x,y,w,h=case(k,i);return x/W+.0006,(x+w)/W-.0006,y/H+.0012,(y+h)/H-.0012
def uva(i): x,y=i%5*306,i//5*466;return (x+1)/AW,(x+303)/AW,(y+1)/AH,(y+461)/AH
