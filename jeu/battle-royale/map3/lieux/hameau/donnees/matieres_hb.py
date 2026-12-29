"""matieres_hb.py : bois, pierre, ardoise du hameau, tires des photos CC0 de Poly Haven (prend_bois.py), rechauffes et eclaircis -> pret/hb_*.webp. Les noms ind_im_enduit_* passent par la matiere sans salissure de industrie.js."""
from PIL import Image,ImageFilter,ImageDraw,ImageFont;import numpy as np,sys,subprocess,json,glob,os
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S+'hameau/';O=D+'pret/';H=D+'essai/ph/';W=np.array([.3,.59,.11],'f4')
if not os.path.exists(H+'rough_wood_col.jpg'):
    g=lambda u:subprocess.run(['curl','-s',u],capture_output=True).stdout;d=json.loads(g('https://api.polyhaven.com/files/rough_wood'));[open(H+'rough_wood_%s.jpg'%c,'wb').write(g(d[k]['2k']['jpg']['url'])) for k,c in(('Diffuse','col'),('nor_gl','nor'),('arm','arm')) if k in d]
lis=lambda f,t:np.asarray(Image.open(f).convert('RGB').resize((t,t),3),'f4')
def sort(a,f,q=84): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
def passe(a,ton,k,garde,haut=1.9,bas=.35):
    l=a@W;fl=np.asarray(Image.fromarray(l.astype('u1')).filter(ImageFilter.GaussianBlur(l.shape[0]//7)),'f4');l2=l/(.55*fl+.45*l.mean());r=np.clip(l2/np.median(l2),bas,haut)**k;c=a-l[...,None];c-=c.mean((0,1));return r[...,None]*np.array(ton,'f4')+garde*c
fil=lambda a:'v' if np.abs(np.diff(a@W,axis=1)).mean()>np.abs(np.diff(a@W,axis=0)).mean() else 'h'
# nom : photo, taille en pixels, teinte moyenne, contraste, part de couleur gardee
M=dict(bv=('wood_planks_dirt',1024,(170,120,78),.62,.55),bh=('raw_plank_wall',1024,(188,140,92),.72,.6),br=('brown_planks_08',512,(164,120,82),.70,.6),pl=('wood_planks',768,(160,112,70),.6,.5),pou=('rough_wood',512,(142,98,64),.6,.5),
 pie=('old_stone_wall',1024,(202,186,158),.62,.75),ard=('roof_slates_03',1024,(138,126,113),.8,.4),tav=('roof_slates_02',1024,(152,126,100),.75,.5))
for n,(f,t,ton,k,g) in M.items():
    a=lis(H+f+'_col.jpg',t);s=fil(a);rot=(n=='pou' and s=='h');T=lambda z:np.rot90(z).copy() if rot else z;a=T(a);sort(passe(a,ton,k,g),'hb_%s_col.webp'%n,86);print(n,f,'fil',s,'moyenne',[int(v) for v in np.asarray(Image.open(O+'hb_%s_col.webp'%n),'f4').mean((0,1))],end=' | ')
    if os.path.exists(H+f+'_nor.jpg'):
        q=lis(H+f+'_nor.jpg',t//2)
        if rot: q=np.rot90(q).copy();q=np.stack([255-q[...,1],q[...,0],q[...,2]],-1)
        sort(q,'hb_%s_nor.webp'%n,80)
    if os.path.exists(H+f+'_arm.jpg'): q=T(lis(H+f+'_arm.jpg',t//2));q[...,0]=np.maximum(q[...,0],170);q[...,1]=np.clip(q[...,1]*.6+95,150,250);q[...,2]=0;sort(q,'hb_%s_arm.webp'%n,78)
# geraniums : feuilles vertes, bouquets rouges et roses
rg=np.random.default_rng(3);t=512;im=Image.new('RGB',(t,t),(58,84,38));d=ImageDraw.Draw(im)
def tache(x,y,r,c,n):
    for _ in range(n):
        u,v=x+rg.normal(0,r),y+rg.normal(0,r);e=rg.uniform(4,8);k=rg.uniform(.78,1.2)
        for ox in(-t,0,t):
            for oy in(-t,0,t): d.ellipse((u+ox-e,v+oy-e,u+ox+e,v+oy+e*.8),fill=tuple(int(min(255,z*k)) for z in c))
for _ in range(210): tache(rg.uniform(0,t),rg.uniform(0,t),14,(86,122,52),7)
for i in range(46): tache(rg.uniform(0,t),rg.uniform(0,t),11,((206,34,34),(214,42,38),(222,84,96))[i%3],17)
im.filter(ImageFilter.GaussianBlur(.7)).save(O+'hb_fleurs_col.webp',quality=86)
# enseignes : bois sombre, lettres creme (2048 x 1024, 4 lignes)
im=Image.fromarray(np.tile(np.clip(passe(lis(H+'rough_wood_col.jpg',1024),(104,62,38),.5,.4),0,255).astype('u1').transpose(1,0,2) if fil(lis(H+'rough_wood_col.jpg',512))=='v' else np.clip(passe(lis(H+'rough_wood_col.jpg',1024),(104,62,38),.5,.4),0,255).astype('u1'),(1,2,1)));d=ImageDraw.Draw(im)
F=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if any(k in f for k in('Serif-Bold.','Serif-Bold','SerifBold','Tinos-Bold','Playfair'))] or glob.glob('/usr/share/fonts/**/*.ttf',recursive=True);print('police',F[0])
for i,s in enumerate(('AUBERGE DU COUDE','LE MOULIN','CHAMBRES  ·  REPAS','MDCCLXXXIV')):
    y=i*256;d.rectangle((14,y+14,2033,y+241),outline=(232,206,160),width=7);z=190
    while True:
        fo=ImageFont.truetype(F[0],z);b=d.textbbox((0,0),s,font=fo)
        if b[2]-b[0]<1850: break
        z-=6
    d.text((1024-(b[0]+b[2])/2,y+128-(b[1]+b[3])/2),s,font=fo,fill=(240,218,176))
im.save(O+'hb_signes_col.webp',quality=90);open(D+'donnees/CREDITS_AJOUT.txt','w').write('Poly Haven (CC0) : '+', '.join(sorted({v[0] for v in M.values()}))+'\n')
