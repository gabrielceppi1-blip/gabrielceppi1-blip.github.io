"""signes_ml.py : planche 2048 des tableaux et pancartes (redessinee 5 fois plus fin, donc nette) + plafond blanc uni moule. Ecrit pret/ml_signes_col.webp, ml_plafond_col.webp, donnees/signes.json"""
import math,random,json,numpy as np
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/manoir/';O=D+'pret/';K=5
def sc(p): return [sc(q) if isinstance(q,(tuple,list)) else float(q)*K for q in p]
def pl(p): p=sc(p);return [tuple(q) if isinstance(q,list) else q for q in p]
class DK:
    def __init__(s,I): s.d=ImageDraw.Draw(I)
    def rectangle(s,p,fill=None,outline=None,width=1): s.d.rectangle(pl(p),fill=fill,outline=outline,width=width*K)
    def ellipse(s,p,fill=None,outline=None,width=1): s.d.ellipse(pl(p),fill=fill,outline=outline,width=width*K)
    def line(s,p,fill=None,width=1): s.d.line(pl(p),fill=fill,width=int(width*K+1))
    def polygon(s,p,fill=None): s.d.polygon(pl(p),fill=fill)
    def pieslice(s,p,a,b,fill=None): s.d.pieslice(pl(p),a,b,fill=fill)
    def rounded_rectangle(s,p,r,fill=None): s.d.rounded_rectangle(pl(p),r*K,fill=fill)
    def text(s,p,t,font=None,fill=None): s.d.text((p[0]*K,p[1]*K),t,font=font,fill=fill)
    def textbbox(s,p,t,font=None): return [v/K for v in s.d.textbbox((0,0),t,font=font)]
src=open(D+'donnees/matieres_ml.py',encoding='utf8').read();src='# tableaux'+src.split('# tableaux',1)[1].split("I.save(O+'ml_signes")[0]
src=src.replace("Image.new('RGBA',(1024,1024),(0,0,0,0));d=ImageDraw.Draw(I)","Image.new('RGBA',(1024*K,1024*K),(0,0,0,0));d=DK(I)").replace("%f,s)","%f,s*K)").replace("'LABYRINTHE',22","'LABYRINTHE',18").replace("pan(i*170,824,166,50,n,24","pan(i*170,824,166,50,n,22").replace("'ECURIES'","'ÉCURIES'").replace("'COMETE'","'COMÈTE'")
exec(src)
S1={**{'p%d'%i:(i*256,0,254,190) for i in range(4)},**{'q%d'%i:(i*204,196,200,260) for i in range(5)},'grand':(0,462,508,240),'heure':(510,464,240,240),'nom':(0,712,508,104),'orangerie':(516,712,250,50),'ecuries':(516,766,250,50),**{'c%d'%i:(i*170,824,166,50) for i in range(6)},'lune':(0,879,170,143),'soleil':(156,880,140,140),'tapis':(300,882,340,138),'cave':(650,884,170,60),'laby':(650,950,170,60),'potager':(774,712,248,104)}
W=dict(p0=700,grand=760,tapis=580,heure=480,nom=760,orangerie=780,ecuries=780,p1=440,p2=440,p3=440,lune=340,soleil=300,cave=300,laby=330,potager=420,**{'q%d'%i:330 for i in range(5)},**{'c%d'%i:250 for i in range(6)})
A=Image.new('RGBA',(2048,2048),(0,0,0,0));CT={};x=y=4;hl=0
for k in sorted(W,key=lambda k:-W[k]*S1[k][3]/S1[k][2]):
    a,b,w,h=S1[k];tw=W[k];th=round(tw*h/w)
    if x+tw>2044: x=4;y+=hl+8;hl=0
    c=I.crop((a*K,b*K,(a+w)*K,(b+h)*K))
    if k=='lune': c.paste((0,0,0,0),(int(158*K),0,w*K,h*K))
    A.paste(c.resize((tw,th),Image.LANCZOS),(x,y));CT[k]=(x,y,tw,th);x+=tw+8;hl=max(hl,th)
print('bas de planche',y+hl);A.save(O+'ml_signes_col.webp',quality=88,method=5);json.dump(CT,open(D+'donnees/signes.json','w'))
P=Image.open(O+'ml_plafond_col.webp').convert('L');p=np.asarray(P,'f4')/255;p=p/p.mean();c=np.array([247,243,234],'f4')*(1+.05*np.clip(p-1,-1,1))[...,None];Image.fromarray(np.clip(c,0,255).astype('u1')).save(O+'ml_plafond_col.webp',quality=82,method=5)
A.convert('RGB').resize((1024,1024)).crop((0,0,1024,(y+hl)//2+4)).save(D+'essai/signes.jpg',quality=80)
