from PIL import Image,ImageDraw,ImageFont
import os
D='/tmp/claude-0/s/676820219990/scratchpad/v27/dedans/';f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15);W,H=400,250;L=[]
s=Image.open(D+'essai/s1.jpg');c=lambda i:s.crop((480*(i%4),520*(i//4)+110,480*(i%4)+480,520*(i//4)+410))
L+=[('SAPINS AVANT',c(0)),('AVANT, DE PRES',c(1)),('APRES',c(2)),('APRES, DE PRES',c(3)),('SOUS LA NEIGE',c(5))]
def coupe(p,i,n,t): 
    if os.path.exists(D+p): a=Image.open(D+p);w,h=a.width//n,a.height;h=h if i[1] is None else 400;L.append((t,a.crop((w*i[0],(i[1] or 0)*400,w*i[0]+w,(i[1] or 0)*400+min(h,400)))))
av=Image.open(D+'essai/av.jpg') if os.path.exists(D+'essai/av.jpg') else None
if av:
    for k,t in enumerate(('AVANT : sejour','AVANT : cuisine','AVANT : parking')): L.append((t,av.crop((640*k,0,640*k+640,400))))
ap=Image.open(D+'essai/ap.jpg')
for k,t in enumerate(('sejour','cuisine','chambre','salle a manger','salon','cuisine (mitoyenne)','bureau (mairie)','bain','parking 1','parking 2')):
    if k<ap.width//640*(ap.height//400): L.append(('APRES : '+t,ap.crop((640*(k%5),400*(k//5),640*(k%5)+640,400*(k//5)+400))))
for n,t in(('a_sejour','EN JEU : sejour'),('b_chambre','EN JEU : chambre'),('c_cuisine','EN JEU : cuisine'),('d_parking','EN JEU : parking'),('e_vieille','EN JEU : vieille maison'),('f_sapin','EN JEU : epicea'),('g_neige','EN JEU : sapins en haut')):
    if os.path.exists(D+'jeu/vues/%s.jpg'%n): L.append((t,Image.open(D+'jeu/vues/%s.jpg'%n)))
n=5;o=Image.new('RGB',(n*W,-(-len(L)//n)*H),(245,240,230))
for i,(t,a) in enumerate(L):
    a=a.convert('RGB');k=max(W/a.width,H/a.height);a=a.resize((int(a.width*k)+1,int(a.height*k)+1));a=a.crop(((a.width-W)//2,(a.height-H)//2,(a.width-W)//2+W,(a.height-H)//2+H));o.paste(a,(i%n*W,i//n*H));d=ImageDraw.Draw(o);x,y=i%n*W,i//n*H;d.rectangle([x,y,x+d.textlength(t,font=f)+10,y+21],fill=(20,60,40));d.text((x+5,y+2),t,font=f,fill=(255,255,255))
o.save(D+'vues/PLANCHE.jpg',quality=84);print(o.size,len(L))
