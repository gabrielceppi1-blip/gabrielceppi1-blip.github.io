"""plan_mt.py : la ligne en chiffres ; reperes, bouches, regles de sol et trous. Partage par fab_mt, pose_metro et verifie."""
import json,math,os,numpy as np
from scipy import ndimage as nd
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';H=np.load(S+'serre/sol_neuf.npz')['H'].astype('f8')
sol=lambda x,y:float(nd.map_coordinates(H,[[1280-y],[x+1280]],order=1)[0])
AX=148.3;C_,S_=math.cos(math.radians(AX)),math.sin(math.radians(AX));A=(63.7,186.5);DL=160.;Bc=(A[0]+DL*C_,A[1]+DL*S_);ZR=10.9
QZ,DW,LS=.9,7.3,20.;TR=.28;LG,HL_=1.3,2.55          # quai, demi-largeur de station, demi-longueur ; marche ; demi-largeur et hauteur libre de l'escalier
def monde(o,a,x,y): c,s=math.cos(math.radians(a)),math.sin(math.radians(a));return o[0]+x*c-y*s,o[1]+x*s+y*c
# nom : (centre, cap de la station, u du hall, cote, sens de sortie dans le repere du hall : +x, -x, +y)
BOU=dict(a1=(A,15.,1,'+x'),a2=(A,-10.,-1,'+x'),b1=(Bc,-10.,1,'-x'),b2=(Bc,-15.,-1,'+y'),sec=((A[0]+106*C_,A[1]+106*S_),0.,-1,'+y'))
COUL={'a1':6.}                    # couloir entre le quai et le hall : a1 sortait au milieu du carrefour, 6 m plus loin elle est sur le trottoir (relais 3)
PAVE={'a1':(1.25,.125)}           # dallage autour de la tremie : largeur, hauteur sur la terre (a1 : au ras du trottoir)
ENF={'a1':.35}                    # plafond du haut de l'escalier descendu d'autant (terrain en pente derriere la bouche)
def bouche(n):
    """tout d'une sortie : origine et cap du hall (y vers le dehors), repere de sortie, nombre de marches, longueurs"""
    c,u,s,d=BOU[n];sec=n=='sec';w=3.7 if sec else DW;o=monde(c,AX,u,s*(w+COUL.get(n,0)));cap=(AX+(0 if s>0 else 180))%360;z0=0. if sec else QZ
    if sec: E,h=((0,0),90.),.3
    else: E,h=((0,3.75),{'+x':0.,'-x':180.,'+y':90.}[d]),(3.5 if d=='+y' else 4.)
    P=lambda l,t:monde(o,cap,*monde(E[0],E[1],l,t));De=6.
    for _ in range(4): n_=math.ceil(De/.178);L=h+n_*TR+1.2;De=sol(*P(L,0))-ZR-z0
    r=De/n_;mi=n_//2;en=ENF.get(n,0.);lo=L-(HL_+.45+en)/r*TR
    return dict(o=o,cap=cap,E=E,h=h,n=n_,r=r,mi=mi,L=L,lo=lo,z0=z0,en=en,ztop=z0+De,P=P,lg=.95 if sec else LG,m=PAVE.get(n,(1.75,.045)))
def tour(b):
    """l0,l1,t0,t1 du dallage de la bouche (rien d'autre ne doit etre dessine dedans)"""
    m=b['m'][0];q=b['lg']+.3+m;return b['lo']-.3-m,b['L']+m,-q,q
def regles():
    J=[]
    def add(o,a,q,b,h):
        if h<1e6: h=min(h,min(sol(*monde(o,a,u,v)) for u in np.arange(q[0],q[2]+.4,.5) for v in np.arange(q[1],q[3]+.4,.5))-ZR-.35)
        J.append([round(o[0],3),round(o[1],3),round(math.cos(math.radians(a)),6),round(math.sin(math.radians(a)),6),*[round(v,3) for v in q],round(ZR+b,3),round(ZR+h,3) if h<1e6 else 1e10])
    for c in(A,Bc): add(c,AX,(-LS-.3,-DW-.3,LS+.3,DW+.3),-.5,5.4)
    add(A,AX,(LS,-4.6,DL-LS,4.6),-.5,4.9);T=set()
    for n in BOU:
        b=bouche(n);cap=(b['cap']+b['E'][1])%360;e=monde(b['o'],b['cap'],*b['E'][0]);g=b['lg']+.12
        if n!='sec': add(b['o'],b['cap'],(-4.25,-.2,4.25,7.5),.3,4.1)
        if n in COUL: add(b['o'],b['cap'],(-1.75,-COUL[n]-.2,1.75,.2),.3,4.1)
        add(e,cap,(0,-g,b['lo'],g),b['z0']-.5,b['ztop']-.4);add(e,cap,(b['lo']-.12,-g,b['L']-.02,g),b['z0']-.5,1e9)
        for l in np.arange(b['lo']-.1,b['L']-.01,.1):
            for t in np.arange(-g,g+.01,.1): x,y=b['P'](l,t);T.add(int(math.floor(1280-y))*2561+int(math.floor(x+1280)))
    return J,sorted(T)
if __name__=='__main__':
    for n in BOU: b=bouche(n);print(n,'marches',b['n'],round(b['r'],3),'L',round(b['L'],1),'ouvert',round(b['lo'],1),'haut',[round(v,1) for v in b['P'](b['L'],0)],'profondeur',round(b['ztop'],2))
    J,T=regles();t=np.arange(-20,181,2.);m=min(sol(A[0]+a*C_-v*S_,A[1]+a*S_+v*C_)-ZR for a in t for v in(-7,-3,0,3,7));print(len(J),'regles',len(T),'cases ; terrain le plus bas au-dessus de la dalle',round(m,2))
