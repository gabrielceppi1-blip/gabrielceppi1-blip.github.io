"""signes2_vt.py : agrandit la planche d'enseignes (1024 x 1024 -> 1024 x 2048) : 8 enseignes, 5 tags inventes, 6 affiches, fissures et coulures. Se relance."""
import numpy as np,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/vertige/';f=D+'pret/vt_signes_col.webp';H=Image.open(f).convert('RGBA').crop((0,0,1024,1024))
I=Image.new('RGBA',(1024,2048),(0,0,0,0));B=Image.new('RGBA',(1024,1024),(0,0,0,0));d=ImageDraw.Draw(B);T='/usr/share/fonts/truetype/dejavu/DejaVu%s.ttf';F=lambda s,n='Sans-Bold':ImageFont.truetype(T%n,s)
E_=[('QUINCAILLERIE BORNE',(214,120,44),(48,40,36),0),('DISQUES OKTO',(236,196,70),(178,48,40),0),('GLACIER PIVOT',(232,238,236),(196,84,96),1),('JOUETS TILLO',(66,140,150),(255,240,200),0),('PRESSING NIVA',(52,104,168),(244,246,240),0),('ÉPICERIE MORÉ',(110,52,44),(246,222,170),1),('CÉRAMIQUE ANDO',(226,214,190),(44,92,96),1),('PAPETERIE LUNO',(206,72,56),(255,246,228),0)]
for i,(t,a,b,s) in enumerate(E_):
    x,y=i%2*512,i//2*64;d.rectangle([x+1,y+1,x+510,y+62],fill=a+(255,));d.rectangle([x+6,y+6,x+505,y+57],outline=b+(255,),width=2);z=42
    while d.textbbox((0,0),t,font=F(z,'Serif-Bold' if s else 'Sans-Bold'))[2]>470: z-=1
    d.text((x+256,y+30),t,font=F(z,'Serif-Bold' if s else 'Sans-Bold'),fill=b+(255,),anchor='mm')
# tags : lettres gonflees, tournees une a une, contour, eclat, coulures. Mots inventes
q=random.Random(4)
for (t,x0,w,c1,c2,c3) in(('VOLTO',0,330,(240,196,40),(226,78,48),(34,38,44)),('KIRO',332,270,(92,196,206),(240,244,238),(28,62,96)),('ZEN 7',604,250,(238,110,60),(250,226,120),(70,30,28)),('ouf!',856,166,(120,190,80),(240,250,210),(30,70,44))):
    L=Image.new('RGBA',(w*2,500),(0,0,0,0));x=30;s=int(min(300,(w*2-50)/len(t)*1.55))
    for lay in(0,1,2):
        x=34+0*lay
        for k,ch in enumerate(t):
            g=Image.new('RGBA',(460,460),(0,0,0,0));e=ImageDraw.Draw(g);fo=F(s);kw=dict(font=fo,anchor='mm')
            if lay==0: e.text((238,238),ch,fill=c3+(255,),stroke_width=34,stroke_fill=c3+(255,),**kw)
            if lay==1: e.text((230,230),ch,fill=c1+(255,),stroke_width=20,stroke_fill=c1+(255,),**kw)
            if lay==2:
                m=Image.new('L',(460,460),0);ImageDraw.Draw(m).text((230,230),ch,fill=255,**kw);a=np.asarray(m,'f4')/255*np.clip(1.15-np.linspace(0,1.9,460),0,1)[:,None];g=Image.fromarray(np.dstack([np.full((460,460),v,'u1') for v in c2]+[(a*235).astype('u1')]))
            g=g.rotate((k%2*2-1)*(5+k*2),resample=Image.BICUBIC);adv=(w*2-60)/len(t);L.alpha_composite(g,(max(0,int(x+adv*(k+.5)-230)),max(0,20+(k%2)*24))) if x+adv*(k+.5)-230>=0 else L.alpha_composite(g.crop((int(230-x-adv*(k+.5)),0,460,460)),(0,20+(k%2)*24))
    e=ImageDraw.Draw(L)
    for _ in range(5): u=q.randint(60,w*2-60);h=q.randint(40,110);e.line([(u,330),(u,350+h)],fill=c3+(200,),width=6)
    B.alpha_composite(L.resize((w,250),Image.LANCZOS),(x0,257))
# affiches : 6 autres dessins, a plat
A=[('NUIT DU RAIL',(38,70,104),(244,190,70),'rail'),('SALON DU PAIN',(238,206,150),(170,70,40),'pain'),('KAYAK CLUB',(70,160,170),(250,240,220),'vague'),('CINÉ PLEIN AIR',(210,70,54),(255,236,190),'cine'),('MARCHE AUX FLEURS',(246,240,226),(214,90,110),'fleur'),('RADIO CIME',(250,200,60),(40,60,80),'onde')]
for i,(t,a,b,k) in enumerate(A):
    x,y,w,h=i*170+1,511,167,237;P=Image.new('RGBA',(w*3,h*3),a+(255,));e=ImageDraw.Draw(P);W3,H3=w*3,h*3;m=tuple(int(u*.6+v*.4) for u,v in zip(a,b))
    if k=='rail': [e.line([(W3/2+s*30*z,H3*.78),(W3/2+s*6,H3*.30)],fill=b+(255,),width=14) for s in(-1,1) for z in(5,)];[e.line([(W3/2-24-u*22,H3*(.34+u*.075)),(W3/2+24+u*22,H3*(.34+u*.075))],fill=m+(255,),width=8+u*3) for u in range(6)];e.ellipse([W3*.6,40,W3*.86,40+W3*.26],fill=b+(255,))
    if k=='pain': [e.ellipse([70+u*36,170+u*90,W3-150+u*36,300+u*90],fill=b+(255,)) for u in range(3)];[e.line([(150+u*36+v*60,190+u*90),(180+u*36+v*60,270+u*90)],fill=a+(255,),width=10) for u in range(3) for v in range(4)]
    if k=='vague': [e.line([(u,H3*(.38+.12*v)+34*math.sin(u/44+v)) for u in range(0,W3,6)],fill=b+(255,),width=26) for v in range(4)];e.polygon([(90,250),(W3-90,250),(W3/2,310)],fill=(226,110,50,255))
    if k=='cine': e.rectangle([60,130,W3-60,420],fill=b+(255,));e.polygon([(W3*.42,190),(W3*.42,360),(W3*.66,275)],fill=a+(255,));[e.rectangle([60+u*48,90,86+u*48,114],fill=b+(255,)) for u in range(8)]
    if k=='fleur': [(lambda cx,cy,r:([e.ellipse([cx+r*math.cos(z)-r*.62,cy+r*math.sin(z)-r*.62,cx+r*math.cos(z)+r*.62,cy+r*math.sin(z)+r*.62],fill=(b if u%2 else (236,160,50))+(255,)) for z in np.linspace(0,6.28,7)[:-1]],e.ellipse([cx-r*.5,cy-r*.5,cx+r*.5,cy+r*.5],fill=(70,120,70,255))))(*q_) for u,q_ in enumerate(((150,180,58),(350,230,70),(200,400,76),(390,450,48)))]
    if k=='onde': [e.arc([W3/2-r,300-r,W3/2+r,300+r],200,340,fill=b+(255,),width=22) for r in(70,130,190)];e.polygon([(W3/2-60,H3*.76),(W3/2+60,H3*.76),(W3/2,290)],fill=b+(255,))
    z=60
    while e.textbbox((0,0),t,font=F(z))[2]>W3-50: z-=2
    e.text((W3/2,H3-58),t,font=F(z),fill=b+(255,),anchor='mm');B.alpha_composite(P.resize((w,h),Image.LANCZOS),(x,y))
# fissures (2) et coulures (2) : fond transparent
def fissure(w,h,g):
    q=random.Random(g);L=Image.new('RGBA',(w*3,h*3),(0,0,0,0));e=ImageDraw.Draw(L)
    def va(x,y,a,l,ep):
        while l>0 and ep>.8:
            s=q.uniform(12,30);a+=q.uniform(-.55,.55);X,Y=x+s*math.cos(a),y+s*math.sin(a);e.line([(x,y),(X,Y)],fill=(58,50,44,235),width=max(1,round(ep)));e.line([(x+2,y+2),(X+2,Y+2)],fill=(246,238,222,90),width=1);x,y=X,Y;l-=s;ep*=.985
            if q.random()<.16: va(x,y,a+q.choice((-1,1))*q.uniform(.5,1.1),l*.45,ep*.6)
    va(w*1.5,6,1.57,h*2.7,7);return L.resize((w,h),Image.LANCZOS)
B.alpha_composite(fissure(200,260,3),(0,756));B.alpha_composite(fissure(200,260,8),(204,756));B.alpha_composite(fissure(200,260,15).rotate(180),(408,756))
for i in range(2):
    a=np.zeros((260,200),'f4');g=np.random.default_rng(i)
    for _ in range(26): x=g.integers(14,186);l=g.uniform(.25,1.);w=g.uniform(2,8);yy,xx=np.mgrid[0:260,0:200];a+=np.exp(-((xx-x)/w)**2)*np.clip(1-yy/260/l,0,1)**.8*g.uniform(.15,.5)
    a=np.clip(a,0,.62)*np.clip(np.minimum(np.arange(200),np.arange(200)[::-1])/18,0,1)[None];B.alpha_composite(Image.fromarray(np.dstack([np.full((260,200),v,'u1') for v in((96,88,76),(120,82,54))[i]]+[(a*255).astype('u1')])),(612+i*204,756))
I.paste(H,(0,0));I.paste(B,(0,1024));I.save(f,quality=84,method=4,exact=True);I.convert('RGB') and I.resize((512,1024)).crop((0,512,512,1024)).save(D+'s2.png');print(I.size)
