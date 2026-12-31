"""zooms.py : avant / apres vu du ciel de trois endroits coupes -> ZOOMS.jpg"""
exec(open('planche.py').read().split('\na=im(')[0])
import tisse as TS
a=im(S+'serre/etat_31/pret/',S+'serre/etat_31/pret/m2_jeu.json',(120,50,1000));b=im('p/','p/m2_jeu.json',(165,70,822));c={q['nom']:q['centre'][:2] for q in G0['quartiers']+G0['petits']};c1={q['nom']:q['centre'][:2] for q in G1['quartiers']+G1['petits']}
P=[('MORTE-LUNE','BÉTON-FRAIS'),('CENT-MARCHES','VERTIGE'),('BRAISE-NOIRE','VENT-DEBOUT')];L=640;o=Image.new('RGB',(2*L+20,80+3*(L//4*3+14)),(18,28,40));d=ImageDraw.Draw(o);d.text((L/2,42),'AVANT',fill=(255,255,255),font=F2,anchor='mm');d.text((L*1.5+20,42),'APRÈS',fill=(255,211,77),font=F2,anchor='mm')
for r,(u,v) in enumerate(P):
    for k,(I,cc) in enumerate(((a,c),(b,c1))):
        x,y=(cc[u][0]+cc[v][0])/2+1280,1280-(cc[u][1]+cc[v][1])/2;w=310;I2=I.crop((int(x-w),int(y-w*.75),int(x+w),int(y+w*.75))).resize((L,L//4*3),Image.LANCZOS);o.paste(I2,(k*(L+20),80+r*(L//4*3+14)))
        for n in(u,v): d.text((k*(L+20)+(cc[n][0]+1280-x+w)*L/(2*w),80+r*(L//4*3+14)+(1280-cc[n][1]-y+w*.75)*L/(2*w)),n,fill=(255,255,255),font=F1,anchor='mm',stroke_width=4,stroke_fill=(16,30,46))
o.save('ZOOMS.jpg',quality=88);print(o.size)
