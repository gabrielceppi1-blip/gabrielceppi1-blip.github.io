"""mat_cm2.py : matieres du 29 dec. (photos CC0 Poly Haven + sol_trottoir du jeu) : pierre de taille, dalle claire, tuile, enseignes -> pret/cm_*.webp ; planche ../essai/mat2.jpg"""
import numpy as np,os,shutil
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/place_cm/';O=D+'pret/';S='/tmp/claude-0/s/676820219990/scratchpad/'
L=lambda f:np.asarray(Image.open(f).convert('RGB'),np.float32)/255
G=np.array([.3,.59,.11],np.float32)
def plat(c,s=170,f=.8): m=np.stack([nd.gaussian_filter(c[...,i],s,mode='wrap') for i in range(3)],-1);return np.clip(c*(1-f+f*m.mean((0,1))/np.maximum(m,.02)),0,1)
def sauve(c,n,q,t=None):
    im=Image.fromarray((np.clip(c,0,1)*255+.5).astype('u1'));im=im.resize((t,t),Image.LANCZOS) if t else im;im.save(O+n,quality=q,method=5);print(n,im.size,os.path.getsize(O+n)//1024,'Ko',(c.reshape(-1,3).mean(0)*255).round())
def teinte(c,base,sat=.5,k=1.):
    """keeps the marks of every stone, gives the mean colour"""
    r=c/c.mean((0,1));g=(r@G)[...,None];return np.array(base,np.float32)*np.maximum(g+(r-g)*sat,.02)**k
c=plat(L(D+'photos/sandstone_blocks_05_col.jpg'));sauve(teinte(c,(.60,.545,.455),.55,.9),'cm_taille_col.webp',74)
n=L(D+'photos/sandstone_blocks_05_nor.jpg');n=n-n.mean((0,1))+np.array([.5,.5,.93],np.float32);sauve(n,'cm_taille_nor.webp',80,1024)
c=plat(L(S+'plus26/sol_trottoir_col.webp'));sauve(teinte(c,(.735,.67,.58),.35,.6),'cm_dalle_col.webp',74);sauve(teinte(c,(.47,.40,.325),.45,.7),'cm_dalle2_col.webp',72,1024)
sauve(L(S+'plus26/sol_trottoir_nor.webp'),'cm_dalle_nor.webp',80,1024)
sauve(teinte(L(S+'equipes/fort/pret/fs_tuile_col.webp'),(.415,.275,.205),.42,.85),'cm_tuile_col.webp',80)
for k in('nor','arm'): shutil.copyfile(S+'equipes/fort/pret/fs_tuile_%s.webp'%k,O+'cm_tuile_%s.webp'%k)
# rugosite : claire partout, un peu plus lisse sur le dessus des pierres
for a,b in(('taille',.9),('dalle',.8)):
    g=(L(O+'cm_%s_col.webp'%a)@G);g=np.asarray(Image.fromarray((g*255).astype('u1')).resize((512,512)),np.float32)/255;Image.fromarray((np.dstack([np.clip(g/g.mean()*.95,.5,1),np.clip(b+(g.mean()-g)*.5,.55,1),g*0,np.clip(g/g.mean()*.8,.3,1)])*255).astype('u1'),'RGBA').save(O+'cm_%s_arm.webp'%a,quality=78,method=5)
# 16 enseignes, meme rangement que im_signes : 2 colonnes, 8 rangs, 1024 x 160 dans une case de 1024 x 256
P=S+'equipes/batir/polices/';CR,OR,SO=(240,228,200),(222,178,92),(44,36,30);K=2
E=[('LIBRAIRIE DES MARCHES','YesevaOne-Regular',CR),('BOULANGERIE MARCEAU','AbrilFatface-Regular',CR),('Café de la Place','Pacifico-Regular',OR),('MERCERIE ODETTE','AbrilFatface-Regular',CR),('BAINS DOUCHES','Limelight-Regular',CR),('CRÉDIT DES MARCHES','YesevaOne-Regular',SO),('BIBLIOTHÈQUE','YesevaOne-Regular',SO),('HÔTEL DE VILLE','YesevaOne-Regular',SO),('THÉÂTRE','Limelight-Regular',OR),('BUREAU DE POSTE','YesevaOne-Regular',SO),('FUNICULAIRE','Limelight-Regular',SO),('GARAGE','AlfaSlabOne-Regular',CR),('PENSION BELLEVUE','YesevaOne-Regular',CR),('LUTHIER','YesevaOne-Regular',CR),('MARCHÉ AUX FLEURS','AbrilFatface-Regular',CR),('GUICHETS','YesevaOne-Regular',CR)]
A=Image.new('RGBA',(2048*K,2048*K),(0,0,0,0));d=ImageDraw.Draw(A)
for i,(t,f,co) in enumerate(E):
    x,y,s=i%2*1024*K,i//2*256*K,140*K
    while True:
        q=ImageFont.truetype(P+f+'.ttf',s);b=q.getbbox(t)
        if b[2]-b[0]<980*K and b[3]-b[1]<124*K: break
        s-=2
    d.text((x+512*K-(b[0]+b[2])/2,y+80*K-(b[1]+b[3])/2),t,font=q,fill=(*co,255))
a=np.asarray(A.resize((2048,2048),Image.LANCZOS)).astype(float);a[...,:3]=np.where(a[...,3:]>0,a[...,:3],np.array([110,98,80]));Image.fromarray(np.clip(a,0,255).astype('u1'),'RGBA').save(O+'cm_ens_col.webp',quality=88,method=5);print('ens',os.path.getsize(O+'cm_ens_col.webp')//1024)
T=Image.new('RGB',(1500,900),(255,255,255))      # 3 m de chaque matiere, meme echelle
for i,(f,m) in enumerate(((O+'cm_taille_col.webp',4.),(O+'cm_dalle_col.webp',2.),(O+'cm_dalle2_col.webp',2.),(O+'cm_tuile_col.webp',2.),(S+'equipes/batir/pret/im_blanc_col.webp',2.),(S+'equipes/batir/pret/im_chamois_col.webp',2.),(D+'photos/castle_wall_slates_col.jpg',2.),(D+'photos/plastered_wall_05_col.jpg',3.),)):
    im=Image.open(f).convert('RGB');k=max(1,int(m/2*365));im=im.resize((k,k));t=Image.new('RGB',(365,440))
    [t.paste(im,(x,y)) for x in range(0,365,k) for y in range(0,440,k)];T.paste(t,(i%4*375,i//4*450))
T.save(D+'essai/mat2.jpg',quality=86)
