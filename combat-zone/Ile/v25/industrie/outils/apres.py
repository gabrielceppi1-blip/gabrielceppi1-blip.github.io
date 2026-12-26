"""same cameras as avant.py, with our pieces: python3 apres.py -> banc/apres.json ; then feuille(): vues/avant_apres.jpg"""
import json,sys
I="/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/";a=json.load(open(I+"banc/avant.json"));N=dict(entrepot="entrepot_ind_1",depot="depot_ind_1",grue_quai="grue_quai_ind",prefa_double="prefa_double_ind_1",hangar="hangar_ind_1",caserne="caserne_ind_1",baraque="baraque_ind_1",bunker="bunker_ind_1",usine="usine_ind",hall_acier="hall_acier_ind",halle_peage="halle_peage_ind",halle_scierie="halle_scierie_ind",mirador="mirador_ind",guet="guet_ind",poste_radar="poste_radar_ind",controle="controle_ind",tente="tente_ind_1",citerne="citerne_ind_1",heliport="heliport_ind",silo="silo_ind_1")
P=[[N[p[1]],N[p[1]],p[2],p[3],p[4],p[5],None] for p in a["pieces"] if p[1] in N]
if len(sys.argv)<2: json.dump(dict(pieces=P,vues={k:v for k,v in a["vues"].items() if k in N},ombre=40),open(I+"banc/apres.json","w"));print(len(P))
else:
    from PIL import Image,ImageDraw,ImageFont
    f=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",15);T=dict(entrepot="Entrepôt",depot="Grand dépôt",grue_quai="Grue du quai",prefa_double="Capitainerie",hangar="Hangar",caserne="Caserne",baraque="Baraque",bunker="Abri",usine="Usine",hall_acier="Aciérie",halle_peage="Péage",halle_scierie="Scierie",mirador="Mirador",guet="Tour de guet",poste_radar="Radar",controle="Tour de contrôle",tente="Tente",citerne="Citerne",heliport="Aire d'hélicoptère",silo="Silo");K=list(N);w,h=480,300;s=Image.new("RGB",(4*w,((len(K)+1)//2)*(h+4)),(18,18,20));d=ImageDraw.Draw(s)
    for i,k in enumerate(K):
        x,y=i%2*2*w,i//2*(h+4)
        for j,(r,t) in enumerate((("vues/avant/","avant"),("vues/apres/","après"))):
            s.paste(Image.open(I+r+k+".jpg").resize((w-3,h)),(x+j*w,y));q=f"{T[k]}, {t}";l=d.textlength(q,font=f);d.rectangle((x+j*w,y+h-24,x+j*w+l+14,y+h),fill=(18,18,20));d.text((x+j*w+7,y+h-21),q,font=f,fill=(238,232,214))
    s.save(I+"vues/avant_apres.jpg",quality=87);print(s.size)
