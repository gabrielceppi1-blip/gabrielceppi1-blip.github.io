"""lib_gm.py : les outils de la gare, au-dessus de ceux du centre-ville (lib0_vd.py)."""
from lib0_vd import *
from lib0_vd import _v
from base27 import marches,banc
SM,FA,BT='ind_signes_gm','ind_gm_faience','ind_gm_ballast'
_v(SM,'x',1.);MATV[SM]['couleur']='gm_signes_col.webp';base.SANS=tuple(base.SANS)+(SM,)
ACI='ind_gm_acier'
for m,n,k in((FA,'faience',1.6),(BT,'ballast',1.9),(ACI,'acier',.9)): MATV[m]=dict(couleur='gm_%s_col.webp'%n,relief='gm_%s_nor.webp'%n,rugosite_metal='gm_%s_arm.webp'%n,rugosite=.9,metal=0.,verre=False);COTE[m]=k
CG={'gare':(0,0,1024,128),'horloge':(0,128,256,256),'departs':(258,130,506,252),'reseau':(2,820,338,200),**{'q%d'%(i+1):(768+i%2*128,130+i//2*126,125,122) for i in range(4)},**{s:(i%4*256,386+i//4*62,256,60) for i,s in enumerate(('guichets','sortie','consigne','passage','cafe','colis','poste','rotonde','attente','presse','taxi','buffet'))},**{'p%d'%i:(i*170+2,576,165,236) for i in range(6)},**{s:(344+i%3*226,820+i//3*50,222,48) for i,s in enumerate(('w1','w2','w3','w4','w5','w6','voie5','atelier','cantine','tri','lampes','chef'))}}
def sn(B,r,k,x,y,w,h=None,dz=.012):
    a,b_,cw,ch=CG[k];h=h or w*ch/cw
    if B.loin and w*h<2.5 or B.moyen and w*h<.5: return
    u0,v0,u1,v1=(a+1)/1024,(b_+1)/1024,(a+cw-1)/1024,(b_+ch-1)/1024;B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],SM,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def plaque(B,r,k,x,y,w,t=VERT,dz=.0,e=.08):
    """a sign on its board"""
    h=w*CG[k][3]/CG[k][2];B.loin or B.boite(r,x-w/2-.06,x+w/2+.06,y-h/2-.06,y+h/2+.06,dz,dz+e,PE,"xXyYZ",t);sn(B,r,k,x,y,w,None,dz+e+.012)
def horloge(B,r,x,y,d_,dz=0.):
    n=20 if B.pres else 10;o=r.a(x,y,dz);P=[(d_/2*1.12*math.cos(2*math.pi*i/n),d_/2*1.12*math.sin(2*math.pi*i/n)) for i in range(n)];B.tube([o.p(0,0,0),o.p(0,0,.16)],d_/2*1.12,PE,n,VERT,True);sn(B,o,'horloge',0,0,d_,None,.175)
def arc_(l,f,n):
    """points of a flat arch of half span l and rise f"""
    R_=(l*l+f*f)/2/f;a=math.asin(l/R_);return [(R_*math.sin(-a+2*a*i/n),R_*math.cos(-a+2*a*i/n)-R_+f) for i in range(n+1)]
def fr(x,y,a=0.): return repere((x,y),(x+math.cos(math.radians(a)),y+math.sin(math.radians(a))))[0]
def feuille(B,P,n,m,t=0,bute=True,dos=None,e=.03):
    """a thin sheet with two sides"""
    n=np.array(n,float);n/=np.linalg.norm(n);quad(B,P,n,m,t,bute=bute);quad(B,[tuple(np.array(p,float)-n*e) for p in P],-n,dos or m,t)
