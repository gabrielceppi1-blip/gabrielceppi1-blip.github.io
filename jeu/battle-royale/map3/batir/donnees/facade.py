"""facade.py : kit de facades de ville (29 dec. 2026). Se pose sur n'importe quel objet B de nos kits (Kit de kit31, kit_bf, lib_*). MODE_EMPLOI.md dit comment s'en servir.
Repere d'un mur : repere(p,q), x le long du mur, y vers le haut, z vers la rue ; la rue est A DROITE quand on va de p a q."""
import math,random,sys,numpy as np
base=sys.modules.get('base')
if base is None: sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/industrie/outils');import base
R,COTE=base.R,base.COTE
IM='/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/pret/'
ROUGE_B,BRUN_B,CHAMOIS_B,BLANC_B,PIERRE,GRES='ind_im_rouge','ind_im_brun','ind_im_chamois','ind_im_blanc','ind_im_pierre','ind_im_gres'
PIECE,CLAIR='ind_verre_piece','ind_verre_clair';SIG='ind_signes_im';PEINT='ind_peint';NOIR_='ind_noir'
MATN={n:dict(couleur='im_%s_col.webp'%n[7:],relief='im_brique_nor.webp',rugosite_metal='im_brique_arm.webp',rugosite=.95,metal=0.,verre=False) for n in(ROUGE_B,BRUN_B,CHAMOIS_B,BLANC_B)}
MATN.update({n:dict(couleur='im_%s_col.webp'%n[7:],relief='im_pierre_nor.webp',rugosite_metal='im_pierre_arm.webp',rugosite=.9,metal=0.,verre=False) for n in(PIERRE,GRES)})
MATN.update({n:dict(teinte=[.05,.06,.07],rugosite=.08,metal=0.,verre=False) for n in(PIECE,CLAIR)});MATN.update({'ind_im_'+n:dict(couleur='im_%s_col.webp'%n,relief='im_enduit_nor.webp',rugosite_metal='im_enduit_arm.webp',rugosite=.95,metal=0.,verre=False) for n in('enduit','sauge','bleu','ocre','plafond')});COTE.update({'ind_im_'+n:2. for n in('enduit','sauge','bleu','ocre','plafond')});MATN[SIG]=dict(couleur='im_signes_col.webp',rugosite=.8,metal=0.,verre=False)
COTE.update({n:2.01 for n in(ROUGE_B,BRUN_B,CHAMOIS_B,BLANC_B)});COTE.update({PIERRE:3.,GRES:3.,PIECE:1.,CLAIR:1.,SIG:1.})
base.SANS=tuple(base.SANS)+tuple(n for n in(PIECE,CLAIR,SIG) if n not in base.SANS)
# teintes de peinture (numeros de PALETTE dans industrie.js)
T_BLANC,T_CREME,T_VERT,T_ROUGE,T_BLEU,T_GRIS,T_NOIR,T_BRUN,T_ACIER,T_BLEUCL,T_VERTCL,T_BORD=20,8,2,3,4,5,13,12,6,18,11,15
LP,HP=4.,3.2      # une fausse piece derriere les vitres : largeur, hauteur (m), voir industrie.js
def repere(p,q): d=np.array([q[0]-p[0],q[1]-p[1],0.]);L=float(np.hypot(*d[:2]));return R((p[0],p[1],0.),d/L,(0.,0.,1.)),L
STYLES=dict(
 rouge=dict(mur=ROUGE_B,pierre=PIERRE,bois=T_CREME,linteau='chapeau',carreaux=2,corniche=T_VERT,bandeau=(1,),chaine=False),
 brun=dict(mur=BRUN_B,pierre=GRES,bois=T_NOIR,linteau='chapeau',carreaux=1,corniche=T_NOIR,bandeau=(1,2,3,4,5,6),chaine=False),
 chamois=dict(mur=CHAMOIS_B,pierre=PIERRE,bois=T_VERT,linteau='cle',carreaux=2,corniche=PIERRE,bandeau=(1,4),chaine=True),
 blanc=dict(mur=BLANC_B,pierre=PIERRE,bois=T_NOIR,linteau='plat',carreaux=1,corniche=T_GRIS,bandeau=(1,),chaine=False),
 pierre=dict(mur=PIERRE,pierre=PIERRE,bois=T_BLANC,linteau='cle',carreaux=3,corniche=PIERRE,bandeau=(1,2,3),chaine=True))
def _peint(m,t): return (m,0) if isinstance(m,str) else (PEINT,m if t is None else t)
def _bo(B,r,x0,x1,y0,y1,z0,z1,m,f='xXyYZ',t=0): B.boite(r,x0,x1,y0,y1,z0,z1,m,f,t)
def vitre(B,r,x0,x1,y0,y1,z,num,mat=PIECE):
    """one pane. The picture coordinates say to the program where one is in the room behind (num: room number, floor number)"""
    n,e=num;u=lambda x:n+.5+(x-(x0+x1)/2)/LP;v=lambda y:e+.12+(y-y0)/HP*.93
    B.face(r,[(x0,y0,z),(x1,y0,z),(x1,y1,z),(x0,y1,z)],mat,0,uv=np.array([(u(x0),v(y0)),(u(x1),v(y0)),(u(x1),v(y1)),(u(x0),v(y1))]))
def fenetre(B,r,q,st,num=(0,0),ep=.17,fausse=True):
    """a sash window in the hole q=(a0,a1,b0,b1): two frames one before the other, panes, stone sill and head"""
    a0,a1,b0,b1=q;w=a1-a0;h=b1-b0;p=st['pierre'];t=st['bois'];m=(b0+b1)/2
    if B.loin: vitre(B,r,a0,a1,b0,b1,.015,num);return
    if B.moyen:
        vitre(B,r,a0,a1,b0,b1,-ep+.02,num);_bo(B,r,a0-.1,a1+.1,b0-.13,b0,-.02,.07,p,'YZ');_bo(B,r,a0-.12,a1+.12,b1,b1+.24,-.02,.04 if st['linteau']!='chapeau' else .12,p,'YyZ')
        _bo(B,r,a0,a1,m-.035,m+.035,-ep,-ep+.05,PEINT,'Z',t);return
    z=-ep;e=.055;zb,zh=z,z+.045       # lower sash behind, upper sash in front
    _bo(B,r,a0,a0+e,b0,b1,z-.02,z+.085,PEINT,'XZ',t);_bo(B,r,a1-e,a1,b0,b1,z-.02,z+.085,PEINT,'xZ',t);_bo(B,r,a0+e,a1-e,b1-e,b1,z-.02,z+.085,PEINT,'yZ',t);_bo(B,r,a0+e,a1-e,b0,b0+.035,z-.02,z+.085,PEINT,'YZ',t)
    x0,x1=a0+e,a1-e;k=.042
    for y0,y1,zz,bas in((b0+.035,m+.02,zb,.075),(m-.02,b1-e,zh,.04)):
        _bo(B,r,x0,x0+k,y0,y1,zz-.02,zz+.018,PEINT,'XZ',t);_bo(B,r,x1-k,x1,y0,y1,zz-.02,zz+.018,PEINT,'xZ',t);_bo(B,r,x0+k,x1-k,y0,y0+bas,zz-.02,zz+.018,PEINT,'yYZ',t);_bo(B,r,x0+k,x1-k,y1-.04,y1,zz-.02,zz+.018,PEINT,'yZ',t)
        n=st['carreaux'] if (st['carreaux']<3 or bas<.05) else 1
        for i in range(1,n): x=x0+k+(x1-x0-2*k)*i/n;_bo(B,r,x-.011,x+.011,y0+bas,y1-.04,zz-.01,zz+.014,PEINT,'xXZ',t)
        if st['carreaux']>=3 and bas<.05: _bo(B,r,x0+k,x1-k,(y0+y1)/2-.011,(y0+y1)/2+.011,zz-.01,zz+.014,PEINT,'yYZ',t)
    if fausse: vitre(B,r,x0,x1,b0+.05,b1-e,z-.004,num)
    # sill: a slab that goes past the hole, a small drip under it
    _bo(B,r,a0-.11,a1+.11,b0-.12,b0,-.03,.085,p);_bo(B,r,a0-.05,a1+.05,b0-.17,b0-.12,-.01,.04,p,'xXyZ')
    B.face(r,[(a0,b0+.001,.0),(a1,b0+.001,.0),(a1,b0+.035,z+.085),(a0,b0+.035,z+.085)],p)
    linteau(B,r,q,st)
def linteau(B,r,q,st):
    a0,a1,b0,b1=q;p=st['pierre'];s=st['linteau']
    if s=='plat': _bo(B,r,a0-.14,a1+.14,b1,b1+.24,-.03,.035,p)
    elif s=='cle':
        _bo(B,r,a0-.16,a1+.16,b1,b1+.26,-.03,.03,p);_bo(B,r,a0-.2,a1+.2,b1+.26,b1+.32,-.03,.075,p);c=(a0+a1)/2
        P=[(c-.085,b1-.02,.075),(c+.085,b1-.02,.075),(c+.13,b1+.31,.10),(c-.13,b1+.31,.10)];B.face(r,P,p);B.face(r,[(c-.085,b1-.02,.0),P[0],P[3],(c-.13,b1+.31,.0)],p);B.face(r,[P[1],(c+.085,b1-.02,.0),(c+.13,b1+.31,.0),P[2]],p);B.face(r,[(c-.085,b1-.02,-.1),(c+.085,b1-.02,-.1),P[1],P[0]],p)
    elif s=='chapeau':
        _bo(B,r,a0-.10,a1+.10,b1,b1+.17,-.03,.045,p);_bo(B,r,a0-.17,a1+.17,b1+.17,b1+.23,-.03,.10,p);_bo(B,r,a0-.21,a1+.21,b1+.23,b1+.30,-.03,.16,p)
        for x in(a0-.13,a1+.03): _bo(B,r,x,x+.10,b1-.10,b1+.17,-.01,.085,p,'xXyZ')
        B.face(r,[(a0-.21,b1+.30,.16),(a1+.21,b1+.30,.16),(a1+.15,b1+.36,0),(a0-.15,b1+.36,0)],p)
    elif s=='arc':
        c,w=(a0+a1)/2,(a1-a0)/2;n=7;f=.16;Y=lambda x:b1+f*(1-((x-c)/w)**2) if abs(x-c)<w else b1
        for i in range(n):
            x0,x1=a0-.02+(a1-a0+.04)*i/n,a0-.02+(a1-a0+.04)*(i+1)/n;g=.0 if i%2 else .012;B.face(r,[(x0+.004,b1,.03+g),(x1-.004,b1,.03+g),(x1-.004+(x1-c)*.22,Y(x1)+.22,.03+g),(x0+.004+(x0-c)*.22,Y(x0)+.22,.03+g)],p)
        B.face(r,[(a0-.02,b1,-.1),(a1+.02,b1,-.1),(a1+.02,b1,.03),(a0-.02,b1,.03)],p)
def bouchee(B,r,q,st):
    """a window walled up long ago: the hole is there, filled with the same brick a hand behind"""
    a0,a1,b0,b1=q;B.face(r,[(a0,b0,-.07),(a1,b0,-.07),(a1,b1,-.07),(a0,b1,-.07)],st['mur'],0,dec=(.6,.37));B.pres and (_bo(B,r,a0-.08,a1+.08,b0-.1,b0,-.03,.05,st['pierre']),_bo(B,r,a0-.10,a1+.10,b1,b1+.2,-.03,.02,st['pierre']))
def clim(B,r,x,y,g=0):
    """an air conditioner sitting in the lower half of a window"""
    if not B.pres: B.moyen and _bo(B,r,x-.33,x+.33,y,y+.42,-.05,.40,PEINT,'xXyYZ',T_CREME);return
    _bo(B,r,x-.33,x+.33,y,y+.42,-.1,.42,PEINT,'xXyYZ',T_CREME);_bo(B,r,x-.29,x+.29,y+.05,y+.37,.42,.425,NOIR_,'Z')
    for i in range(7): _bo(B,r,x-.29,x+.29,y+.062+i*.045,y+.084+i*.045,.42,.436,PEINT,'yYZ',T_CREME)
    for s in(-1,1): B.barre(r.p(x+s*.24,y-.30,.0),r.p(x+s*.24,y,.36),r.x,.03,.03,PEINT,T_ACIER,False)
def descente(B,r,x,y0,y1,t=T_VERT):
    """rain pipe: head, brackets, foot"""
    if B.loin: return
    if B.moyen: _bo(B,r,x-.05,x+.05,y0,y1,.02,.11,PEINT,'xXZ',t);return
    B.tube([r.p(x,y0+.12,.10),r.p(x,y1-.35,.10)],.052,PEINT,8,t);B.tube([r.p(x,y0+.12,.10),r.p(x,y0+.02,.24)],.052,PEINT,8,t,True);_bo(B,r,x-.13,x+.13,y1-.38,y1-.1,.0,.22,PEINT,'xXyYZ',t)
    for y in np.arange(y0+1.2,y1-.6,2.4): _bo(B,r,x-.085,x+.085,y,y+.05,.0,.165,PEINT,'xXyYZ',t)
def bandeau(B,r,L,y,st,h=.20,s=.07,c=(1,1)):
    p=st['pierre'];a0,a1=-s*c[0],L+s*c[1]
    if B.loin: return
    _bo(B,r,a0,a1,y,y+h,-.02,s,p,'xXyYZ');B.pres and _bo(B,r,a0-.03*c[0],a1+.03*c[1],y+h,y+h+.05,-.02,s+.04,p,'xXyYZ')
def corniche(B,r,L,y,m,h=1.05,c=(1,1),pas=.72):
    """the crown of the front: frieze with panels, brackets, projecting moulding. m: a tint number (painted metal) or a stone"""
    m,t=_peint(m,None);s=.62;b=lambda x0,x1,y0,y1,z1,f='xXyYZ':_bo(B,r,x0,x1,y0,y1,-.03,z1,m,f,t)
    if B.loin: b(0,L,y,y+h*.6,.08,'Z');b(-s*c[0],L+s*c[1],y+h*.6,y+h,s,'xXyYZ');return
    b(-.05*c[0],L+.05*c[1],y,y+.10,.10);b(-.02*c[0],L+.02*c[1],y+.10,y+h-.36,.05,'xXZ');b(-.20*c[0],L+.20*c[1],y+h-.36,y+h-.26,.22);b(-.50*c[0],L+.50*c[1],y+h-.26,y+h-.12,.52);b(-s*c[0],L+s*c[1],y+h-.12,y+h,s)
    n=max(2,round(L/pas));X=[(i+.5)*L/n for i in range(n)]
    for x in X:
        if B.moyen: _bo(B,r,x-.07,x+.07,y+h-.62,y+h-.26,.0,.40,m,'xXyZ',t);continue
        w=.075;y1=y+h-.26;y0=y1-.52;P=[(.05,y0),(.12,y0),(.16,y0+.16),(.28,y0+.30),(.46,y1-.10),(.48,y1),(.05,y1)]     # the scroll of a bracket, seen from the side
        for sg in(-1,1):
            Q=[(x+sg*w,b_,a_) for a_,b_ in P];C=(x+sg*w,y1-.06,.07)
            for i in range(len(Q)-1): B.face(r,([C,Q[i],Q[i+1]] if sg>0 else [C,Q[i+1],Q[i]]),m,t)
        for i in range(5): (a0,b0),(a1,b1)=P[i],P[i+1];B.face(r,[(x-w,b0,a0),(x+w,b0,a0),(x+w,b1,a1),(x-w,b1,a1)],m,t)
    if B.pres:
        for x0,x1 in zip(X,X[1:]): a,b_=x0+.16,x1-.16;_bo(B,r,a,b_,y+.17,y+h-.44,.05,.075,m,'xXyYZ',t);_bo(B,r,a+.05,b_-.05,y+.21,y+h-.48,.075,.085,m,'xXyYZ',t)
def chaine(B,r,x,s,y0,y1,p):
    """corner stones, long and short"""
    if not B.pres: return
    y=y0;k=0
    while y<y1-.1: w=(.52,.34)[k%2];h=min(.36,y1-y);a,b=(x,x+w*s) if s>0 else (x+w*s,x);_bo(B,r,a-(.028 if s>0 else 0),b+(.028 if s<0 else 0),y+.008,y+h-.008,-.02,.028,p);y+=h;k+=1
def balcon_fer(B,r,x0,x1,y,t=T_NOIR,l=.95,echelle=0,H=3.2):
    """one landing of an iron fire escape; echelle: +1 / -1 a flight goes up to the next one (H higher), to the right or to the left"""
    if B.loin: return
    B.bloc(r,x0,x1,y-.06,y+.02,.0,l,'xXyYzZ');B.bloc(r,x0,x1,y,y+1.,l-.03,l,'zZ')
    if B.moyen:
        _bo(B,r,x0,x1,y-.07,y,.0,l,PEINT,'xXyYZ',t);_bo(B,r,x0,x1,y+.94,y+1.,l-.03,l,PEINT,'yYZz',t);[_bo(B,r,x-.02,x+.02,y,y+.95,l-.03,l,PEINT,'xXZ',t) for x in np.linspace(x0+.02,x1-.02,9)]
        if echelle: a,b=(x0+.5,x1-.7) if echelle>0 else (x1-.5,x0+.7);[B.barre(r.p(a,y,z),r.p(b,y+H,z),(0,0,1),.03,.16,PEINT,t,False) for z in(.32,.86)]
        return
    for z in(.02,l-.05): _bo(B,r,x0,x1,y-.08,y-.01,z,z+.045,PEINT,'xXyYzZ',t)
    for z in np.arange(.09,l-.06,.075): _bo(B,r,x0,x1,y-.035,y-.005,z,z+.028,PEINT,'yYzZ',t)
    for x in(x0,x1-.045,(x0+x1)/2-.02): _bo(B,r,x,x+.045,y-.08,y-.01,.0,l,PEINT,'xXy',t)
    for x in(x0+.25,x1-.25): B.barre(r.p(x,y-.70,.0),r.p(x,y-.05,l-.10),r.x,.035,.035,PEINT,t,False)
    G=[((x0,l-.02),(x1,l-.02)),((x0+.015,.04),(x0+.015,l-.02)),((x1-.015,.04),(x1-.015,l-.02))]
    for (a,za),(b,zb) in G:
        d=math.hypot(b-a,zb-za);n=max(3,round(d/.13));B.barre(r.p(a,y+1.0,za),r.p(b,y+1.0,zb),(0,0,1),.035,.03,PEINT,t,True);B.barre(r.p(a,y+.10,za),r.p(b,y+.10,zb),(0,0,1),.022,.02,PEINT,t,False)
        for i in range(n+1): f=i/n;x,z=a+(b-a)*f,za+(zb-za)*f;_bo(B,r,x-.007,x+.007,y-.02,y+1.,z-.007,z+.007,PEINT,'xXzZ',t)
    if echelle:
        a,b=(x0+.45,x1-.75) if echelle>0 else (x1-.45,x0+.75);n=13
        for z in(.30,.84): B.barre(r.p(a,y,z),r.p(b,y+H-.02,z),(0,0,1),.02,.17,PEINT,t,False);B.barre(r.p(a,y+.85,z),r.p(b,y+H+.85,z),(0,0,1),.025,.025,PEINT,t,False);[B.barre(r.p(a+(b-a)*f,y+H*f,z),r.p(a+(b-a)*f,y+H*f+.85,z),r.z,.015,.015,PEINT,t,False) for f in(.02,.33,.66,.97)]
        for i in range(1,n): f=i/n;x=a+(b-a)*f;_bo(B,r,x-.12,x+.12,y+H*f-.02,y+H*f,.31,.83,PEINT,'yYxX',t)
def store(B,r,x0,x1,y,t,t2=None,l=1.15,h=.75):
    """a cloth awning with its valance, in stripes when t2 is given"""
    n=max(1,round((x1-x0)/.36)) if t2 is not None and not B.loin else 1;M='ind_toile'
    for i in range(n):
        a,b=x0+(x1-x0)*i/n,x0+(x1-x0)*(i+1)/n;c=t if i%2==0 else t2;B.face(r,[(a,y-h,l),(b,y-h,l),(b,y,.05),(a,y,.05)],M,c);B.face(r,[(b,y-h,l),(a,y-h,l),(a,y,.05),(b,y,.05)],M,c)
        if B.pres: m=(a+b)/2;z=l+.002;B.face(r,[(a,y-h-.16,z),(m,y-h-.21,z),(b,y-h-.16,z),(b,y-h,z),(a,y-h,z)],M,c);B.face(r,[(b,y-h-.16,z),(m,y-h-.21,z),(a,y-h-.16,z),(a,y-h,z),(b,y-h,z)],M,c)
        else: B.face(r,[(a,y-h-.18,l),(b,y-h-.18,l),(b,y-h,l),(a,y-h,l)],M,c)
    for x,s in((x0,-1),(x1,1)): P=[(x,y-h,l),(x,y,.05),(x,y-h,.05)];B.face(r,P if s<0 else P[::-1],M,t)
    if B.pres: B.barre(r.p(x0,y-h,l),r.p(x1,y-h,l),(0,0,1),.035,.035,PEINT,T_BLANC);[B.barre(r.p(x,y-h-.05,.03),r.p(x,y-h,l),(0,0,1),.025,.025,PEINT,T_BLANC,False) for x in(x0+.08,x1-.08)]
def enseigne(B,r,k,x0,x1,y0,y1,z):
    """a sign of the atlas (k: 0..15) centred in the box"""
    if B.loin: return
    w,h=x1-x0,y1-y0;l=min(w*.96,h*.92*6.4);c,m=(x0+x1)/2,(y0+y1)/2;u,v=k%2*.5,k//2*.125;e=.002;hh=l/6.4
    B.face(r,[(c-l/2,m-hh/2,z),(c+l/2,m-hh/2,z),(c+l/2,m+hh/2,z),(c-l/2,m+hh/2,z)],SIG,0,uv=np.array([(u+e,v+.078-e),(u+.5-e,v+.078-e),(u+.5-e,v+e),(u+e,v+e)]))
def boutique(B,r,x0,x1,y,h,st,k=0,t=T_VERT,porte=.5,sto=None,ouverte=False,num=(0,0)):
    """a whole shop front from x0 to x1, h high: pilasters, panelled base, big panes, transom lights, recessed door, sign board, small cornice. Gives the door opening (x0,x1,y0,y1) in the wall. ouverte: one can walk in (no pane in the door, real clear panes)"""
    p=.34;hs=.86;z=.10;yt=y+h;b=lambda a0,a1,c0,c1,z0,z1,f='xXyYZ',c=t:_bo(B,r,a0,a1,c0,c1,z0,z1,PEINT,f,c);G=CLAIR if ouverte else PIECE
    xi0,xi1=x0+p,x1-p;yb=y+.55;yv=yt-hs-.55;dl=1.25;dc=xi0+dl/2+.05+(xi1-xi0-dl-.1)*porte;d0,d1=dc-dl/2,dc+dl/2;PO=(d0,d1,y,y+2.35)
    if B.loin:
        b(x0,x1,yt-hs,yt,.0,.2,'Z');[vitre(B,r,a0,a1,yb,yt-hs,.02,num) for a0,a1 in((xi0,d0),(d1,xi1)) if a1-a0>.3];return PO
    _bo(B,r,x0-.03,x1+.03,y-.9,y,-.05,z+.05,st['pierre'],'xXYZ');_bo(B,r,d0-.15,d1+.15,y-.9,y-.12,z+.05,z+.42,st['pierre'],'xXYZ');B.bloc(r,d0-.15,d1+.15,y-.9,y-.12,z+.05,z+.42)
    for a in(x0,x1-p):
        b(a,a+p,y,yt-hs+.02,-.05,z);b(a-.03,a+p+.03,y,y+.32,-.05,z+.035);b(a-.03,a+p+.03,yt-hs-.18,yt-hs,-.05,z+.05)
        if B.pres: b(a+.07,a+p-.07,y+.45,yt-hs-.35,z,z+.02,'xXyYZ')
    b(x0-.02,x1+.02,yt-hs,yt-.12,-.05,z+.10);b(x0-.06,x1+.06,yt-.12,yt-.05,-.05,z+.2);b(x0-.10,x1+.10,yt-.05,yt,-.05,z+.28)
    if B.pres: b(x0+.14,x1-.14,yt-hs+.06,yt-.17,z+.10,z+.115,'xXyYZ',T_CREME if t!=T_CREME else T_VERT);b(x0+.18,x1-.18,yt-hs+.10,yt-.21,z+.115,z+.119,'Z',t)
    enseigne(B,r,k,x0+.2,x1-.2,yt-hs+.10,yt-.21,z+.125 if B.pres else z+.11)
    for a0,a1 in((xi0,d0),(d1,xi1)):
        if a1-a0<.35: b(a0,a1,y,yt-hs,-.10,.02,'Z');continue
        b(a0,a1,y,yb,-.12,.04,'YZ');n=max(1,round((a1-a0)/1.7));c=.055
        b(a0,a1,yv-.05,yv+.05,-.10,.02);b(a0,a1,yt-hs-.05,yt-hs,-.10,.02,'yZ')
        for i in range(n+1): x=a0+(a1-a0-c)*i/n;b(x,x+c,yb,yt-hs-.05,-.10,.02,'xXZ')
        if B.pres:
            for i in range(n): u,v=a0+(a1-a0)*i/n+.10,a0+(a1-a0)*(i+1)/n-.10;b(u,v,y+.10,yb-.10,.04,.055);b(u+.06,v-.06,y+.16,yb-.16,.055,.06,'xXyYZ')
            m=max(n,round((a1-a0)/.55))
            for i in range(1,m): x=a0+(a1-a0)*i/m;b(x-.012,x+.012,yv+.05,yt-hs-.05,-.07,-.02,'xXZ')
        vitre(B,r,a0,a1,yb,yt-hs-.02,-.05,(num[0]+(0 if a0==xi0 else 1),num[1]),G);ouverte and B.bloc(r,a0,a1,yb,yt-hs,-.07,-.03,'zZ');B.bloc(r,a0,a1,y,yb,-.12,.04,'xXYzZ')
    # the door: set back 60 cm, side cheeks, a light above
    zr=-.55 if not ouverte else -.12;yd=y+2.35;b(d0-.06,d0,y,yt-hs,zr,.02,'xXZ');b(d1,d1+.06,y,yt-hs,zr,.02,'xXZ');b(d0,d1,yd,yd+.10,zr-.02,zr+.08);b(d0,d1,yt-hs-.04,yt-hs,zr,.02,'yZ');vitre(B,r,d0,d1,yd+.10,yt-hs,zr+.03,(num[0]+2,num[1]),G)
    if not ouverte:
        c=.13;b(d0,d0+c,y,yd,zr-.02,zr+.03,'XZ');b(d1-c,d1,y,yd,zr-.02,zr+.03,'xZ');b(d0+c,d1-c,y,y+.55,zr-.02,zr+.03,'YZ');b(d0+c,d1-c,yd-.13,yd,zr-.02,zr+.03,'yZ');vitre(B,r,d0+c,d1-c,y+.55,yd-.13,zr+.0,(num[0]+3,num[1]));B.bloc(r,d0,d1,y,yd,zr-.03,zr+.03,'zZ')
        if B.pres: b(d1-c-.0,d1-c+.03,y+.95,y+1.30,zr+.03,zr+.09,'xXyYZ',T_ACIER);_bo(B,r,d0,d1,y,y+.02,zr,.0,PIERRE,'Y')
    if sto: store(B,r,x0+.05,x1-.05,yt-hs-.02,*sto)
    return PO
def porte_immeuble(B,r,xc,y,st,t=T_VERT,w=1.15,h=2.35,marches=0,num=(9,1)):
    """the entrance of the flats: stone surround, transom, panelled door, small canopy of stone. The hole of the wall is (xc-w/2,xc+w/2,y,y+h+.55)"""
    p=st['pierre'];a0,a1=xc-w/2,xc+w/2;H=y+h+.55
    if B.loin: B.face(r,[(a0,y,.02),(a1,y,.02),(a1,H,.02),(a0,H,.02)],PEINT,t);return (a0,a1,y,H)
    _bo(B,r,a0-.34,a1+.34,y-.9,y-.0,-.05,.42,p,'xXYZ');B.bloc(r,a0-.34,a1+.34,y-.9,y,-.05,.42)
    for a,b in((a0-.30,a0),(a1,a1+.30)): _bo(B,r,a,b,y,H,-.03,.10,p);_bo(B,r,a-.03,b+.03,y,y+.35,-.03,.13,p);_bo(B,r,a-.03,b+.03,H-.16,H,-.03,.14,p)
    _bo(B,r,a0-.34,a1+.34,H,H+.30,-.03,.14,p);_bo(B,r,a0-.42,a1+.42,H+.30,H+.38,-.03,.26,p);_bo(B,r,a0-.50,a1+.50,H+.38,H+.48,-.03,.38,p);z=-.28;b=lambda x0,x1,y0,y1,z0,z1,f='xXyYZ',c=t:_bo(B,r,x0,x1,y0,y1,z0,z1,PEINT,f,c)
    b(a0,a1,y+h,y+h+.10,z-.02,z+.08);vitre(B,r,a0,a1,y+h+.10,H,z,num);b(a0,a0+.07,y,H,z-.02,z+.06,'XZ');b(a1-.07,a1,y,H,z-.02,z+.06,'xZ');b(a0+.07,a1-.07,y,y+h,z-.03,z+.02,'Z')
    if B.pres:
        for x0,x1 in((a0+.13,xc-.05),(xc+.05,a1-.13)):
            for y0,y1 in((y+.18,y+.85),(y+1.0,y+h-.15)): b(x0,x1,y0,y1,z+.02,z+.035);b(x0+.05,x1-.05,y0+.05,y1-.05,z+.035,z+.045)
        b(xc-.012,xc+.012,y,y+h,z+.02,z+.03,'xXZ');B.tour(r.p(xc+.09,y+1.05,z+.05),[(.0,0),(.03,.01),(.03,.05),(0,.06)],PEINT,8,T_CREME)
    B.bloc(r,a0,a1,y,H,z-.04,z+.02,'zZ');return (a0,a1,y,H)
def facade(B,p,q,Z,st,plan,ep=.24,mi=None,g=0,coins=(1,1),cor=True,fer=None,clims=.14,soub=.75,ferme=True,tuyaux=(),larg=1.12,haut=1.85,appui=.78,troue=(),bas=.9):
    """a whole front from p to q. Z: heights of the floors [ground, 1st, … , roof]; plan: one word a floor, one letter a bay: f window, F two windows side by side, w walled up, m plain, . nothing (a shop or a door comes there: give its hole in troue).
    st: a style (name or dict). mi: what the inside of the wall is made of (None: nobody goes in, nothing drawn). ferme: the windows show rooms (True) or are true clear panes one sees through (floors listed as open in a set). fer: (first bay, last bay) of a fire escape. Gives the frame r and the list of all holes."""
    st=dict(STYLES[st]) if isinstance(st,str) else st;r,L=repere(p,q);rg=random.Random(g*7+3);H=[];W=[]
    for e,mot in enumerate(plan):
        z0,z1=Z[e],Z[e+1];n=len(mot);l=L/n;ha=min(haut+(.25 if e==1 else 0)-(.2 if e==len(plan)-1 and len(plan)>3 else 0),z1-z0-appui-.5)
        for i,c in enumerate(mot):
            x=(i+.5)*l;y0=z0+appui;y1=y0+ha;K=[(x-larg/2,x+larg/2)] if c in'fw' else [(x-larg*.92-.09,x-.09),(x+.09,x+larg*.92+.09)] if c=='F' else []
            for a0,a1 in K: H.append((a0,a1,y0,y1));W.append((c,(a0,a1,y0,y1),(g*31+i*3+(1 if a0>x else 0)+e*5,e+1),e,i))
    T=[*H,*troue]
    if B.loin: B.nappe(r,0,L,Z[0]-bas,Z[-1],st['mur'],0)
    else:
        B.nappe(r,0,L,Z[0]-bas,Z[-1],st['mur'],0,'plat',T,rangs=tuple(sorted({Z[0]-bas,Z[0]+.5,*Z[1:-1],*([z0+k for z0,z1 in zip(Z,Z[1:]) for k in((1.7,) if z1-z0<5 else (1.5,2.6,3.7,4.8)) if z0+k<z1-.5] if B.pres else [])})));[B.tableau(r,*h,ep if h in troue else .20,st['mur'],0,h[2]>Z[0]+.1) for h in T]
        if mi: B.nappe(r,ep,L-ep,Z[0],Z[-1],mi,0,'plat',[h for h in T if ferme is not True and (h in troue or next(w[3] for w in W if w[1]==h) in ferme)],rangs=tuple(float(v) for v in np.arange(Z[0],Z[-1],.8)) if B.pres else (Z[0],*Z[1:-1]),pas=1.,dz=-ep,envers=True)
    # what stops people and bullets: the wall in strips between the holes
    X=sorted({0.,L,*[v for h in T for v in h[:2]]})
    for a,b in zip(X,X[1:]):
        m=(a+b)/2;Y=sorted((h[2],h[3]) for h in T if h[0]<m<h[1] and (h in troue or (ferme is not True and next(w[3] for w in W if w[1]==h) in ferme)));y=Z[0]-bas
        for y0,y1 in Y+[(Z[-1],Z[-1])]:
            if y0-y>.02 and b-a>.01: B.bloc(r,a,b,y,y0,-ep,0.,'xXyYzZ')
            y=y1
    for c,h,num,e,i in W:
        if c=='w': bouchee(B,r,h,st);continue
        ouv=ferme is not True and e in ferme;fenetre(B,r,h,st,num,fausse=not ouv)
        if ouv and B.pres: vitre(B,r,h[0]+.055,h[1]-.055,h[2]+.05,h[3]-.055,-.174,num,CLAIR)
        if e and not ouv and rg.random()<clims and not(fer and fer[0]<=i<=fer[1]): clim(B,r,(h[0]+h[1])/2,h[2]+.02,i)
    if not B.loin:
        if soub and '.' not in plan[0]: _bo(B,r,-.05*coins[0],L+.05*coins[1],Z[0]-bas,Z[0]+soub,-.02,.05,st['pierre'],'xXYZ');B.pres and _bo(B,r,-.08*coins[0],L+.08*coins[1],Z[0]+soub,Z[0]+soub+.07,-.02,.085,st['pierre'])
        for e in st['bandeau']:
            if 0<e<len(Z)-1: bandeau(B,r,L,Z[e]-.02,st,c=coins)
        if st['chaine']: [chaine(B,r,x,s,Z[1]+.23 if '.' in plan[0] else Z[0]+soub+.07,Z[-1]-1.05,st['pierre']) for x,s,c in((0.,1,coins[0]),(L,-1,coins[1])) if c]
        for x in tuyaux: descente(B,r,x,Z[0],Z[-1]-.9)
    if cor: corniche(B,r,L,Z[-1]-.95,st['corniche'],c=coins)
    if fer:
        n=max(len(m) for m in plan[1:]);l=L/n;x0,x1=(fer[0]+.12)*l,(fer[1]+.88)*l
        for e in range(1,len(Z)-1): balcon_fer(B,r,x0,x1,Z[e]+appui-.18,echelle=(1 if e%2 else -1) if e<len(Z)-2 else 0,H=Z[e+1]-Z[e])
        if B.pres: a=x0+.35;[B.barre(r.p(x,Z[1]+appui-2.6,.55),r.p(x,Z[1]+appui+.7,.55),r.z,.03,.03,PEINT,T_NOIR) for x in(a,a+.42)];[B.barre(r.p(a,y,.55),r.p(a+.42,y,.55),(0,0,1),.022,.022,PEINT,T_NOIR,False) for y in np.arange(Z[1]+appui-2.5,Z[1]+appui+.6,.3)]
    return r,H
def toit(B,P,z,st,h=.75,sol='ind_vt_toit',ep=.24,trous=()):
    """a flat roof inside its low wall (P: outline turning left): black felt, low wall with its stone cap"""
    n=len(P);xs,ys=[p[0] for p in P],[p[1] for p in P]
    for i in range(n):
        r,L=repere(P[i],P[(i+1)%n]);B.nappe(r,0,L,z,z+h,st['mur'],0);B.loin or (B.nappe(r,ep,L-ep,z,z+h,st['mur'],0,dz=-ep,envers=True),_bo(B,r,-.04,L+.04,z+h,z+h+.09,-ep-.05,.06,st['pierre'],'xXyYzZ'),B.bloc(r,0,L,z,z+h+.09,-ep,0))

# ---------- petits details vrais, au mur (images du joueur, 29 dec.) : un groupe tous les 6 a 8 m ----------
def coffret(B,r,x,y=1.15,h=.62,w=.42,tubes=2,haut=3.,t=T_ACIER):
    """an electric box with its pipes going up the wall"""
    if B.loin: return
    _bo(B,r,x-w/2,x+w/2,y,y+h,.0,.20,PEINT,'xXyYZ',t)
    if B.pres:
        _bo(B,r,x-w/2+.03,x+w/2-.03,y+.03,y+h-.03,.20,.215,PEINT,'xXyYZ',t);_bo(B,r,x+w/2-.10,x+w/2-.07,y+h/2-.06,y+h/2+.06,.215,.235,PEINT,'xXyYZ',T_NOIR);_bo(B,r,x-w/2-.03,x+w/2+.03,y+h,y+h+.025,.0,.24,PEINT,'xXyYZ',t)
        for i in range(tubes):
            u=x-w/2+w*(i+1)/(tubes+1);B.tube([r.p(u,y+h,.07),r.p(u,haut,.07)],.022,PEINT,6,t);[_bo(B,r,u-.04,u+.04,v,v+.025,.0,.10,PEINT,'xXyYZ',t) for v in np.arange(y+h+.5,haut-.1,1.1)]
        B.tube([r.p(x,y,.07),r.p(x,.05,.07)],.03,PEINT,6,t)
    B.bloc(r,x-w/2,x+w/2,y,y+h,0,.2,'xXyYZ')
def applique(B,r,x,y,t=T_NOIR):
    """a factory lamp on its bent arm, above a door"""
    if not B.pres: return
    B.tube([r.p(x,y,.0),r.p(x,y+.18,.16),r.p(x,y+.20,.42),r.p(x,y+.06,.50)],.016,PEINT,6,t);B.tour(r.p(x,y-.12,.50),[(.21,0),(.20,.03),(.07,.14),(.05,.2),(0,.2)],PEINT,10,t);_bo(B,r,x-.06,x+.06,y-.06,y+.06,.0,.03,PEINT,'xXyYZ',t)
def grille(B,r,x,y,w=.7,h=.45,t=T_ACIER):
    """an air vent"""
    if B.loin: return
    _bo(B,r,x-w/2,x+w/2,y,y+h,.0,.035,PEINT,'xXyYZ',t)
    if B.pres: _bo(B,r,x-w/2+.04,x+w/2-.04,y+.04,y+h-.04,.035,.036,NOIR_,'Z');[_bo(B,r,x-w/2+.04,x+w/2-.04,v,v+.03,.036,.055,PEINT,'yYZ',t) for v in np.arange(y+.05,y+h-.06,.055)]
def cable(B,a,b,mou=.5,e=.012):
    """a hanging cable between two points of the frame of the building"""
    if not B.pres: return
    a,b=np.array(a,float),np.array(b,float);n=8;P=[a+(b-a)*i/n-np.array([0,0,mou*4*(i/n)*(1-i/n)]) for i in range(n+1)];B.tube(P,e,PEINT,4,T_NOIR)
def soubassement(B,r,L,y0,h=.9,z=.07,m='ind_beton_use',trous=(),c=(1,1)):
    """a rough concrete base with a sloped top, cut at the doors (trous: x0,x1)"""
    X=[-z*c[0],*[v for q in sorted(trous) for v in q],L+z*c[1]]
    for a,b in zip(X[::2],X[1::2]):
        if b-a<.05: continue
        _bo(B,r,a,b,y0-.9,y0+h,-.02,z,m,'xXZ');B.loin or B.face(r,[(a,y0+h,z),(b,y0+h,z),(b,y0+h+.06,0),(a,y0+h+.06,0)],m)

# ---------- des formes, plus de boites (29 dec., 7 h) ----------
ARD='ind_ardoise'
def _tri(B,P,m,t=0,n=None):
    """a flat piece given in the frame of the building, turned towards n; its picture runs along the wall and up the slope"""
    P=[np.array(p,float) for p in P];N=np.cross(P[1]-P[0],P[2]-P[0]);l=np.linalg.norm(N)
    if l<1e-9: return
    N/=l
    if n is not None and N@np.array(n,float)<0: P=P[::-1];N=-N
    h=np.cross((0,0,1.),N);h=np.array([1.,0,0]) if np.linalg.norm(h)<.05 else h/np.linalg.norm(h);v=np.cross(N,h);k=COTE.get(m,1);U=np.array([(p@h/k,-(p@v)/k) for p in P]);B.tri(m,np.array(P),N,U,t)
def lucarne(B,c,n,z,w=1.15,h=1.5,prof=1.6,st=None,num=(5,3),t=T_CREME,toit=ARD):
    """a dormer: c its middle on the foot of the slope (x,y), n the way it looks (outward), z its sill"""
    n=np.array([n[0],n[1],0.]);d=np.array([-n[1],n[0],0.]);r=R((c[0]-0*n[0],c[1]-0*n[1],0.),d,(0,0,1.));q=w/2+.2
    if B.loin:
        _bo(B,r,-q,q,z-.2,z+h+.2,-prof,0,PEINT,'xXYZ',t);vitre(B,r,-w/2,w/2,z,z+h,.02,num);return
    for a,b in((-q,-w/2),(w/2,q)): _bo(B,r,a,b,z-.25,z+h+.06,-prof,.0,PEINT,'xXZ',t);B.pres and _bo(B,r,a+.03,b-.03,z,z+h,.0,.035,PEINT,'xXyYZ',t)
    _bo(B,r,-q,q,z-.25,z,-prof,.05,PEINT,'xXYZ',t);_bo(B,r,-w/2,w/2,z+h,z+h+.06,-prof,.0,PEINT,'yZ',t);s=dict(st or STYLES['blanc']);s['linteau']='';fenetre(B,r,(-w/2,w/2,z,z+h),s,num,ep=.12)
    y=z+h+.06;f=y+.62;o=q+.16;A=lambda x,yy,zz:r.p(x,yy,zz)
    B.face(r,[(-q,y,0),(q,y,0),(0,f-.06,0)],PEINT,t)
    for sg in(-1,1): _tri(B,[A(sg*o,y-.10,.16),A(0,f,.16),A(0,f,-prof-.5),A(sg*o,y-.10,-prof-.5)],toit,0,(d*sg*.6+np.array([0,0,1.])));B.barre(A(sg*o,y-.12,.14),A(0,f-.02,.14),r.z,.05,.13,PEINT,t,False) if B.pres else None
def mansarde(B,R_,z,h=2.9,rec=1.25,st=None,luc=None,g=0,toit=ARD,t=T_CREME,bord=.28,cotes='SENW'):
    """a steep slate roof with dormers, flat on top. R_: x0,x1,y0,y1 of the walls; h: height, rec: how much it leans in; luc: {side: number of dormers}. Gives the outline of the flat top"""
    x0,x1,y0,y1=R_;b=bord;E=[(x0-b,y0-b),(x1+b,y0-b),(x1+b,y1+b),(x0-b,y1+b)];I=[(x0+rec,y0+rec),(x1-rec,y0+rec),(x1-rec,y1-rec),(x0+rec,y1-rec)];luc=luc or {}
    for i,c in enumerate('SENW'):
        p,q=E[i],E[(i+1)%4];a,d=I[i],I[(i+1)%4];n=((0,-1),(1,0),(0,1),(-1,0))[i]
        if c not in cotes: continue
        _tri(B,[(*p,z),(*q,z),(*d,z+h),(*a,z+h)],toit,0,(*n,.4));B.bute([np.array((*p,z)),np.array((*q,z)),np.array((*d,z+h)),np.array((*a,z+h))])
        if not B.loin:
            r,L=repere(p,q);_bo(B,r,-.02,L+.02,z-.16,z+.05,-.16,.03,PEINT,'xXyYZ',t);r2,L2=repere(a,d);_bo(B,r2,-.08,L2+.08,z+h-.06,z+h+.12,-.12,.10,PEINT,'xXyYzZ',t)
        k=luc.get(c,0);r3,L3=repere((x0,y0) if i==0 else (x1,y0) if i==1 else (x1,y1) if i==2 else (x0,y1),(x1,y0) if i==0 else (x1,y1) if i==1 else (x0,y1) if i==2 else (x0,y0))
        for j in range(k): u=(j+.5)*L3/k;P=r3.p(u,0,.02);lucarne(B,(P[0],P[1]),n,z+.62,st=st,num=(g*7+i*5+j,3),t=t,toit=toit)
    _tri(B,[(*q,z+h) for q in I],'ind_vt_toit',0,(0,0,1));B.bute([np.array((*q,z+h)) for q in I]);return I
def oriel(B,r,x,Z,e0,e1,st,w=2.5,d=.75,num=0,t=None,toit=True):
    """a bay window over floors e0..e1-1: three glazed faces on a stone foot, with its own small roof"""
    t=st['bois'] if t is None else t;b=.62;P=[(x-w/2,0),(x-w/2+b,d),(x+w/2-b,d),(x+w/2,0)];z0,z1=Z[e0]+.35,Z[e1]-.05;A=lambda q,y,o=0.:r.p(q[0],y,q[1]+o)
    for i in range(3):
        a,c=P[i],P[i+1];pa,pc=A(a,0),A(c,0);rr,L=repere((pa[0],pa[1]),(pc[0],pc[1]));T=[]
        for e in range(e0,e1):
            y0,y1=Z[e]+.95,Z[e+1]-.62;m=.16 if i==1 else .13;q=(m,L-m,y0,y1)
            if i==1: k=max(1,round((L-2*m)/1.0));ql=[(m+(L-2*m)*j/k+(.04 if j else 0),m+(L-2*m)*(j+1)/k-(.04 if j<k-1 else 0),y0,y1) for j in range(k)]
            else: ql=[q]
            for q in ql: T.append(q);vitre(B,rr,*q,.012 if B.loin else -.06,(num*3+e*2+i,e+1))
        if B.loin: B.nappe(rr,0,L,z0,z1,PEINT,t);continue
        B.nappe(rr,0,L,z0,z1,PEINT,t,'plat',T,rangs=(z0,));[B.tableau(rr,*q,.08,PEINT,t) for q in T]
        for q in T:
            m_=(q[2]+q[3])/2;_bo(B,rr,q[0],q[1],m_-.03,m_+.03,-.06,-.01,PEINT,'yYZ',t);_bo(B,rr,q[0]-.05,q[1]+.05,q[2]-.07,q[2],-.02,.05,PEINT,'xXyYZ',t)
        for e in range(e0,e1+1):
            y=Z[e]+.35 if e==e0 else Z[e]-.05;_bo(B,rr,-.04,L+.04,y-.05,y+.12,-.02,.07,st['pierre'],'xXyYZ')
        if B.pres:
            for e in range(e0,e1): _bo(B,rr,.14,L-.14,Z[e]+.5,Z[e]+.82,.0,.02,PEINT,'xXyYZ',t)
    # the foot: it goes back to the wall in three steps; the small roof
    for k,(f0,f1) in enumerate(((1.,.62),(.62,.28))):
        if B.loin and k: continue
        ya,yb=z0-.34*k,z0-.34*(k+1);Q=[(x+(q[0]-x)*f0,q[1]*f0) for q in P];S=[(x+(q[0]-x)*f1,q[1]*f1) for q in P]
        for i in range(3): B.face(r,[(S[i][0],yb,S[i][1]),(S[i+1][0],yb,S[i+1][1]),(Q[i+1][0],ya,Q[i+1][1]),(Q[i][0],ya,Q[i][1])],st['pierre'])
        k==1 and B.face(r,[(S[0][0],yb,0),(S[3][0],yb,0),(S[2][0],yb,S[2][1]),(S[1][0],yb,S[1][1])],st['pierre'])
    if toit:
        o=.14;Q=[(P[0][0]-o,0),(P[1][0]-o*.5,d+o),(P[2][0]+o*.5,d+o),(P[3][0]+o,0)];y=z1+.05
        for i in range(3): a,c=Q[i],Q[i+1];_tri(B,[r.p(a[0],y,a[1]),r.p(c[0],y,c[1]),r.p(x+(c[0]-x)*.45,y+.85,0),r.p(x+(a[0]-x)*.45,y+.85,0)],ARD,0,r.z*.7+np.array([0,0,.7])+r.x*(i-1)*.5)
        B.pres and B.face(r,[(Q[0][0],y,0),(Q[3][0],y,0),(Q[2][0],y,Q[2][1]),(Q[1][0],y,Q[1][1])],PEINT,t)
    c=[r.p(q[0],z0,q[1]) for q in P];d_=[r.p(q[0],z1,q[1]) for q in P];[B.bute([c[i],c[i+1],d_[i+1],d_[i]]) for i in range(3)]
def tourelle(B,cx,cy,ra,Z,st,n=8,fleche=3.4,num=60,depuis=1,t=None):
    """a corner tower: n sides, a window on each outer side at every floor, a pointed slate roof with its spike. depuis: first floor it exists on (it hangs from there on a stone foot)"""
    t=st['bois'] if t is None else t;P=[(cx+ra*math.cos(2*math.pi*(i+.5)/n),cy+ra*math.sin(2*math.pi*(i+.5)/n)) for i in range(n)];z0,z1=Z[depuis]-.1,Z[-1]
    for i in range(n):
        p,q=P[i],P[(i+1)%n];r,L=repere(p,q);T=[]
        for e in range(depuis,len(Z)-1): y0=Z[e]+.8;y1=min(y0+1.8,Z[e+1]-.5);T.append((L*.16,L*.84,y0,y1))
        if B.loin: B.nappe(r,0,L,z0,z1,st['mur'],0);[vitre(B,r,*q_,.015,(num+i,2)) for q_ in T];continue
        B.nappe(r,0,L,z0,z1,st['mur'],0,'plat',T,rangs=(z0,));[B.tableau(r,*q_,.2,st['mur'],0) for q_ in T];[fenetre(B,r,q_,{**st,'linteau':'plat','carreaux':1},(num+i+j*3,depuis+j+1),ep=.16) for j,q_ in enumerate(T)]
        for e in range(depuis,len(Z)): _bo(B,r,-.05,L+.05,Z[e]-.12,Z[e]+.12,-.02,.09,st['pierre'],'xXyYZ')
        if B.pres: _bo(B,r,-.12,L+.12,z1-.02,z1+.22,-.02,.34,PEINT,'xXyYZ',T_CREME)
        B.bute([np.array((*p,z0)),np.array((*q,z0)),np.array((*q,z1)),np.array((*p,z1))])
    k=1.17
    for i in range(n):
        p,q=P[i],P[(i+1)%n];a,b=[(cx+(v[0]-cx)*k,cy+(v[1]-cy)*k,z1+.2) for v in(p,q)];m=[(cx+(v[0]-cx)*.62,cy+(v[1]-cy)*.62,z1+.2+fleche*.52) for v in(p,q)];o=((p[0]+q[0])/2-cx,(p[1]+q[1])/2-cy,.5);_tri(B,[a,b,m[1],m[0]],ARD,0,o);_tri(B,[m[0],m[1],(cx,cy,z1+.2+fleche*1.35)],ARD,0,o);_tri(B,[a,b,(cx,cy,z1+.2)],PEINT,T_CREME,(0,0,-1))
        if depuis and not B.loin:
            for f0,f1,y0,y1 in((1.,.66,0,.55),(.66,.25,.55,1.1)): Q=[(cx+(v[0]-cx)*f0,cy+(v[1]-cy)*f0,z0-y0) for v in(p,q)];S=[(cx+(v[0]-cx)*f1,cy+(v[1]-cy)*f1,z0-y1) for v in(p,q)];_tri(B,[S[0],S[1],Q[1],Q[0]],st['pierre'],0,(o[0],o[1],-.8))
    if not B.loin: B.tour((cx,cy,z1+.2+fleche*1.33),[(.07,0),(.10,.12),(.03,.2),(.02,1.1),(0,1.15)],PEINT,8,T_VERT)
def pignon_facade(B,r,L,y,st,h=2.6,marches=0,ep=.35,num=70,t=None):
    """the front goes up in a gable above the roof line: straight slopes, or steps when marches>0; a round-headed window in the middle, a stone cap"""
    c=L/2;p=st['pierre']
    if marches:
        n=marches;S=[(c-L/2*(1-k/n),c+L/2*(1-k/n),y+h*k/n,y+h*(k+1)/n) for k in range(n)]
        for x0,x1,a,b in S: B.nappe(r,x0,x1,a,b,st['mur'],0,rangs=(a,));B.nappe(r,x0,x1,a,b,st['mur'],0,dz=-ep,envers=True,rangs=(a,));B.loin or [_bo(B,r,u-.06,v+.06,b,b+.12,-ep-.06,.08,p,'xXyYzZ') for u,v in((x0,x0+L/2/n),(x1-L/2/n,x1))];_bo(B,r,x0,x1,a,b,-ep,0,st['mur'],'xX');B.bloc(r,x0,x1,a,b,-ep,0)
        B.loin or _bo(B,r,c-L/2/n-.06,c+L/2/n+.06,y+h,y+h+.12,-ep-.06,.08,p,'xXyYzZ')
    else:
        for z,rev in((0,0),(-ep,1)): B.face(r,[(0,y,z),(L,y,z),(c,y+h,z)][::-1 if rev else 1],st['mur'])
        for s in(-1,1): a,b=r.p(c+s*(L/2+.1),y-.02,-ep/2),r.p(c,y+h+.06,-ep/2);B.barre(a,b,r.z,ep+.22,.16,p,0,True)
        B.bute([r.p(0,y,0),r.p(L,y,0),r.p(c,y+h,0)])
    if L>5: f=(c-.6,c+.6,y+.25,y+min(1.75,h*.62));vitre(B,r,*f,.02,(num,3));B.loin or ([_bo(B,r,a,b,g_,k_,-.02,.07,p,'xXyYZ') for a,b,g_,k_ in((f[0]-.16,f[0],f[2],f[3]),(f[1],f[1]+.16,f[2],f[3]),(f[0]-.16,f[1]+.16,f[3],f[3]+.2),(f[0]-.24,f[1]+.24,f[2]-.14,f[2]))],_bo(B,r,c-.025,c+.025,f[2],f[3],.01,.05,PEINT,'xXZ',st['bois']),_bo(B,r,f[0],f[1],(f[2]+f[3])/2-.025,(f[2]+f[3])/2+.025,.01,.05,PEINT,'yYZ',st['bois']))
def balustrade(B,r,x0,x1,y,h=.95,m=PIERRE,pas=.24):
    """a stone rail with its small pillars"""
    n=max(1,round((x1-x0)/2.8));_bo(B,r,x0,x1,y,y+.14,-.14,.14,m,'xXYzZ');_bo(B,r,x0,x1,y+h-.14,y+h,-.17,.17,m,'xXyYzZ');B.bloc(r,x0,x1,y,y+h,-.12,.12)
    for i in range(n+1): x=x0+(x1-x0)*i/n;_bo(B,r,x-.17,x+.17,y,y+h+.05,-.19,.19,m,'xXYzZ')
    if B.pres:
        for x in np.arange(x0+pas/2,x1,pas): B.tour(r.p(x,y+.14,0),[(.055,0),(.055,.05),(.085,.2),(.045,.42),(.05,h-.28)],m,6)
def reservoir(B,x,y,z,ra=1.5,h=2.6,pied=2.4,t=T_BRUN):
    """the water tank of the roofs: wooden staves, iron hoops, pointed lid, four legs"""
    for sx in(-1,1):
        for sy in(-1,1): u,v=x+sx*ra*.68,y+sy*ra*.68;B.barre((u,v,z),(u,v,z+pied),(1,0,0),.13,.13,PEINT,T_ACIER,False)
    if B.pres: [B.barre((x+a*ra*.68,y+b_*ra*.68,z+.2),(x+c*ra*.68,y+d*ra*.68,z+pied-.2),(0,0,1),.05,.05,PEINT,T_ACIER,False) for a,b_,c,d in((-1,-1,1,-1),(1,-1,1,1),(1,1,-1,1),(-1,1,-1,-1))]
    n=16 if not B.loin else 8;B.tour((x,y,z+pied),[(0,0),(ra,0),(ra*.97,h)],'ind_planches',n);B.tour((x,y,z+pied+h),[(ra*1.08,-.04),(ra*1.08,.04),(0,h*.42)],'ind_zinc',n);B.loin or [B.tour((x,y,z+pied+h*f),[(ra+.03,0),(ra+.03,.07)],PEINT,n,T_ACIER) for f in(.08,.35,.62,.9)]
    B.bloc(R((x,y,0),(1,0,0),(0,0,1)),-ra*.8,ra*.8,z,z+pied+h,-ra*.8,ra*.8)
def lanterne_mur(B,r,x,y,f=1.,port=6.):
    """a warm lantern on an iron arm, and its light on the wall"""
    if B.pres:
        B.tube([r.p(x,y+.45,.0),r.p(x,y+.55,.18),r.p(x,y+.5,.36)],.018,PEINT,6,T_NOIR);B.tour(r.p(x,y,.36),[(0,0),(.09,.0),(.12,.05),(.15,.32),(.17,.34),(.05,.47),(.02,.5)],PEINT,6,T_NOIR);B.tour(r.p(x,y+.06,.36),[(.135,0),(.158,.25)],'ind_lampe',6)
    p=r.p(x,y+.15,.62);B.lampes.append((p[0],p[1],p[2],(1.5*f,1.05*f,.55*f),port,False))
