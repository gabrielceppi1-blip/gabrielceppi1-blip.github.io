import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/etabli/outils')
from convertit import *
P=D+'modeles/ph/'
gris=lambda c:c@np.array([.3,.59,.11],np.float32)
def teint(t,s=.0,g=1.):
    t=np.array(t,np.float32)
    def f(c,a):
        l=gris(c)[...,None];return np.clip((l*(1-s)+c*s)**g*t,0,1),a
    return f
# the table: old dark planks; the cloth: linen without its blue; the leather of the edges
matiere('bois',dict(col=P+'dark_wooden_planks_col.jpg',nor=P+'dark_wooden_planks_nor.jpg',arm=P+'dark_wooden_planks_arm.jpg',plein=1),sc=2048,sn=2048,sa=1024,q=(80,84,74),sm=1)
matiere('toile',dict(col=P+'rough_linen_col.jpg',nor=P+'rough_linen_nor.jpg'),sc=1024,sn=1024,q=(80,86,74),fait=teint([1,1,1]),r=.93)
matiere('cuir',dict(col=P+'brown_leather_col.jpg',nor=P+'brown_leather_nor.jpg',arm=P+'brown_leather_arm.jpg',plein=1),sc=1024,sn=1024,sa=512,q=(80,84,74),sm=1)
def sac(n,d,R,dim,axe,want=9e9,s=(2048,2048,1024),q=(84,86,76),fait=None,mats=None,**k):
    J,L=lis(d);m=mats or L[0]['m'];L=[o for o in L if o['m']==m]
    matiere(n,d,J,m,sc=s[0],sn=s[1],sa=s[2],q=q,fait=fait,**k);objet(n,L,n,R,dim,axe,want)
sac('montagne','sacs0',(0,0,0),.47,1,s=(2048,2048,512),q=(76,78,74))
sac('besace','sacs62',(0,0,0),.40,0,s=(2048,2048,512),q=(82,80,74))
sac('cartable','sacs2',(0,0,0),.37,0,s=(2048,1024,512),q=(80,86,74))
sac('coffret','fond8',(0,90,0),.37,0,24000,(2048,1024,1024))
sac('couteau','petits33',(0,90,0),.30,0,9e9,(1024,1024,512),mats='Classic')
sac('grenades','petits77',(0,0,0),.135,0,9e9,(1024,1024,512))
sac('plaques','petits31',(0,0,0),.15,0,6000,(1024,1024,512))
sac('munitions','petits21',(0,0,0),.20,1,9e9,(1024,1024,512),mats='ammoBoxCAL30')
ecrit()
