"""images_dt.py : mod/*_img.npz -> pret/dt_<nom>_col|arm.webp ; planche a trous dt_trou_col.webp (lierre, feuilles mortes, herbe, marelle, fleurs), dessinee ici."""
import numpy as np,os,math,random
from PIL import Image,ImageDraw,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/details/'
for f in sorted(os.listdir(D+'mod')):
    if not f.endswith('_img.npz'): continue
    n=f[:-8];z=np.load(D+'mod/'+f);c=z['co'].astype(float);m=c.mean()
    if m<62: c=255*(c/255)**.8                     # too dark in the shade otherwise
    I=Image.fromarray(c.clip(0,255).astype('u1'));I.save(D+'pret/dt_%s_col.webp'%n,quality=80);a=Image.fromarray(z['ar']);a.resize((max(64,a.size[0]//2),)*2,Image.LANCZOS).save(D+'pret/dt_%s_arm.webp'%n,quality=74)
R=random.Random(4);A=1024;K=2;im=Image.new('RGBA',(A*K,A*K),(70,84,44,0));d=ImageDraw.Draw(im)
def feuille(x,y,r,a,c,w=.42,lob=False):
    P=[]
    for t in np.linspace(0,1,9): P.append((t,math.sin(math.pi*t)**.8*w*(1.25 if lob and .2<t<.45 else 1)))
    P=P+[(t,-h) for t,h in P[::-1]];q=[(x+r*(math.cos(a)*(t-.5)-math.sin(a)*h),y+r*(math.sin(a)*(t-.5)+math.cos(a)*h)) for t,h in P];d.polygon(q,fill=c+(255,));e=tuple(max(0,int(v*.72)) for v in c);d.line([(x-r*.45*math.cos(a),y-r*.45*math.sin(a)),(x+r*.45*math.cos(a),y+r*.45*math.sin(a))],fill=e+(255,),width=max(1,int(r*.06)))
def teinte(c,v): k=1+R.uniform(-v,v);return tuple(int(max(0,min(255,q*k))) for q in c)
# lierre : 0..512 x 0..640 (le bas du mur en bas) : des tiges qui montent, des feuilles serrees autour
def lierre(x0,y0,w,h):
    T=[]
    for i in range(15):
        x=x0+w*(.5+R.uniform(-.40,.40));y=y0+h;t=[(x,y)];ht=R.uniform(.45,.97)*(1-.55*abs(x-x0-w/2)/(w/2));a=-math.pi/2
        while t[-1][1]>y0+h*(1-ht) and len(t)<60: a=-math.pi/2+R.uniform(-.75,.75);x+=math.cos(a)*22*K/2;y+=math.sin(a)*22*K/2;x=min(max(x,x0+26),x0+w-26);t.append((x,max(y,y0+26)))
        d.line(t,fill=(74,58,40,255),width=5);T+=t
    for lay,c in((0,(38,58,26)),(1,(58,86,36)),(2,(84,118,48))):
        for x,y in T:
            for _ in range(5 if lay<2 else 3):
                g=R.uniform(.5,1.);X=min(max(x+R.gauss(0,24),x0+20),x0+w-20);Y=min(max(y+R.gauss(0,22),y0+20),y0+h-14);feuille(X,Y,26*g+8,R.uniform(0,6.28),teinte(c,.18),.46,True)
lierre(0,0,512*K,640*K)
# feuilles mortes : 512..1024 x 0..512, rondes, denses au milieu
for i in range(330):
    r=abs(R.gauss(0,.36));t=R.uniform(0,6.28)
    if r>.94: continue
    feuille((768+r*250*math.cos(t))*K,(256+r*250*math.sin(t))*K,R.uniform(20,34)*K/1.4,R.uniform(0,6.28),teinte(R.choice([(150,96,38),(126,74,30),(168,122,52),(104,92,40),(92,58,30)]),.2),.34)
# herbe au pied d'un mur : 0..1024 x 640..800
for i in range(520):
    x=R.uniform(14,1010)*K;h=R.uniform(.25,1.)**1.3*150*K*(.55+.45*math.sin(x/A/K*17+1)**2);w=R.uniform(3,6)*K/1.5;b=R.gauss(0,16)*K;y=800*K;c=teinte(R.choice([(92,118,46),(74,98,38),(118,132,60),(132,126,70)]),.16);d.polygon([(x-w,y),(x+w,y),(x+b*.5+w*.6,y-h*.55),(x+b,y-h),(x+b*.5-w*.6,y-h*.55)],fill=c+(255,))
# jardiniere fleurie : 0..512 x 800..1024
for i in range(420):
    x=R.uniform(18,494)*K;y=R.uniform(850,1010)*K;y+=(1-math.sin(math.pi*x/512/K)**.3)*40*K
    feuille(x,min(y,1012*K),R.uniform(24,40)*K/1.5,R.uniform(0,6.28),teinte(R.choice([(58,88,36),(76,108,44),(46,70,30)]),.18),.4)
for i in range(95):
    x=R.uniform(26,486)*K;y=R.uniform(842,985)*K;c=teinte(R.choice([(196,42,44),(214,70,60),(226,214,206)]),.1);[d.ellipse([x+8*K*math.cos(t)-6*K,y+8*K*math.sin(t)-6*K,x+8*K*math.cos(t)+6*K,y+8*K*math.sin(t)+6*K],fill=c+(255,)) for t in(0,1.26,2.51,3.77,5.03)];d.ellipse([x-4*K,y-4*K,x+4*K,y+4*K],fill=(226,176,60,255))
# marelle a la craie : 512..704 x 512..640 non : bande 520..1016 x 516..636, couchee
from PIL import ImageFont
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',26*K);cr=(232,228,214,255);X=522*K;c=38*K;y=576*K;L=4*K;n=1
for sorte in(1,1,2,1,2,1,2,1):
    for j in range(sorte):
        Y=y+(j-sorte/2)*c;d.rectangle([X,Y,X+c,Y+c],outline=cr,width=L);t=Image.new('RGBA',(c,c),(0,0,0,0));ImageDraw.Draw(t).text((c/2,c/2),str(n),font=F,fill=cr,anchor='mm');im.alpha_composite(t.rotate(-90),(int(X),int(Y)));n+=1
    X+=c
d.pieslice([X-c,y-c,X+c,y+c],-90,90,outline=cr,width=L)
im=im.resize((A,A),Image.LANCZOS);a=np.asarray(im).astype(float);al=a[...,3]
# worn chalk, and a colour that goes on under the holes so that no dark line shows at the edges
rg=np.random.default_rng(3);no=np.asarray(Image.fromarray((rg.random((256,256))*255).astype('u1')).resize((A,A),Image.BICUBIC)).astype(float);al[512:640,512:]*=np.where(no[512:640,512:]>74,1,.25)
rgb=a[...,:3].copy();m=al>100
for _ in range(10):
    q=np.zeros_like(rgb);s=np.zeros(m.shape)
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)): w=np.roll(m,(dy,dx),(0,1));q+=np.roll(rgb*m[...,None],(dy,dx),(0,1));s+=w
    n_=(~m)&(s>0);rgb[n_]=q[n_]/s[n_][:,None];m=m|n_
Image.fromarray(np.dstack([rgb,al]).clip(0,255).astype('u1'),'RGBA').save(D+'pret/dt_trou_col.webp',quality=82,alpha_quality=85,exact=True);print('images',round(sum(os.path.getsize(D+'pret/'+f) for f in os.listdir(D+'pret') if f.endswith('.webp'))/1e6,2),'Mo')
