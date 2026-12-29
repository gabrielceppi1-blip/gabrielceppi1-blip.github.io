"""images_rp.py [noms] : mod/<n>_img.npz -> pret/idm_<n>_col|arm|nor.webp, avec retouches (RET : teinte, textes effaces) ; ecrit mats.json"""
import sys,os,json,glob,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/idees/';sys.path.insert(0,D+'donnees')
from table_id import M,VAR
def teinte(I,c,f=1.,garde=None):
    """repeint : la lumiere de l'image est gardee, la couleur devient c ; garde(I) = pixels laisses"""
    I=I.astype(float)/255;l=I@np.array([.3,.59,.11]);m=np.percentile(l,75)+1e-6;N=np.clip(np.array(c)*(l/m)[...,None]**.8,0,1);w=np.ones(l.shape) if garde is None else 1-garde(I).astype(float);w=(w*f)[...,None];return ((I*(1-w)+N*w)*255).clip(0,255).astype('u1')
def boite(I,p,b): # b = parts (x0,x1,y0,y1) d'un morceau p=(x,y,cote) de l'image
    x,y,s=p;return slice(int(y+b[2]*s),max(int(y+b[2]*s)+1,int(np.ceil(y+b[3]*s)))),slice(int(x+b[0]*s),max(int(x+b[0]*s)+1,int(np.ceil(x+b[1]*s))))
def plein(I,p,b,c): z=boite(I,p,b);h=I[z].shape;g=np.random.default_rng(1);I[z]=np.clip(np.array(c)+g.normal(0,2.5,h[:2]+(1,)),0,255);return I
def gomme(I,p,b,ec=16,k=41):
    """les traits clairs ou colores d'une zone (lettres, logos) reprennent la couleur du fond autour"""
    z=boite(I,p,b);R=I[z];J=Image.fromarray(R);F=np.asarray(J.filter(ImageFilter.MedianFilter(k))).astype(int);d=abs(R.astype(int)-F).max(2)>ec;d=np.asarray(Image.fromarray((d*255).astype('u1')).filter(ImageFilter.MaxFilter(5)))>0;g=np.random.default_rng(2);N=F+g.normal(0,5,R.shape[:2])[...,None];I[z]=np.where(d[...,None],N,R).clip(0,255).astype('u1');return I
def r_bac(I,q):
    p=list(q.values())[0]
    for b in((.02,.25,.16,.37),(.5,.8,.16,.37),(.3,.5,.3,.38),(.26,.46,.42,.52),(.3,.52,.55,.65),(.33,.5,.71,.81)): gomme(I,p,b,12)
    x,y,s=p;a=I[boite(I,p,(.33,.485,.655,.74))];I[boite(I,p,(.33,.485,.655,.74))]=np.asarray(Image.fromarray(I[boite(I,p,(.33,.485,.57,.655))]).filter(ImageFilter.MedianFilter(21)).resize((a.shape[1],a.shape[0])));return I
def r_hotdog(I,q):
    x,y,s=q['props'];z=slice(y,y+s),slice(x,x+s);I[z]=np.asarray(Image.fromarray(I[z]).filter(ImageFilter.MedianFilter(75)).filter(ImageFilter.GaussianBlur(4)));return I
def r_police(I,q):
    p=next(v for k,v in q.items() if 'Bodymat' in k)
    for b in((.285,.325,.385,.425),(.285,.325,.865,.905),(.83,.9,.38,.425),(.83,.9,.865,.91)): plein(I,p,b,(10,10,11))
    return I
def r_tri(I,q):
    p=list(q.values())[0]
    for b in((.62,.85,.13,.2),(.66,.75,.42,.63)): gomme(I,p,b,14,31)
    return I
def r_moto(I,q): return plein(I,(0,0,1024),(.75,1,.25,.5),(15,17,21))
def r_caravane(I,q): return plein(I,(0,0,1024),(.5,.625,.875,1),(34,38,52))
def r_pompe(I,q):
    for p in((0,0,256),(256,0,256)): plein(I,p,(.665,.85,.225,.475),(206,196,176));plein(I,p,(.12,.32,.755,.945),(222,212,186));plein(I,p,(.83,.98,.86,1),(150,30,26))
    return I
def r_gonfle(I,q): return plein(I,(0,0,512),(.215,.275,.17,.215),(226,226,220))
def r_igloo(I,q):
    x,y,s=q['Cristal'];z=slice(y,y+s),slice(x,x+s);R=I[z].astype(int);m=np.median(R.reshape(-1,3),0);w=(R.min(2)>120)|((R[...,0]>.85*R[...,1])&(R.sum(2)>300));K=lambda a,n,f:np.asarray(Image.fromarray((a*255).astype('u1')).filter(f(n)))>0
    w=K(K(w,13,ImageFilter.MaxFilter),7,ImageFilter.MinFilter);print('igloo efface',round(float(w.mean()),3));w&=R.max(2)>100;I[z]=np.where(w[...,None],m+np.random.default_rng(1).normal(0,3,(s,s))[...,None],R).clip(0,255).astype('u1');I[z]=teinte(I[z],(.15,.42,.27),.85,lambda A:A.max(2)<.38);return I
def olive(I,q):
    """camions : le vert de dessin anime devient un vert armee"""
    p=next(v for k,v in q.items() if k=='Material');x,y,s=p;z=slice(y,y+s),slice(x,x+s);R=I[z].astype(float)/255;l=R@np.array([.3,.59,.11]);w=np.clip((R[...,1]-np.maximum(R[...,0],R[...,2]))/.12,0,1)[...,None];N=np.clip(l[...,None]*np.array([1.02,1.03,.70]),0,1);I[z]=((R*(1-w)+N*w)*255).clip(0,255).astype('u1');return I
def r_groupe(I,q):
    p=q['Plastic'];gomme(I,p,(.17,.33,.03,.14),16,61);gomme(I,p,(.16,.35,.26,.44),16,81);return I
def r_scooter(I,q):
    p=list(q.values())[0]
    for b in((.72,.84,.26,.42),(.87,1,.75,.87)): z=boite(I,p,b);I[z]=np.asarray(Image.fromarray(I[z]).filter(ImageFilter.MedianFilter(31)))
    return I
RET={'camion_bache':olive,'camion_fret':olive,'camion_citerne':olive,'groupe':r_groupe,'scooter':r_scooter,'bac_vert':r_bac,'bac_gris':r_bac,'bac_bleu':r_bac,'hotdog':r_hotdog,'police':r_police,'tri':r_tri,'moto':r_moto,'caravane':r_caravane,'pompe':r_pompe,'gonfle':r_gonfle,'igloo':r_igloo}
def un(n):
    z=np.load(D+'mod/%s_img.npz'%n);pos=json.load(open(D+'mod/%s.pos.json'%n));t=0
    def sauve(I,s,q): f=D+'pret/idm_%s.webp'%s;Image.fromarray(I).save(f,quality=q,method=6);return os.path.getsize(f)
    co=z['co'];r=RET.get(n)
    if r: co=r(co.copy(),pos)
    t+=sauve(co,n+'_col',82);t+=sauve(z['ar'],n+'_arm',70)
    if z['no'].ndim==3: t+=sauve(z['no'],n+'_nor',78)
    for v,(src,c,g) in VAR.items():
        if src==n: t+=sauve(teinte(co,c,1.,g),v+'_col',82)
    return t
if __name__=='__main__':
    s=0
    for n in(sys.argv[1:] or M):
        if os.path.exists(D+'mod/%s_img.npz'%n): s+=un(n)
    print('images',round(s/1e6,2),'Mo')
