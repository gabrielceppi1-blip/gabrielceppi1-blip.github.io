"""images_pr2.py : enseignes du port refaites (bleu nuit et creme) et cadran d'horloge. Se relance sans degat."""
import math,glob
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/port29/';A=Image.open(D+'donnees/avant/pr_signes_col.webp').convert('RGB');k=A.size[0]/1024
CP=dict(criee=(0,256,512,128),capi=(512,256,512,128),h4=(0,384,512,128),douane=(512,384,512,128),filets=(0,512,512,128),cale=(512,512,512,128))
F=[q for q in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if 'Serif' in q and 'Bold' in q and 'Italic' not in q and 'Oblique' not in q] or glob.glob('/usr/share/fonts/**/*Bold*.ttf',recursive=True);F.sort(key=lambda q:('Liberation' not in q,len(q)))
for n,m in dict(criee='HALLE AUX POISSONS',capi='CAPITAINERIE',h4='GRANDS DOCKS',douane='DOUANES',filets='BAR DES MARINS',cale='CALE COUVERTE').items():
    x,y,w,h=[round(v*k) for v in CP[n]];s=3;c=Image.new('RGB',(w*s,h*s),(34,56,82));d=ImageDraw.Draw(c);e=int(h*s*.07);d.rectangle((e,e,w*s-e,h*s-e),outline=(238,229,205),width=e//2);z=int(h*s*.62)
    while True:
        f=ImageFont.truetype(F[0],z);q=d.textbbox((0,0),m,font=f)
        if q[2]-q[0]<w*s-e*7: break
        z-=2
    d.text(((w*s-q[2]+q[0])/2-q[0],(h*s-q[3]+q[1])/2-q[1]),m,font=f,fill=(238,229,205));A.paste(c.resize((w,h),Image.LANCZOS),(x,y))
A.save(D+'pret/pr_signes_col.webp',quality=90)
s=1536;c=Image.new('RGB',(s,s),(240,234,216));d=ImageDraw.Draw(c);m=s/2;P=lambda a,r:(m+r*m*math.sin(a),m-r*m*math.cos(a));K=(28,38,54);d.ellipse((s*.03,s*.03,s*.97,s*.97),outline=K,width=22)
for i in range(60): a=i*math.pi/30;d.line([P(a,.90),P(a,.86 if i%5 else .72)],fill=K,width=9 if i%5 else 34)
for a,l,w in((math.radians(312),.46,44),(math.radians(48),.70,30)): d.line([P(a+math.pi,.12),P(a,l)],fill=K,width=w)
d.ellipse((m-40,m-40,m+40,m+40),fill=K);c.resize((512,512),Image.LANCZOS).save(D+'pret/pr_horloge_col.webp',quality=90);print(F[:1])
