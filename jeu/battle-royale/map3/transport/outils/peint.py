"""peint.py : couleurs et variantes -> pret/tv_<objet>_col|arm|nor.webp. Une ligne par objet de la map : nom du modele + retouche."""
import json,os,numpy as np
from PIL import Image,ImageFilter
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/';rng=np.random.default_rng(9)
def bruit(t,f):
    o=np.zeros((t,t));k=1.;s=0
    for i in range(5): n=f*2**i;o+=np.asarray(Image.fromarray(rng.random((n,n)).astype('f4')).resize((t,t),Image.BICUBIC))*k;s+=k;k*=.6
    o/=s;return (o-o.min())/np.ptp(o)
def tuile(C,p,motif,rgb,garde=.35):
    for n,(x,y,s) in p.items():
        if motif in n: T=C[y:y+s,x:x+s];l=T.mean(2,keepdims=True);l=l/(l.mean()+1e-3);C[y:y+s,x:x+s]=np.clip(np.array(rgb,'f4')*(1-garde+garde*l),0,1)
def teinte(C,p,motif,rgb):
    for n,(x,y,s) in p.items():
        if motif in n: C[y:y+s,x:x+s]=np.clip(C[y:y+s,x:x+s]*np.array(rgb,'f4'),0,1)
def rouille(C,A,q=.55,seuil=.5):
    n=bruit(C.shape[0],9)[...,None];m=np.clip((n-seuil)*7,0,1)*q;f=bruit(C.shape[0],60)[...,None];C[:]=C*.8*(1-m)+np.array([.36,.19,.10],'f4')*(.55+.8*f)*m;C[:]=C*(1-.18)+np.array([.42,.37,.30],'f4')*.18;A[...,1]=np.maximum(A[...,1],.55+.4*m[...,0]);A[...,2]*=(1-m[...,0])
def masque(C,f,rgb):
    """recolours the pixels chosen by f, keeps their light"""
    m=f(C[...,0],C[...,1],C[...,2]).astype('f4');m=np.asarray(Image.fromarray((m*255).astype('u1')).filter(ImageFilter.GaussianBlur(1)),'f4')[...,None]/255;l=C@np.array([.3,.59,.11],'f4');k=(l/(l[m[...,0]>.5].mean()+1e-3))[...,None];C[:]=np.clip(C*(1-m)+np.array(rgb,'f4')*k*m,0,1)
def conteneur(rgb,nom=None):
    def f(C,A,p):
        s=C.shape[0]/2048;x0,x1,y0,y1=[int(v*s) for v in(845,1150,1040,1640)];R=C[y0:y1,x0:x1];l=R.mean(2);R[l>.30]=np.median(C[int(1100*s):int(1500*s),int(500*s):int(700*s)].reshape(-1,3),0)
        mx,mn=C.max(2),C.min(2);l=C.mean(2);m=(np.clip(1-(mx-mn-.04)*18,0,1)*np.clip((.42-l)*8,0,1))[...,None];b=np.median(l[m[...,0]>.9]);g=(l/b)[...,None];n=bruit(C.shape[0],7)[...,None];C[:]=np.clip(C*(1-m)*.75+np.array(rgb,'f4')*(.35+.65*g)*(.80+.34*n)*m+np.array([.30,.17,.10],'f4')*(1-m)*.18,0,1);A[...,1]=np.clip(A[...,1]*.4+.42,0,1);A[...,2]*=.25
    return f
def echange(o): return lambda C,A,p:C.__setitem__(Ellipsis,C[...,o].copy())
def vitres(C,A,p,motifs):
    for n,(x,y,s) in p.items():
        if any(m in n for m in motifs): T=C[y:y+s,x:x+s];w=T.min(2)>.9;T[w]=(.06,.085,.095);A[y:y+s,x:x+s,1][w]=.08
def gris(C):
    m=(C[...,2]>C[...,0]+.12)[...,None];l=(C@np.array([.3,.59,.11],'f4'))[...,None];C[:]=np.where(m,l*np.array([1.18,1.18,1.2],'f4'),C)
def sans_marques(C,A,p):
    """wagon_citerne : names and badges of real companies painted over with the metal next to them"""
    x,y,s=p['Cistern'];T=C[y:y+s,x:x+s];k=s/900;b=lambda *q:[int(v*k) for v in q]
    for (x0,x1,y0,y1),(dx,dy) in(((380,428,76,216),(-52,0)),((90,158,212,288),(0,-74)),((98,158,8,74),(0,70))): x0,x1,y0,y1=b(x0,x1,y0,y1);dx,dy=int(dx*k),int(dy*k);T[y0:y1,x0:x1]=T[y0+dy:y1+dy,x0+dx:x1+dx].copy()
    yy,xx=np.mgrid[0:s,0:s]
    for cx,cy,r in((310,395,52),(510,440,58),(100,400,48),(208,575,55)): d=np.hypot(xx-cx*k,yy-cy*k);a=(d>r*k)&(d<(r+9)*k);m=np.clip((r*k-d)/(6*k),0,1)[...,None];T[:]=T*(1-m)+np.median(T[a],0)*(.9+.2*bruit(s,8)[...,None])*m
bleu=lambda r,g,b:(b>r+.03)&(b>.12)
CC=dict(bleu=(.10,.27,.46),creme=(.74,.66,.50),orange=(.72,.27,.07),vert=(.12,.34,.22))
# objet de la map : (modele, retouche)
O={
 'gm_taxi':('berline',lambda C,A,p:tuile(C,p,'bodymat',(.86,.60,.08))),'gm_taxi2':('ancienne',lambda C,A,p:tuile(C,p,'Bodymat',(.86,.62,.12))),
 'break_bleu':('suv',lambda C,A,p:tuile(C,p,'bodymat',(.10,.26,.46))),'fourgon':('fourgon',lambda C,A,p:tuile(C,p,'bodymat',(.80,.79,.75))),
 'auto2_berline_epave':('ancienne',lambda C,A,p:(tuile(C,p,'Bodymat',(.52,.40,.24)),rouille(C,A))),'auto2_citadine_epave':('pickup',lambda C,A,p:None),
 'vt_camionnette':('fourgon',lambda C,A,p:tuile(C,p,'bodymat',(.20,.40,.50))),'vt_camionnette2':('livraison',lambda C,A,p:None),'vt_camion_glace':('glaces',lambda C,A,p:vitres(C,A,p,('Surface3SG','Surface6SG','Surface2SG'))),
 'vt_bus':('bus',lambda C,A,p:gris(C)),'vt_bus2':('vieuxbus',lambda C,A,p:None),
 'cf_car':('car',lambda C,A,p:None),'cf_car2':('car',echange([2,1,0])),'cf_car3':('car',echange([1,0,2])),
 'br_camion':('camion',lambda C,A,p:(teinte(C,p,'Body',(.95,.62,.22)),teinte(C,p,'Container',(.92,.92,.88)))),'br_camion_b':('camion',lambda C,A,p:(teinte(C,p,'Body',(.45,.62,.80)),teinte(C,p,'Container',(.62,.74,.84)))),'ht_camion':('camion',lambda C,A,p:(teinte(C,p,'Body',(.95,.93,.88)),teinte(C,p,'Container',(1.,.80,.36)))),
 'tracteur':('tracteur',lambda C,A,p:None),'tracteur_r':('tracteur',lambda C,A,p:tuile(C,p,'Grey',(.62,.08,.05))),
 'tf_citerne':('remorque_citerne',lambda C,A,p:None),'grande_citerne':('citerne',lambda C,A,p:None),'chassis':('chassis',lambda C,A,p:None),'station':('station',lambda C,A,p:None),'station_sol':('station_sol',lambda C,A,p:None),'tv_depanneuse':('depanneuse',lambda C,A,p:None),'tv_citadine':('citadine',lambda C,A,p:None),'vt_abribus':('abribus',lambda C,A,p:None),'vt_banc':('banc',lambda C,A,p:None),'gm_banc':('banc',lambda C,A,p:None),'vt_poubelles':('poubelles',lambda C,A,p:None),'vt_fontaine':('fontaine',lambda C,A,p:None),'vt_kiosque':('cafe',lambda C,A,p:None),'vt_etals':('etal',lambda C,A,p:None),'tf_palette':('palette',lambda C,A,p:None),'tf_bidons_bleus':('bidons',lambda C,A,p:None),'navire':('navire',lambda C,A,p:C.__setitem__(Ellipsis,np.clip(C*np.array([.80,.95,.95],'f4'),0,1))),'loco_jaune':('loco_jaune',lambda C,A,p:None),'loco_rouge':('loco_rouge',lambda C,A,p:None),'wagon_couvert':('wagon_couvert',lambda C,A,p:None),'wagon_charbon':('wagon_charbon',lambda C,A,p:C.__setitem__(Ellipsis,np.clip(C*2.4+.03,0,1))),'wagon_bois':('wagon_bois',lambda C,A,p:C.__setitem__(Ellipsis,np.clip(C*1.35,0,1))),'wagon_citerne':('wagon_citerne',sans_marques),'rail':('rail',lambda C,A,p:None),'pr_fenwick':('fenwick',lambda C,A,p:None),
 'gm_voiture':('voiture_train',lambda C,A,p:C.__setitem__(Ellipsis,np.clip(C*1.25,0,1))),'gm_voiture2':('voiture_train',lambda C,A,p:(masque(C,bleu,(.30,.42,.24)),C.__setitem__(Ellipsis,np.clip(C*1.25,0,1)))),'gm_auto':('voiture_train',lambda C,A,p:(masque(C,bleu,(.62,.34,.16)),C.__setitem__(Ellipsis,np.clip(C*1.25,0,1)))),
 'pr_bateau':('chalutier',lambda C,A,p:None),'pr_bateau2':('peche',lambda C,A,p:None),'pr_barque':('barque_a',lambda C,A,p:None),'pr_barque2':('barque_b',lambda C,A,p:C.__setitem__(Ellipsis,np.clip(C*1.5,0,1))),
 'entrepot_pr_chalutier':('grand_chalutier',lambda C,A,p:None),
 **{'conteneur_'+k:('conteneur',conteneur(v)) for k,v in CC.items()}}
TAILLE=dict(conteneur=(1024,512,1024),voiture_train=(1536,512,1024),chalutier=(1536,512,1024),peche=(1536,512,1024),station=(2048,1024,1024),loco_rouge=(1536,1024,1024),wagon_citerne=(1536,512,1024))
if __name__=='__main__':
    import sys
    for n in(sys.argv[1:] or O):
        m,f=O[n];z=np.load(D+'mod/%s_img.npz'%m);C,A=z['co'].astype('f4')/255,z['ar'].astype('f4')/255;p=json.load(open(D+'mod/%s.pos.json'%m));f(C,A,p);tc,ta,tn=TAILLE.get(m,(C.shape[0],512,512))
        # un peu plus clair : le jeu assombrit (cartes tres sombres d'origine)
        S=lambda X,t,s,q:Image.fromarray((np.clip(X,0,1)*255).astype('u1')).resize((t,t),Image.LANCZOS).save(D+'pret/tv_%s_%s.webp'%((n,s) if s!='arm' else ('arm',n)),quality=q,method=5)
        S(C,min(tc,C.shape[0]),'col',84);S(A,min(ta,C.shape[0]),'arm',80)
        if z['no'].ndim==3 and (not n.startswith('conteneur_') or n=='conteneur_bleu') and n not in('gm_voiture2','gm_auto'): S(z['no'].astype('f4')/255,tn,'nor',82)
        print(n,m,[os.path.getsize(D+'pret/tv_%s_%s.webp'%((n,s) if s!='arm' else ('arm',n)))//1024 for s in('col','arm','nor') if os.path.exists(D+'pret/tv_%s_%s.webp'%((n,s) if s!='arm' else ('arm',n)))],flush=True)
