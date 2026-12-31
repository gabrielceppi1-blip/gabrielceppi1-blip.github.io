"""images_deco.py : planche art deco peinte par nous (bas-reliefs, allèges, persiennes, horloge, nom, numeros 17 a 24), son relief, le granit sombre du socle -> pret/gt_deco_*.webp, gt_granit_*.webp, donnees/deco_gt.py"""
import numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/';O=D+'pret/';rg=np.random.default_rng(29)
FS='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf';FR='/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf'
def doux(h,w,s): z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(h,w)))*np.exp(-((np.fft.fftfreq(h)[:,None]**2+np.fft.fftfreq(w)[None]**2)*(s*s*20)))).real;return z/z.std()
def sort(a,f,q=88): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
W=2048;COL=np.zeros((W,W,3),'f4');HT=np.zeros((W,W),'f4');CEL={}
def pose(n,x,y,w,h,fn,fond,haut,K=1.):
    """fn draws the height (0..255) in L, 3x bigger; the colour goes from fond (low) to haut (high), shaded by the light from the top left"""
    im=Image.new('L',(w*3,h*3),70);fn(ImageDraw.Draw(im),w*3,h*3,im);z=np.asarray(im.resize((w,h),Image.LANCZOS).filter(ImageFilter.GaussianBlur(.8)),'f4')/255
    gy,gx=np.gradient(z);om=np.asarray(Image.fromarray((z*255).astype('u1')).filter(ImageFilter.GaussianBlur(7)),'f4')/255
    s=1+np.clip((-gx*1.0-gy*1.5)*2.4*K,-.5,.55);occ=1-np.clip((om-z)*1.5,0,.5);t=np.clip((z-.2)/.6,0,1)[...,None];c=np.array(fond,'f4')*(1-t)+np.array(haut,'f4')*t
    c=c*(s*occ)[...,None]*(1+.05*doux(h,w,9)+.035*doux(h,w,2.2))[...,None];cou=np.clip(doux(h,w,14)*.5+np.linspace(-.6,.8,h)[:,None],0,1)[...,None]*.16;COL[y:y+h,x:x+w]=c*(1-cou);HT[y:y+h,x:x+w]=z;CEL[n]=(x,y,w,h)
BRS,ORS=(44,60,52),(150,118,66)
BRZ,OR_,PIF,PIH,NOI,CRE=(46,66,56),(196,146,62),(150,136,108),(226,212,178),(30,34,33),(240,228,196)
def cad(d,w,h,e=14,v=150,k=2):
    for i in range(k): m=i*2.2*e;d.rectangle((m,m,w-1-m,h-1-m),outline=v+30*i,width=e)
def allege(d,w,h,im):
    cad(d,w,h,16,140,1);cx=w/2
    for i in range(7,0,-1): r=i*w*.066;d.pieslice((cx-r*1.3,h*.86-r*1.55,cx+r*1.3,h*.86+r*1.55),180,360,fill=235 if i%2 else 95)
    for s in(-1,1):
        for i in range(4): x=cx+s*w*(.30+.045*i);d.line((x,h*.13+i*h*.09,x,h*.86),fill=205,width=16)
    d.rectangle((w*.08,h*.86,w*.92,h*.91),fill=230)
def allege2(d,w,h,im):
    cad(d,w,h,16,140,1)
    for i in range(5):
        y=h*(.16+.15*i);d.line([(w*.1,y+h*.13),(w*.3,y),(w*.5,y+h*.13),(w*.7,y),(w*.9,y+h*.13)],fill=230 if i%2==0 else 150,width=22,joint='curve')
def persienne(d,w,h,im):
    d.rectangle((0,0,w,h),fill=30)
    for i in range(12):
        y=h*(i+.12)/12
        for k in range(int(h/12*.62)): d.line((w*.05,y+k,w*.95,y+k),fill=int(235-150*k/(h/12*.62)))
    cad(d,w,h,20,200,1);d.rectangle((w/2-12,0,w/2+12,h),fill=210)
def frise(d,w,h,im):
    d.rectangle((0,0,w,h*.12),fill=225);d.rectangle((0,h*.88,w,h),fill=225);n=8
    for i in range(n):
        x=w*(i+.5)/n;a=w/n/2
        for k,v in((1.,235),(.72,95),(.46,235),(.2,95)): d.polygon([(x-a*k,h*.84),(x,h*(.84-.66*k)),(x+a*k,h*.84)],fill=v)
def soleil(d,w,h,im):
    cad(d,w,h,14,170,2);cx,cy=w/2,h*.93;n=25
    for i in range(n):
        a=math.pi*(i+.5)/n;da=math.pi/n*.36;r=h*(.86 if i%2==0 else .68);d.polygon([(cx+math.cos(a-da*.35)*h*.2,cy-math.sin(a-da*.35)*h*.2),(cx+math.cos(a-da)*r,cy-math.sin(a-da)*r),(cx+math.cos(a+da)*r,cy-math.sin(a+da)*r),(cx+math.cos(a+da*.35)*h*.2,cy-math.sin(a+da*.35)*h*.2)],fill=235 if i%2==0 else 175)
    for k,v in((.27,110),(.23,240),(.15,130),(.1,250)): d.pieslice((cx-h*k,cy-h*k,cx+h*k,cy+h*k),180,360,fill=v)
def aile(d,w,h,im):
    """a tall panel: a tower and its rays between two wings"""
    cad(d,w,h,16,150,2);cx=w/2
    for i in range(6):
        for s in(-1,1): d.polygon([(cx+s*w*.05,h*(.30+.07*i)),(cx+s*w*(.40-.035*i),h*(.13+.09*i)),(cx+s*w*(.40-.035*i),h*(.17+.09*i)),(cx+s*w*.05,h*(.345+.07*i))],fill=225-12*i)
    for k,(a,b,c) in enumerate(((.17,.86,.62),(.125,.62,.42),(.085,.42,.27),(.04,.27,.12))): d.rectangle((cx-w*a,h*c,cx+w*a,h*b),fill=170+20*k);[d.line((cx+w*a*u,h*c+8,cx+w*a*u,h*b),fill=110,width=8) for u in(-.5,0,.5)]
    d.rectangle((w*.12,h*.87,w*.88,h*.9),fill=230)
def ble(d,w,h,im):
    """a tall panel: ears of wheat and waves"""
    cad(d,w,h,16,150,2)
    for x in(.3,.5,.7):
        t=.13 if x==.5 else .22;d.line((w*x,h*.7,w*x,h*t),fill=200,width=12)
        for i in range(8):
            for s in(-1,1): y=h*(t+.045*i);d.ellipse((w*x+s*w*.045-w*.036,y-h*.024,w*x+s*w*.045+w*.036,y+h*.024),fill=235-6*i)
    for i in range(4): y=h*(.74+.045*i);d.line([(w*.12+w*.76*k/40,y+math.sin(k/40*math.pi*6+i)*h*.012) for k in range(41)],fill=215,width=16)
def horloge(d,w,h,im):
    c=w/2;R=w*.49;d.rectangle((0,0,w,h),fill=40)
    for k,v in((1.,235),(.93,60),(.9,205)): d.ellipse((c-R*k,c-R*k,c+R*k,c+R*k),fill=v)
    for i in range(60):
        a=i*math.pi/30;l,e=(.66,34) if i%5==0 else (.82,7);d.line((c+R*l*math.sin(a),c-R*l*math.cos(a),c+R*.87*math.sin(a),c-R*.87*math.cos(a)),fill=45,width=e)
    d.ellipse((c-R*.5,c-R*.5,c+R*.5,c+R*.5),outline=120,width=7)
    for a,l,e in((304,.5,40),(60,.78,26)): a=math.radians(a);d.line((c-R*.14*math.sin(a),c+R*.14*math.cos(a),c+R*l*math.sin(a),c-R*l*math.cos(a)),fill=25,width=e)
    d.ellipse((c-34,c-34,c+34,c+34),fill=25)
def txt(s,fo=FS,my=.62,mx=.86,esp=0,fr=True):
    def f(d,w,h,im):
        fr and cad(d,w,h,14,215,1);z=int(h*1.2)
        while True:
            F=ImageFont.truetype(fo,z);q=d.textbbox((0,0),s,font=F);l=q[2]-q[0]+esp*z*(len(s)-1)
            if l<w*mx and q[3]-q[1]<h*my: break
            z-=4
        x=w/2-l/2
        if esp:
            for ch in s: d.text((x,h/2-(q[1]+q[3])/2),ch,font=F,fill=245);x+=d.textlength(ch,font=F)+esp*z
        else: d.text((w/2-(q[0]+q[2])/2,h/2-(q[1]+q[3])/2),s,font=F,fill=245)
    return f
pose('allege',0,0,384,320,allege,BRS,ORS);pose('allege2',384,0,384,320,allege2,BRS,ORS);pose('persienne',768,0,384,320,persienne,(20,24,23),(92,98,92));pose('soleil',1152,0,896,448,soleil,BRZ,OR_)
pose('frise',0,448,2048,128,frise,(52,72,60),(204,156,74));pose('aile',0,576,384,768,aile,PIF,PIH);pose('ble',384,576,384,768,ble,PIF,PIH);pose('horloge',768,576,768,768,horloge,(44,40,34),(250,236,198),.6)
pose('ainee2',0,1344,1280,224,txt("L’AÎNÉE",FS,.6,.9,.16),(26,32,30),(214,164,82));pose('taxi',1536,576,512,192,txt('TAXIS',FS,.62,.8,.1),(24,28,30),(236,196,70));pose('parc',1536,768,512,192,txt('P  PARKING',FS,.55,.86),(28,64,116),(240,240,236));pose('cadette2',0,1568,1536,224,txt('LA CADETTE',FS,.6,.92,.16,False),(22,30,36),(232,238,240))
CO=((38,74,56),(150,62,44),(44,66,92),(176,122,56))
for i in range(17,25): pose('n%d'%i,(i-17)*256,1792,256,256,txt(str(i),FS,.56,.7),CO[i%4],CRE,.25)
sort(COL,'gt_deco_col.webp')
gy,gx=np.gradient(np.asarray(Image.fromarray((HT*255).astype('u1')).filter(ImageFilter.GaussianBlur(1.2)),'f4')/255);n=np.dstack([-gx*4,gy*4,np.ones_like(gx)]);n/=np.linalg.norm(n,axis=2,keepdims=True);sort((n*.5+.5)*255,'gt_deco_nor.webp')
# granit sombre poli : dalles de 1,2 x 0,6 m sur un carre de 2,4 m
t=1024;yy,xx=np.mgrid[0:t,0:t]/t;ra=np.floor(yy*4);px=(xx*2+.5*(ra%2))%2;fx=np.minimum(px%1,1-px%1)*1.2;fy=np.minimum((yy*4)%1,1-(yy*4)%1)*.6;j=np.minimum(fx,fy);v=rg.uniform(-.13,.13,(4,2))[ra.astype(int),np.floor(px).astype(int)%2]
c=np.array((66,72,69),'f4')*(1+v+.10*doux(t,t,16)+.09*doux(t,t,3)+.10*doux(t,t,.9))[...,None];c+=(doux(t,t,1.3)>2.1)[...,None]*np.array((50,46,38));c*=(1-.62*np.exp(-(j/.006)**2))[...,None];c+=np.exp(-((j-.013)/.006)**2)[...,None]*16;sort(c,'gt_granit_col.webp')
z=-np.exp(-(j/.008)**2)*1.;gx,gy=(np.roll(z,-1,1)-np.roll(z,1,1)),(np.roll(z,-1,0)-np.roll(z,1,0));n=np.dstack([-gx*1.4,gy*1.4,np.ones_like(gx)]);n/=np.linalg.norm(n,axis=2,keepdims=True);sort((n*.5+.5)*255,'gt_granit_nor.webp')
open(D+'donnees/deco_gt.py','w').write('CE2=%r\n'%CEL);Image.open(O+'gt_deco_col.webp').resize((900,900)).save(D+'essai/deco.jpg',quality=85)
