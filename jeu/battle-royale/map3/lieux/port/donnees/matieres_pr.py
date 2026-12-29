"""matieres_pr.py : images de PORT-ROUILLE, tirees des matieres du temoin et du chantier (rien de telecharge). -> pret/pr_*.webp"""
import numpy as np,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';P=S+'final/pret3/';O=S+'port/pret/'
lit=lambda n,t:np.asarray(Image.open(P+n+'.webp').convert('RGB').resize((t,t),Image.LANCZOS),'f4')
def ecrit(n,a,q=82): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+n+'.webp',quality=q,method=4)
def br(t,l,g): b=nd.gaussian_filter(np.random.default_rng(g).standard_normal((t,t)),l,mode='wrap');return b/b.std()
s01=lambda t:np.clip(t,0,1)**2*(3-2*np.clip(t,0,1))
a=lit('tf_bleu_col',768);r=s01((a[...,0]-a[...,2]+8)/34.);lum=a.mean(2);L=lum/np.median(lum[r<.2]);ro=lit('tf_orange_col',768);yy=np.arange(768)[:,None]/768
RO=np.stack([118+34*br(768,7,3),70+20*br(768,7,3),44+12*br(768,5,4)],2)
# deux images par grande couleur, tailles differentes (voir lib_pr), rouille rare et jamais au meme endroit : k = quantite, u = part des rayures de la tole d'origine
def peint(n,c,g,k,u,T=1024,fl=1):
    q=lambda x:np.asarray(Image.fromarray((np.clip(x,0,2)*127).astype('u1')).resize((T,T),Image.LANCZOS),'f4')/127
    Lq=q(np.roll(L[:,::fl],(g*91,g*37),(0,1)));rq=q(np.roll(r[:,::fl],(g*53,g*37),(0,1)))*u;zone=s01((br(T,70,g+7)+.25)/1.1);e=s01((br(T,8,g)+.5*br(T,1.8,g+1)+.9*zone-2.75/k)/.3);co=nd.gaussian_filter(e,(34,1.5),mode='wrap');co=np.roll(co,22,0);ro_=np.maximum(e,rq*zone)
    v=np.array(c)*(np.clip(Lq,.80,1.14)*(1+.05*br(T,60,g+2))*(1+.006*br(T,(2,40),g+3)))[...,None];R_=np.stack([124+32*br(T,7,g+4),72+18*br(T,7,g+4),42+11*br(T,5,g+5)],2);k_=np.clip(co*2.4,0,.75)[...,None]
    v=v*(1-.6*k_)+R_*.6*k_;v=v*(1-ro_[...,None])+R_*ro_[...,None];ecrit('pr_%s_col'%n,v,80)
for q in(('rouge',(186,54,42),11,.95,.6),('turq',(38,142,150),12,1.0,.55),('turq2',(58,160,164),32,.8,.35,1024,-1),('blanc',(232,229,218),13,.95,.55),('blanc2',(222,222,214),33,1.15,.4,768,-1),('jaune',(240,178,44),14,.9,.5,768),('orange',(226,104,36),34,.95,.45,1024,-1),('marine',(58,102,142),16,.9,.5,768,-1)): peint(*q)
# ponts : tole larmee, cordons de soudure, peinture usee ou l'on marche, rouille en petites plaques nettes (rien d'etire)
def pont(n,c,g,T=1024,m=26):
    y,x=np.mgrid[0:T,0:T];w=T/round(T/m);a,b=x/w,y/w;i,j=np.floor(a),np.floor(b);fx,fy=a-i-.5,b-j-.5;s=np.where((i+j)%2==0,1,-1);p,q=(fx+s*fy)*.707,(fx*-s+fy)*.707;la=s01((.36-np.abs(p))/.06)*s01((.10-np.abs(q))/.05)
    so=np.minimum(np.minimum(x%512,512-x%512)/3.,np.minimum(y%341.34,341.34-y%341.34)/3.);so=1-s01(so-.4);us=s01((br(T,40,g)+.4*br(T,6,g+1)-.5)/1.2);ec=s01((br(T,5,g+2)+.5*br(T,1.2,g+3)+.5*us-2.1)/.25)
    v=np.array(c)*(1+.05*br(T,55,g+4)+.035*br(T,1.1,g+5))[...,None];v=v*(1-.22*us)[...,None]+np.array([188,184,172])*.22*us[...,None];v=v*(1+.20*la-.05*np.roll(la,(3,2),(0,1)))[...,None];v=v*(1-.28*so)[...,None];R_=np.stack([122+30*br(T,4,g+6),74+18*br(T,4,g+6),46+10*br(T,4,g+7)],2);v=v*(1-ec[...,None])+R_*ec[...,None];ecrit('pr_%s_col'%n,v,80)
pont('pont',(176,98,74),15);pont('vert',(84,140,112),35)
# beton du quai : mouille, joints, algues au bord
b=lit('bf_banche_col',1024)*np.array([.90,.93,.95]);m=s01((br(1024,46,21)+.45*br(1024,10,22)-.2)/1.9);f=np.abs(br(1024,16,23))<.018;b=b*(1+.05*br(1024,60,24))[...,None];b=b*(1-.15*m)[...,None];b[f]*=.62
for i in(0,512):
    for w in(b[i:i+5],b[:,i:i+5]): w*=.62
t=s01((br(1024,24,25)-1.1)/1.5)[...,None];b=b*(1-.3*t)+np.array([156,124,92])*.3*t;ecrit('pr_quai_col',b,80)
arm=np.zeros((512,512,3));mm=np.asarray(Image.fromarray((m*255).astype('u1')).resize((512,512)),'f4')/255;arm[...,0]=240;arm[...,1]=225-125*mm;ecrit('pr_quai_arm',arm,78)
b=lit('bf_banche_col',512)*np.array([.80,.86,.78]);al=s01((yy[::1][:512]*0+np.linspace(-.25,1.25,512)[:,None]+.16*br(512,9,31)-.35)/.4)[...,None];b=b*(1-al)+np.array([74,96,62])*(1+.18*br(512,3,32))[...,None]*al;ecrit('pr_algue_col',b,80)
# filet : mailles nouees, dessin a nous
def filet(c,g):
    t=512;x,y=np.meshgrid(np.arange(t),np.arange(t));w=6*np.sin(2*np.pi*(y/t*2))+5*br(t,40,g);u=(x+w+y)/32.;v=(x+w-y)/32.;d=np.minimum(np.abs(u-np.round(u)),np.abs(v-np.round(v)));k=s01((.17-d)/.09);no=s01((.26-np.hypot(u-np.round(u),v-np.round(v)))/.1);q=np.maximum(k*.85,no);q2=np.roll(np.maximum(k*.6,0),(9,17),(0,1))
    return np.array(c)*(.30+.36*q2+.62*q)[...,None]*(1+.1*br(t,18,g+1))[...,None]
ecrit('pr_filet_col',filet((66,158,142),41),84)
# ecritures
I=Image.new('RGBA',(1024,1024),(0,0,0,0));d=ImageDraw.Draw(I);F='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
import glob
_o=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if any(k in f for k in('Oswald','Anton','LiberationSansNarrow-Bold'))];F=(sorted(_o)+[F])[0]
def ens(x,y,w,h,t,fond=None,enc=(245,243,235),bord=None,k=.62):
    if fond: d.rectangle((x+2,y+2,x+w-3,y+h-3),fill=fond+(255,));bord and d.rectangle((x+9,y+9,x+w-10,y+h-10),outline=bord+(255,),width=4)
    s=int(h*k);f=ImageFont.truetype(F,s);T=t.split('\n')
    while max(d.textlength(q,font=f) for q in T)>w*.9 or s*len(T)*1.12>h*.92: s-=2;f=ImageFont.truetype(F,s)
    for i,q in enumerate(T): d.text((x+w/2,y+h/2+(i-(len(T)-1)/2)*s*1.12),q,font=f,fill=enc+(255,),anchor='mm')
R,B_,C,V=(158,52,40),(34,86,120),(238,230,206),(40,104,92)
ens(0,0,1024,128,'HALVARD',k=.9);ens(0,128,1024,128,'PORT-ROUILLE',R,C,C);ens(0,256,512,128,'LA CRIÉE',B_,C,C);ens(512,256,512,128,'CAPITAINERIE',(238,232,216),(30,62,92),(30,62,92));ens(0,384,512,128,'HANGAR 4',(224,166,50),(34,34,36));ens(512,384,512,128,'DOUANE',V,C,C);ens(0,512,512,128,'FILETS & CORDAGES',C,R,R);ens(512,512,512,128,'CALE SÈCHE',R,C)
for i in range(8): ens(0,640+i*32,64,32,str(9-i),k=.92)
ens(128,640,256,128,'DÉFENSE\nDE MOUILLER',C,R,R);ens(384,640,256,128,'GLACE',(216,232,236),B_,B_);d.rectangle((642,642,893,893),fill=(38,46,44,255),outline=(150,104,62,255),width=8)
for i,(q,p) in enumerate((('BAR','18'),('SOLE','24'),('MERLU','11'),('CRABE','9'),('HOMARD','32'))): f=ImageFont.truetype(F,34);d.text((662,664+i*44),q,font=f,fill=(236,236,226,255));d.text((874,664+i*44),p,font=f,fill=(238,206,120,255),anchor='ra')
for i,q in enumerate(('MOUETTE','VENT D’EST','LA GODILLE')): ens(128,768+i*64,512,64,q,k=.8)
for i in range(4): ens(896,640+i*64,128,64,('Q1','Q2','Q3','Q4')[i],(224,166,50),(34,34,36))
ens(640,896,384,64,'ATTENTION AU TRAIN DE GRUE',(224,166,50),(34,34,36));ens(0,960,256,64,'SR 214',k=.85);ens(256,960,256,64,'SR 087',k=.85)
for i in range(16): d.polygon([(512+i*32,960),(528+i*32,960),(512+i*32,1022),(496+i*32,1022)],fill=(238,206,120,255))
A=np.asarray(I,'f4').copy();n=br(1024,3,51)+.8*br(1024,14,52);A[...,:3]*=(.95+.045*br(1024,5,53))[...,None];A[...,3]*=1-s01((n-1.75)/.5)*.8;Image.fromarray(np.clip(A,0,255).astype('u1')).save(O+'pr_signes_col.webp',quality=84,method=4,exact=True)
import os;print(F,{f:os.path.getsize(O+f)//1000 for f in sorted(os.listdir(O))})
