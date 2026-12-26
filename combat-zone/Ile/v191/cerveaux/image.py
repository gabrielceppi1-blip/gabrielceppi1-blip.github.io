# The map with the dots of the bots, before and after. python3 image.py <log avant> <cle> <log apres> <cle> <seconds> [seconds2]
import sys,math
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,'.')
from classe import film,st
A,ka,B,kb=sys.argv[1:5]; T=[int(x) for x in sys.argv[5:]]
def F(n,s):
    try: return ImageFont.truetype('vues/pol/'+n+'.ttf',s)
    except Exception: return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',int(s*.8))
W=900; M=34; H0=150; carte=Image.open('f/carte_2.webp').convert('RGB').resize((W,W),Image.LANCZOS)
carte=Image.blend(carte,Image.new('RGB',carte.size,(18,22,25)),.28)
im=Image.new('RGB',(2*W+3*M,H0+len(T)*(W+104)+10),(15,18,20)); d=ImageDraw.Draw(im)
fa,fb=film(A)[ka],film(B)[kb]
d.text((M,26),'OÙ SONT LES 59 AUTRES JOUEURS',font=F('police_condensee_700',58),fill=(238,241,240))
d.rectangle((M,104,M+90,112),fill=(255,182,41)); d.text((M+112,94),'Un point = un joueur. Les deux parties ont été jouées par la machine.',font=F('police_texte_500',24),fill=(175,184,186))
for r,t in enumerate(T):
    y0=H0+r*(W+104)
    for c,(f,nom,col) in enumerate(((fa,'AVANT (1.9)',(255,92,70)),(fb,'MAINTENANT (1.9.1)',(255,190,50)))):
        x0=M+c*(W+M); V=f['vus'][f['TT'].index(t)]; Z=[g for g in V]
        lay=carte.resize((W*2,W*2),Image.LANCZOS); q=ImageDraw.Draw(lay,'RGBA'); u=lambda p:(p+448.5)*W*2/897
        for x,z in V:
            n=sum(1 for b in V if math.hypot(b[0]-x,b[1]-z)<40)
            if n>5: q.ellipse((u(x)-90,u(z)-90,u(x)+90,u(z)+90),fill=(255,60,40,16))
        for x,z in V:
            X,Y=u(x),u(z); q.ellipse((X-15,Y-15,X+15,Y+15),fill=(10,12,14,255)); q.ellipse((X-11,Y-11,X+11,Y+11),fill=col+(255,))
        im.paste(lay.resize((W,W),Image.LANCZOS),(x0,y0+48)); d.rectangle((x0,y0+48,x0+W-1,y0+48+W-1),outline=(90,98,102))
        k,g,s=st(V); quand='à l’atterrissage' if t==0 else f'{t} s après l’atterrissage' if t<120 else f'{t//60} min{" "+str(t%60) if t%60 else ""} après l’atterrissage'
        d.text((x0,y0),nom,font=F('police_condensee_700',38),fill=col); d.text((x0+W,y0+10),quand,font=F('police_texte_500',25),fill=(190,198,200),anchor='ra')
        d.text((x0+2,y0+48+W+9),f'{k[0]} en ville ou village, {k[1]} dans un hameau, {k[2]} dans des maisons perdues. {s} vraiment seuls.',font=F('police_texte_500',23),fill=(225,230,230))
im.save('vues/repartition.jpg',quality=88); print(im.size)
