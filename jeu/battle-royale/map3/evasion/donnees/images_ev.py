"""images_ev.py : matieres des 4 scenes -> pret/ev_*.webp (rouille : qt_rouille, deja dans le jeu ; bois et toile : images du kit)"""
import numpy as np,math,os,glob
from PIL import Image,ImageDraw,ImageFont
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';O=S+'evasion/pret/';rg=np.random.default_rng(5);t=1024
def f_(n): return sorted(glob.glob(S+'*/pret/'+n))[0]
lis=lambda n,t_=t:np.asarray(Image.open(f_(n)).convert('RGB').resize((t_,t_),Image.LANCZOS),'f4')
def sort(a,n,q=84,s=None):
    i=Image.fromarray(np.clip(a,0,255).astype('u1'));i=i.resize((s,s),Image.LANCZOS) if s else i;i.save(O+n,quality=q,method=5)
def doux(s,sx=None,t_=t): sx=sx or s;z=np.fft.ifft2(np.fft.fft2(rg.normal(0,1,(t_,t_)))*np.exp(-20*((np.fft.fftfreq(t_)[:,None]*s)**2+(np.fft.fftfreq(t_)[None]*sx)**2))).real;return z/z.std()
def relief(h,n,k=2.): dx=(np.roll(h,-1,1)-np.roll(h,1,1))*k;dy=(np.roll(h,-1,0)-np.roll(h,1,0))*k;v=np.stack([-dx,dy,np.ones_like(h)],-1);v/=np.linalg.norm(v,axis=-1,keepdims=True);sort(v*127.5+127.5,n,82,512)
def arm(r,m,n): a=np.full((t,t,3),255.,'f4');a[...,1]=r*255;a[...,2]=m*255;sort(a,n,80,256)
R=lis('qt_rouille_col.webp');lum=R.mean(-1);R=R*(118/lum.mean());yy,xx=np.mgrid[0:t,0:t]/t
# coque : toles soudees de 2 m x 1 m (4 m par image), rivets, peinture qui s ecaille, coulures de rouille
jx=np.minimum((xx*2)%1,1-(xx*2)%1)*2.;deca=(np.floor(yy*4)%2)*.25;jx=np.minimum(((xx+deca)*2)%1,1-((xx+deca)*2)%1)*2;jy=np.minimum((yy*4)%1,1-(yy*4)%1);joint=np.maximum(np.exp(-(jx/.012)**2),np.exp(-(jy/.018)**2))
riv=np.exp(-((((yy*4)%1-.06)/.012)**2+((((xx*40)%1)-.5)/.22)**2))
coul=doux(130,5)*.75+doux(40,3)*.4;ec=doux(9)*.6+doux(3)*.35+doux(45)*.75
def coque(ton,n,seuil,k):
    m=1/(1+np.exp(-(ec+.55*joint+k*np.clip(coul,0,3)-seuil)*7));tache=np.clip(coul*.55+doux(60)*.35,0,1.6)[...,None]*.34
    p=np.array(ton,'f4')*(1+.035*doux(70)+.03*doux(6)+.02*doux(1.5))[...,None]*(1-.33*joint-.12*riv)[...,None];p=p*(1-tache)+np.array((150,88,50),'f4')*tache
    bord=np.clip(m*(1-m)*4,0,1)[...,None];c=p*(1-m[...,None])+R*m[...,None];c=c*(1-.22*bord);sort(c,'ev_%s_col.webp'%n,86);return m
m1=coque((176,48,38),'rouge',1.35,.35);m2=coque((226,218,200),'blanc',1.55,.55)
relief(-.6*joint*3+riv*2.4-m1*1.4+lum/255*.8,'ev_coque_nor.webp',1.6);arm(.55+.35*m2,.05*m2,'ev_coque_arm.webp')
gr=R.mean(-1,keepdims=True);sort((gr*.78+R*.22)*np.array((1.12,.80,.62))*(.9+.1*doux(90).clip(-1.5,1.5))[...,None]*(1-.35*joint-.12*riv)[...,None],'ev_roui_col.webp',84)
# osier : brins croises, 1 m
nb=16;fx,fy=(xx*nb)%1,(yy*nb*2)%1;ix,iy=np.floor(xx*nb),np.floor(yy*nb*2);dessus=((ix+iy)%2)==0;brin=np.sin(fy*np.pi)**.6*(.72+.28*np.where(dessus,np.sin(fx*np.pi),1-np.sin(fx*np.pi)))
ton=(1+rg.uniform(-.13,.13,(nb*2,nb)))[iy.astype(int)%(nb*2),ix.astype(int)%nb];sort(np.array((196,142,84),'f4')*(brin*ton*(1+.05*doux(2,9)))[...,None],'ev_osier_col.webp',85,768);relief(brin*5,'ev_osier_nor.webp',1.5)
# toiles : 4 colonnes (creme, olive, orange, bleu) ; ballon : 3 colonnes (rouge, creme, bleu) coutures horizontales
tr=lis('gu_toile_col.webp').mean(-1);tr=np.clip(tr/tr.mean(),.7,1.25)
def colonnes(T,n,pas,q=85):
    c=np.zeros((t,t,3),'f4');k=np.minimum((xx*len(T)).astype(int),len(T)-1);c[:]=np.array(T,'f4')[k]
    f=(yy*pas)%1;cout=1-.16*np.exp(-(np.minimum(f,1-f)/.015)**2)-.05*np.exp(-(np.minimum(abs(f-.06),1)/.01)**2);return c*(tr**.7*cout*(1+.03*doux(80)+.02*doux(12)))[...,None]
c=colonnes(((222,208,176),(104,112,72),(206,104,44),(62,104,150)),'',2.);sale=np.clip(doux(50)*.5+doux(14)*.3-.5,0,1)[...,None]*.25;sort(c*(1-sale)+np.array((120,104,78))*sale,'ev_toile_col.webp',86)
sort(colonnes(((192,44,38),(238,226,196),(44,92,156)),'',4.),'ev_ballon_col.webp',88);relief(tr*2.5,'ev_toile_nor.webp',1.2);arm(np.full((t,t),.82),np.zeros((t,t)),'ev_toile_arm.webp')
# bardeaux de bois moussus (cabane)
b=lis('bo_tav_col.webp');mo=np.clip(doux(30)*.5+doux(8)*.4-.35,0,1)[...,None]*.6;sort(b*np.array((.86,.84,.8))*(1-mo)+np.array((88,104,50),'f4')*(b.mean(-1,keepdims=True)/b.mean())*mo,'ev_bard_col.webp',85)
# bois grise par le temps : les images du kit, moins jaunes
for n,k,l in(('pl',.42,.86),('bv',.5,.80),('bh',.34,.92),('pou',.45,.78)):
    b=lis('bo_%s_col.webp'%n);g=b.mean(-1,keepdims=True);sort((b*(1-k)+g*np.array((1.06,1.0,.90))*k)*l*(1+.05*doux(70)+.03*doux(14))[...,None],'ev_%s_col.webp'%n,85)
# nom du bateau, trous transparents
im=Image.new('RGBA',(1024,256),(30,44,70,0));d=ImageDraw.Draw(im);F='/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf';fo=ImageFont.truetype(F,150);q=d.textbbox((0,0),'GROS-TEMPS',font=fo);d.text((512-(q[0]+q[2])/2,128-(q[1]+q[3])/2),'GROS-TEMPS',font=fo,fill=(34,48,72,255));a=np.asarray(im).copy();us=np.asarray(Image.fromarray((ec*40+128).clip(0,255).astype('u1')).resize((1024,1024)))[:256];a[us>188]=(150,90,60,0);a[a[...,3]<128,:3]=(120,100,90);Image.fromarray(a).save(O+'ev_nom_col.webp',quality=88,method=5,exact=True)
print({f:os.path.getsize(O+f)//1024 for f in sorted(os.listdir(O)) if f.endswith('webp')})
o=Image.new('RGB',(6*256,512));[o.paste(Image.open(O+'ev_%s_col.webp'%n).convert('RGB').resize((256,256)),(i%6*256,i//6*256)) for i,n in enumerate(('rouge','blanc','roui','osier','toile','ballon','bard'))];o.save(S+'evasion/essai/matieres.jpg')
