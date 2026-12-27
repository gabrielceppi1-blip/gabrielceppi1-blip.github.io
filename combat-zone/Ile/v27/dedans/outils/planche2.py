from PIL import Image,ImageDraw,ImageFont
import os
D='/tmp/claude-0/s/676820219990/scratchpad/v27/dedans/';f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',14);W,H=400,267;L=[]
for n,t in(('a_chateau','EN JEU : grande salle du chateau'),('e_chambre','EN JEU : chambre du chateau'),('d_tour',"EN JEU : tour d'angle"),('b_parking','EN JEU : parking'),('c_vestiaire','EN JEU : vestiaire du stade'),('f_sejour','EN JEU : sejour')):
    p=D+'jeu/vues2/%s.jpg'%n
    if os.path.exists(p): L.append((t,Image.open(p)))
if os.path.exists(D+'essai/v6.jpg'):
    a=Image.open(D+'essai/v6.jpg');w,h=a.width//3,a.height//2
    for k,t in enumerate(('cuisine du chateau','cave a tonneaux','chapelle du cimetiere',"hall d'une tour",'buvette du stade','grenier')): L.append(('Blender : '+t,a.crop((w*(k%3),h*(k//3),w*(k%3)+w,h*(k//3)+h))))
o=Image.new('RGB',(4*W,-(-len(L)//4)*H),(245,240,230))
for i,(t,a) in enumerate(L):
    a=a.convert('RGB');k=max(W/a.width,H/a.height);a=a.resize((int(a.width*k)+1,int(a.height*k)+1));o.paste(a.crop(((a.width-W)//2,(a.height-H)//2,(a.width-W)//2+W,(a.height-H)//2+H)),(i%4*W,i//4*H));d=ImageDraw.Draw(o);x,y=i%4*W,i//4*H;d.rectangle([x,y,x+d.textlength(t,font=f)+10,y+20],fill=(20,60,40));d.text((x+5,y+2),t,font=f,fill=(255,255,255))
o.save(D+'vues/PLANCHE2.jpg',quality=85);print(o.size,len(L))
