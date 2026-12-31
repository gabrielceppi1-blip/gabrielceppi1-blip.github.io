"""lib_sf.py : outils des batiments et vrai mobilier d'hopital, au-dessus de ceux du centre-ville (lib_vt relu par noms.py). Meubles : dos vers +y quand a = 0."""
import noms,json
exec(noms.lire('lib_vt.py'))
import plan_sf as PV_
from base27 import toit2,pignon
garde.__defaults__=(1.05,JAUNE,None,True,1.0,True)       # joueur, 28 dec. : un poteau tous les metres, partout
def volees(B,x0,x1,y0,ym,yn,zk,h,w=1.45,m=BB,droite=False,fond=False,xg=None,t=JAUNE):
    """two flights and their landing (which touches the walls: xg, yn); rails with a post every metre follow the steps and meet on the landing. droite, fond: that side is open, it gets its rail too"""
    marches(B,(x0,y0,zk),(0,1),ym-y0,h/2,w,m,m,plein=False,ep=.2);a,b_=(xg if xg is not None else x0-w/2),x1+w/2;zm,zh=zk+h/2,zk+h;dalle_poly(B,rect(a,b_,ym,yn),zm,.2);marches(B,(x1,ym,zm),(0,-1),ym-y0,h/2,w,m,m,plein=False,ep=.2)
    if B.loin: return
    xm=(x0+x1)/2;g=lambda P,bu:garde(B,P,.98,t,bute=bu,plinthe=False);g([(xm-.05,y0+.06,zk+.03),(xm-.05,ym,zm)],False);g([(xm-.05,ym,zm),(xm-.05,ym+.1,zm),(xm+.05,ym+.1,zm),(xm+.05,ym,zm)],False);g([(xm+.05,ym,zm),(xm+.05,y0+.06,zh-.03)],False);B.pres and B.tube([(xm+.05,y0+.06,zh+.95),(xm-.05,y0+.06,zh+1.01)],.024,PE,6,t)
    if droite: e=b_-.04;g([(e,yn-.06,zm),(e,ym,zm),(e,y0+.06,zh-.03)],True)
    if fond: g([(a+.06,yn-.05,zm),(b_-.04,yn-.05,zm)],True)
CLE={'_':(1024,2048),**json.load(open(D+'donnees/signes_sf.json'))};SF='ind_signes_sf';_v(SF,'x',1.);MATV[SF]['couleur']='sf_signes_col.webp';base.SANS=tuple(base.SANS)+(SF,)
def _w_(n,c,k,r='sf_lisse'): MATV['ind_sf_'+n]=dict(couleur=c+'_col.webp',relief=r+'_nor.webp',rugosite_metal=r+'_arm.webp',rugosite=.8,metal=0.,verre=False);COTE['ind_sf_'+n]=k;return 'ind_sf_'+n
Fb,Fm,Fc,Fe,Fo,Fj=[_w_(n,'sf_'+n,3.4) for n in('blanc','menthe','ciel','creme','corail','jaune')]
IN_=_w_('enduit','sf_enduit',2.);INT={Fb:0,Fm:VTENDRE,Fc:CIELP,Fe:BL_,Fo:21,Fj:JPALE}      # dedans : enduit lisse peint, une seule image, la teinte fait la couleur
SOLB=_w_('sol','sf_sol',3.6);PE_=PE;PE=IN_;kit_bf.PE=kit31.PE=IN_;kit_bf.WC=IN_
BRQ=_w_('brique','sf_brique',2.,'tf_brique');MOS=_w_('mosaique','sf_mosaique',1.5);LI,LI2=_w_('lino','sf_lino',2.6),_w_('lino2','sf_lino2',2.6);PLA=_w_('plafond','sf_plafond',2.4);PIE=_w_('pierre','fs_pierre',2.4,'fs_pierre');TUI=_w_('tuile','fs_tuile',2.,'fs_tuile');EAU=_w_('eau','br_eau',3.)
def incl(r,d): k=math.radians(d);return R(r.p(0,0,0),r.x,r.y*math.cos(k)+r.z*math.sin(k))
LARG={}
def sn(B,r,k,x,y,w,h=None,dz=.012):
    if r is None: return
    a,b_,cw,ch=CLE[k];h=h or w*ch/cw
    if B.loin and w*h<3 or B.moyen and w*h<.5: return
    KW,KH=CLE['_'];u0,v0,u1,v1=(a+1)/KW,(b_+1)/KH,(a+cw-1)/KW,(b_+ch-1)/KH;LARG[k]=max(LARG.get(k,0),w);B.face(r,[(x-w/2,y-h/2,dz),(x+w/2,y-h/2,dz),(x+w/2,y+h/2,dz),(x-w/2,y+h/2,dz)],SF,0,uv=np.array([(u0,v1),(u1,v1),(u1,v0),(u0,v0)]))
def ens(B,r,k,x,y,w,t=BL_,e=.12,dz=0.):
    """a sign on its box"""
    h=w*CLE[k][3]/CLE[k][2];B.loin and w*h<3 or B.boite(r,x-w/2-.05,x+w/2+.05,y-h/2-.05,y+h/2+.05,dz,dz+e,PE,"xXyYzZ",t);sn(B,r,k,x,y,w,None,dz+e+.012)
def mural(x,y,z,a): c,s=math.cos(math.radians(a)),math.sin(math.radians(a));return R((x,y,z),(c,s,0),(0,0,1))      # a wall seen from -y (a = 0)
def feuille(B,r,W,h,t):
    """a door leaf that fills its frame: x from the hinge 0 to W, y up, seen from both sides"""
    B.boite(r,0,W,.015,h,-.022,.022,PE,"xXyYzZ",t);u=W*.5;[(B.boite(r.a(0,0,s*.022),u-.2,u+.2,1.15,1.95,*sorted((0,s*.012)),PE,"xXyYzZ",BL_),B.boite(r.a(0,0,s*.034),u-.15,u+.15,1.2,1.9,*sorted((0,s*.004)),PE,"zZ",CIELP),B.boite(r.a(0,0,s*.022),.04,W-.04,.05,.32,*sorted((0,s*.008)),PE,"yYzZ",GRIS),B.boite(r.a(0,0,s*.022),W-.13,W-.10,.92,1.18,*sorted((.0,s*.05)),PE,"xXyYzZ",SOMBRE)) for s in(-1,1)]
def feuille_v(B,r,W,h,t):
    """a glass leaf in its frame"""
    [B.boite(r,*q,-.025,.025,PE,"xXyYzZ",t) for q in((0,.09,.015,h),(W-.09,W,.015,h),(.09,W-.09,.015,.34),(.09,W-.09,h-.1,h),(.09,W-.09,1.0,1.07))];B.face(r,[(.09,.34,0),(W-.09,.34,0),(W-.09,h-.1,0),(.09,h-.1,0)],VE);[B.boite(r,W-.17,W-.13,.85,1.35,*sorted((s*.025,s*.075)),PE,"xXyYzZ",GRIS) for s in(-1,1)]
def cloison(B,p,q,z,zt,T=(),t=VTENDRE,m=Fb,mi=None,ep=.14,main=True,bat=()):
    """an inner wall 14 cm thick, smooth paint on both faces, its frames, and its doors open against the wall (bat: +1 the leaf lies after the opening, -1 before, 0 none)"""
    mi=mi or m;T=list(T);BT={round(o[0],3):(bat[i] if i<len(bat) else None) for i,o in enumerate(T)};r=mur6(B,p,q,z,zt,ep,IN_ if m in INT else m,IN_ if mi in INT else mi,INT.get(m,0),INT.get(mi,0),trous=sorted(T));L=math.dist(p,q)
    if not B.pres: return r
    x=0.;S_=[]
    for o in sorted(o for o in T if o[2]<z+.3): S_.append((x,o[0]));x=o[1]
    S_.append((x,L))
    for a,b_ in S_:
        if b_-a<.15: continue
        for f,e in((0,1),(-ep,-1)): c0,c1=sorted((f,f+e*.018));B.boite(r,a,b_,z,z+.11,c0,c1,PE,"YzZ",GRIS);c0,c1=sorted((f,f+e*(.05 if main else .02)));B.boite(r,a,b_,z+.86,z+1.,c0,c1,PE,"yYzZ",t)
    for o in T:
        W=o[1]-o[0];s=BT[round(o[0],3)]
        if s is None: s=1 if o[1]+W+.1<L else -1 if o[0]-W-.1>0 else 0
        if s and 1.<W<1.5 and o[2]<z+.3: k=1 if s>0 else -1;feuille(B,r.a(o[1]+.06 if s>0 else o[0]-.06,z,-ep-.075) if s>0 else R(r.p(o[0]-.06,z,-ep-.075),-r.x,r.y),W-.02,o[3]-z-.02,t)
        if o[2]<z+.3: [B.boite(r,u-.05,u+.05,z,o[3]+.06,-ep-.02,.02,PE,"xXzZ",t) for u in(o[0]-.02,o[1]+.02)];B.boite(r,o[0]-.07,o[1]+.07,o[3],o[3]+.1,-ep-.02,.02,PE,"xXyYzZ",t)
    return r
def neon(B,x,y,zt,a=0,L=1.25,lu=False): B.pres and bx(B,sols(x,y,zt,a),-L/2,L/2,-.16,.16,-.055,0,PE,"xXyYz",BL_);lu and B.pres and B.lampes.append((x,y,zt-.35,(1.7,1.7,1.55),7.5,False))
def roul(B,r,P,h=.12): [B.tube([r.p(u-.02,v,h*.5),r.p(u+.02,v,h*.5)],h*.5,PE,6,NOIR,True) for u,v in P]
# ---------- meubles ----------
def meuble(B,x,y,z,a,t,L=1.8,H=1.9,n=4,plein=1,prof=.4,quoi='livres'):
    """white shelves and what a hospital keeps on them: binders (livres), medicine boxes (pharma), folded linen (linge)"""
    r=_m(B,x,y,z,a);q=random.Random(int(x*31+y*7+z));p=prof/2;[bx(B,r,u,u+.03,-p,p,0,H,PE,"xXyYZ",BL_) for u in(-L/2,L/2-.03)];bx(B,r,-L/2,L/2,p-.02,p,0,H,PE,"yYZ",CIELP);[bx(B,r,-L/2,L/2,-p,p,h,h+.03,PE,"yzZ",BL_) for h in np.linspace(.08,H-.04,n)];B.bloc(r,-L/2,L/2,-p,p,0,H,"xXyYZ");bx(B,r,-L/2,L/2,-p-.004,p,0,.08,PE,"y",t)
    Zh=np.linspace(.08,H-.04,n);dh=Zh[1]-Zh[0]-.06
    if not B.pres:
        for h in Zh[:-1]: B.loin or bx(B,r,-L/2+.06,L/2-.1,-p+.05,p-.03,h+.03,h+.03+dh*.6,PE,"yZ",t)
        return
    for h in Zh[:-1]:
        u=-L/2+.05;h0=h+.03
        while u<L/2-.16:
            if quoi=='livres':
                c=q.choice((ROUGE,BLEU,VERT,ORANGE,BL_,CIELP,VTENDRE,SOMBRE))
                k=min(dh,q.uniform(.23,.30));d_=-p+.06+q.uniform(0,.03);nb=min(q.randint(3,7),int((L/2-.05-u)/.068))
                for i in range(nb):       # un groupe a la meme hauteur : seuls ses bouts ont des cotes
                    w=q.uniform(.046,.068);bx(B,r,u,u+w-(.004 if i<nb-1 else 0),d_,p-.04,h0,h0+k,PE,('x' if i==0 else '')+('X' if i==nb-1 else '')+'yZ',c if q.random()<.8 else BL_);bx(B,r,u+.012,u+w-.016,d_-.004,d_,h0+k*.55,h0+k*.8,PE,"y",BL_);u+=w
                u+=q.choice((.03,.09,.26))
            elif quoi=='linge':
                c=q.choice((BL_,BL_,CIELP,VTENDRE,JPALE));m_=max(2,min(5,int(dh/.07)-q.randint(0,2)));[bx(B,r,u+.006*(i%2),u+.33-.008*(i%3),-p+.04+.008*(i%2),p-.04,h0+i*.066,h0+i*.066+.058,'ind_toile',"xXyZz",c) for i in range(m_) if u+.33<L/2-.03];u+=.37
            else:
                w=q.uniform(.075,.135);k=q.uniform(.07,.12);c=q.choice((CIELP,VTENDRE,ORANGE,JPALE,ROSE,BLEU,VERT));m_=q.randint(2,4);e=q.randint(1,max(1,int(dh/k)));e=min(e,2)
                for i in range(m_):
                    if u+w>L/2-.05: break
                    s_=('x' if i==0 else '')+('X' if i==m_-1 or u+2*w>L/2-.05 else '');bx(B,r,u,u+w-.006,-p+.05,p-.08,h0,h0+e*k,PE,s_+'yZ',BL_);[bx(B,r,u,u+w-.006,-p+.046,-p+.05,h0+j*k,h0+j*k+k*.42,PE,'y',c) for j in range(e)];u+=w
                u+=q.uniform(.02,.07)
def gondole(B,x,y,z,a,t,L=3.2):
    r=_m(B,x,y,z,a);[bx(B,r,*sorted((s*(L/2-.004),s*(L/2+.03))),-.45,.45,0,1.64,PE,'xXyYZz',VERT) for s in(-1,1)];bx(B,r,-L/2,L/2,-.44,.44,1.6,1.645,PE,'xXyYZz',VERT)      # painted ends and top, like the front
    meuble(B,*r.p(0,-.21,0)[:2],z,a,t,L,1.6,4,quoi='pharma');meuble(B,*r.p(0,.21,0)[:2],z,a+180,t,L,1.6,4,quoi='pharma')
def lit_h(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.45,.45,-1.,1.,.32,.40,PE,"xXyYz",GRIS);bx(B,r,-.43,.43,-.98,.98,.40,.54,'ind_toile',"xXyYZ",BL_);bx(B,r,-.455,.455,-.99,.38,.44,.575,'ind_toile',"xXyYZ",t);bx(B,r,-.32,.32,.55,.93,.54,.64,'ind_toile',"xXyYZ",BL_);[bx(B,r,-.47,.47,v-.025,v+.025,.30,h,PE,"xXyYZ",BL_) for v,h in((-1.03,.86),(1.03,1.06))];[bx(B,r,u-.03,u+.03,v-.03,v+.03,.12,.32,PE,"xXyY",GRIS) for u in(-.38,.38) for v in(-.8,.8)];roul(B,r,[(u,v) for u in(-.38,.38) for v in(-.8,.8)]);[B.tube([r.p(s*.49,-.35,.72),r.p(s*.49,.6,.72)],.016,PE,4,GRIS) for s in(-1,1)];B.bloc(r,-.47,.47,-1.05,1.05,0,.6,"xXyYZ")
def brancard(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.32,.32,-.95,.95,.76,.82,PE,"xXyYz",GRIS);bx(B,r,-.31,.31,-.93,.35,.82,.92,'ind_toile',"xXyYZ",t);B.boite(incl(r.a(0,.35,.82),28),-.31,.31,0,.62,0,.10,'ind_toile',"xXyYzZ",t);[B.tube([r.p(s*.28,-.75*e,.12),r.p(s*.28,.75*e,.76)],.02,PE,5,GRIS) for s in(-1,1) for e in(-1,1)];roul(B,r,[(u,v) for u in(-.28,.28) for v in(-.75,.75)],.16);[B.tube([r.p(s*.36,-.6,.98),r.p(s*.36,.3,.98)],.015,PE,4,ORANGE) for s in(-1,1)];B.bloc(r,-.34,.34,-.95,.95,0,.92,"xXyYZ")
def chevet(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.22,.22,-.2,.2,.06,.72,PE,"xXyYZ",BL_,True);bx(B,r,-.2,.2,-.215,-.2,.42,.66,PE,"xXyYZ",t);bx(B,r,-.24,.24,-.22,.22,.72,.75,W_,"xXyYZ");B.tour((*r.p(.08,.05,0)[:2],z+.75),[(.035,0),(.04,.13),(0,.13)],PE,6,CIELP)
def potence(B,x,y,z,a=0,t=CIELP): B.tube([(x,y,z+.06),(x,y,z+1.95)],.014,PE,5,GRIS);[B.tube([(x,y,z+.07),(x+.25*math.cos(k),y+.25*math.sin(k),z+.03)],.014,PE,4,GRIS) for k in(0,2.1,4.2)];r=_m(B,x,y,z,a);bx(B,r,.02,.16,-.03,.03,1.5,1.8,PE,"xXyYzZ",t);B.tube([r.p(-.12,0,1.92),r.p(.12,0,1.92)],.01,PE,4,GRIS)
def rideau(B,p,q,z,h=2.15,t=VTENDRE,ouv=.55,n=None):
    """a pleated curtain on its rail, drawn over the share `ouv` of the rail; one walks and shoots through"""
    p,q=np.array(p,float),np.array(q,float);L=np.linalg.norm(q-p);e=(q-p)/L;nn=np.array([-e[1],e[0]]);B.tube([(*p,z+h),(*q,z+h)],.014,PE,4,GRIS);n=n or max(6,int(L*ouv/.16));P=[p+e*L*ouv*i/n+nn*(.05 if i%2 else -.05) for i in range(n+1)]
    for a,b_ in zip(P,P[1:]): d=N3(V3(-(b_-a)[1],(b_-a)[0],0));Q=[(*a,z+.32),(*b_,z+.32),(*b_,z+h-.03),(*a,z+h-.03)];quad(B,Q[::-1],tuple(d),'ind_toile',t);quad(B,[tuple(np.array(c)-d*.004) for c in Q],tuple(-d),'ind_toile',t)
def armoire(B,x,y,z,a,t,L=1.1,H=1.95): r=_m(B,x,y,z,a);bx(B,r,-L/2,L/2,-.27,.27,.05,H,PE,"xXyYZ",BL_,True);n=max(2,round(L/.5));[(bx(B,r,-L/2+L*i/n+.02,-L/2+L*(i+1)/n-.02,-.29,-.27,.1,H-.05,PE,"xXyYZ",t if (i+int(x))%2 else BL_),bx(B,r,-L/2+L*(i+.8)/n,-L/2+L*(i+.86)/n,-.32,-.29,.95,1.15,PE,"xXyYZ",SOMBRE)) for i in range(n)]
def fauteuil(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.32,.32,-.3,.3,.3,.45,'ind_toile',"xXyYzZ",t);B.boite(incl(r.a(0,.22,.42),-12),-.32,.32,0,.13,0,.62,'ind_toile',"xXyYZ",t);[bx(B,r,u-.04,u+.04,-.3,.3,.0,.62,W_,"xXyYZ") for u in(-.36,.36)];B.bloc(r,-.38,.38,-.32,.36,0,.6,"xXyYZ")
def moniteur(B,x,y,z,a,t=0): r=_m(B,x,y,z,a);bx(B,r,-.26,.26,-.22,.22,.12,.18,PE,"xXyYzZ",SOMBRE);roul(B,r,[(u,v) for u in(-.2,.2) for v in(-.17,.17)]);bx(B,r,-.03,.03,.0,.06,.18,1.2,PE,"xXyY",GRIS);bx(B,r,-.24,.24,-.18,.18,.7,.92,PE,"xXyYzZ",CIELP);bx(B,r,-.27,.27,-.06,.10,1.18,1.56,PE,"xXyYzZ",BL_);sn(B,mural(*r.p(0,-.06,1.37),a),'ecran',0,0,.48,.32,.008);B.bloc(r,-.26,.26,-.2,.2,0,1.4,"xXyYZ")
def lavabo(B,x,y,z,a,t,n=1,glace=True):
    r=_m(B,x,y,z,a);L=.75*n;bx(B,r,-L/2,L/2,-.24,.26,.80,.88,PE,"xXyYzZ",BL_);bx(B,r,-L/2+.05,L/2-.05,-.18,.24,.0,.80,PE,"xXyY",t);B.bloc(r,-L/2,L/2,-.24,.26,0,.88,"xXyYZ")
    for i in range(n): u=-L/2+.375+.75*i;bx(B,r,u-.22,u+.22,-.16,.14,.876,.884,PE,"Z",GRIS);B.tube([r.p(u,.2,.88),r.p(u,.2,1.08),r.p(u,.05,1.06)],.014,PE,5,GRIS);glace and bx(B,r,u-.3,u+.3,.24,.26,1.2,1.85,PE,"xXyYzZ",CIELP)
def wc_(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.2,.2,.1,.3,.4,.82,PE,"xXyYzZ",BL_);B.tour((*r.p(0,-.12,0)[:2],z),[(.13,0),(.15,.2),(.22,.4),(.22,.43),(0,.43)],PE,10,BL_);[bx(B,r,u-.02,u+.02,-1.0,.33,.15,2.0,PE,"xXyYzZ",t,True) for u in(-.52,.52)];[bx(B,r,u-.02,u+.02,-.98,-.94,0,.15,PE,"xXyY",GRIS) for u in(-.52,.52)]
def sieges(B,x,y,z,a,t,n=4):
    r=_m(B,x,y,z,a);L=n*.56;bx(B,r,-L/2,L/2,-.03,.03,.30,.38,PE,"xXyYzZ",SOMBRE)
    for u in(-L/2+.3,L/2-.3): bx(B,r,u-.03,u+.03,-.25,.25,0,.04,PE,"xXyYZ",SOMBRE);bx(B,r,u-.03,u+.03,-.03,.03,0,.3,PE,"xXyY",SOMBRE)
    for i in range(n): u=-L/2+.28+.56*i;c=(t,t,BL_)[i%3] if n>3 else t;bx(B,r,u-.24,u+.24,-.24,.22,.38,.43,PE,"xXyYzZ",c);B.boite(incl(r.a(0,.2,.42),-12),u-.24,u+.24,0,.035,.0,.46,PE,"xXyYzZ",c)
    B.bloc(r,-L/2,L/2,-.25,.3,0,.8,"xXyYZ")
def comptoir_h(B,x,y,z,a,t,L=2.8,k=None): r=_m(B,x,y,z,a);bx(B,r,-L/2,L/2,-.3,.12,0,1.02,MOS,"xXyY");bx(B,r,-L/2-.05,L/2+.05,-.38,.14,1.02,1.08,W_,"xXyYzZ");bx(B,r,-L/2,L/2,.12,.62,.70,.75,W_,"xXyYzZ");bx(B,r,-L/2-.005,L/2+.005,-.312,-.30,.72,.88,PE,"yYZ",t);B.bloc(r,-L/2,L/2,-.34,.14,0,1.08,"xXyYZ");[(bx(B,r,u-.24,u+.24,.18,.24,.86,1.2,PE,"xXyYzZ",SOMBRE),bx(B,r,u-.04,u+.04,.2,.28,.75,.88,PE,"xXyY",SOMBRE)) for u in np.arange(-L/2+.7,L/2-.3,1.4)];chaise_(B,*r.p(.1,1.05,0)[:2],z,a+14,t);k and sn(B,mural(*r.p(0,-.3,.45),a),k,0,0,min(1.5,L*.7),None,.016)
def paillasse(B,x,y,z,a,t,L=2.6):
    r=_m(B,x,y,z,a);bx(B,r,-L/2,L/2,-.3,.3,.0,.88,PE,"xXyYZ",BL_,True);bx(B,r,-L/2-.02,L/2+.02,-.34,.3,.88,.93,PE,"xXyYzZ",SOMBRE);n=int(L/.6);[bx(B,r,-L/2+.04+i*.6,-L/2+.58+i*.6,-.315,-.3,.16,.82,PE,"xXyYZ",t if i%2 else BL_) for i in range(n)];bx(B,r,-L/2,L/2,.08,.3,1.45,1.48,PE,"xXyYzZ",BL_);[bx(B,r,u-.02,u+.02,.1,.3,.93,1.45,PE,"xXy",GRIS) for u in(-L/2+.05,L/2-.05)];q=random.Random(int(x*7+y*3))
    u=-.5;bx(B,r,u-.09,u+.09,-.12,.12,.93,.97,PE,"xXyYZ",BL_);B.tube([r.p(u,.08,.97),r.p(u,.1,1.18),r.p(u,-.02,1.3)],.03,PE,6,BL_);B.tube([r.p(u,-.02,1.3),r.p(u,.0,1.1)],.022,PE,6,SOMBRE);bx(B,r,u-.07,u+.07,-.08,.1,1.05,1.07,PE,"xXyYzZ",SOMBRE)      # a microscope
    for i in range(7): v=q.uniform(-.2,.05);u=(-.1+i*.19)*L/2.6;h=q.uniform(.12,.24);B.tour((*r.p(u,v,0)[:2],z+.93),[(.055,0),(.055,h*.5),(.02,h*.8),(.02,h),(0,h)],PE,7,q.choice((CIELP,VTENDRE,JPALE,ORANGE,BL_)))
    for i in range(6): u=-L/2+.2+i*(L-.4)/5;h=q.uniform(.14,.26);bx(B,r,u-.08,u+.08,.12,.26,1.48,1.48+h,PE,"xXyYZ",q.choice((CIELP,VTENDRE,JPALE,ORANGE,BL_,ROUGE)))
def table_op(B,x,y,z,a,t=VERT): r=_m(B,x,y,z,a);bx(B,r,-.24,.24,-.45,.45,0,.14,PE,"xXyYZ",GRIS);bx(B,r,-.13,.13,-.18,.18,.14,.78,PE,"xXyY",GRIS);bx(B,r,-.2,.2,-1.,.9,.72,.78,PE,"xXyYz",GRIS);[bx(B,r,-.29,.29,u,v,.78,.92,'ind_toile',"xXyYzZ",t) for u,v in((-1.05,-.36),(-.33,.42),(.45,.95))];B.bloc(r,-.3,.3,-1.05,.95,0,.92,"xXyYZ");[bx(B,r.a(s*.26,.1,.84).rz(s*-.5),*sorted((0,s*.6)),-.07,.07,0,.05,'ind_toile',"xXyYzZ",t) for s in(-1,1)]
def scialytique(B,x,y,zt,a=0):
    r=_m(B,x,y,zt,a);B.tube([(x,y,zt),(x,y,zt-.35)],.05,PE,8,BL_);p=r.p(.55,.1,-.42);B.tube([(x,y,zt-.35),tuple(p),tuple(r.p(.3,-.1,-.82))],.03,PE,6,GRIS);c=r.p(.3,-.1,-.98);B.tour(tuple(c),[(0,-.04),(.42,-.04),(.47,-.02),(.46,.03),(.2,.16),(0,.17)],PE,16,BL_);[B.tour(tuple(c+np.array([.25*math.cos(k),.25*math.sin(k),-.055])),[(0,0),(.09,0),(.09,.02)],PE,8,JPALE) for k in np.arange(0,6.2,1.047)];B.lampes.append((x,y,zt-1.3,(2.4,2.4,2.2),5.,False))
def radio_x(B,x,y,z,a,t=CIELP): r=_m(B,x,y,z,a);bx(B,r,-1.05,1.05,-.33,.33,.72,.80,PE,"xXyYzZ",SOMBRE);bx(B,r,-.35,.35,-.24,.24,0,.72,PE,"xXyY",BL_);bx(B,r,.55,.85,.42,.72,0,2.25,PE,"xXyYZ",BL_,True);bx(B,r,.1,1.0,.44,.62,1.55,1.78,PE,"xXyYzZ",t);bx(B,r,.08,.5,-.2,.5,1.42,1.62,PE,"xXyYzZ",BL_);B.tour(tuple(r.p(.29,0,1.24)),[(0,0),(.13,0),(.17,.18),(0,.18)],PE,10,SOMBRE);B.bloc(r,-1.05,1.05,-.33,.33,0,.8,"xXyYZ")
def bouteilles(B,x,y,z,a,t=0): r=_m(B,x,y,z,a);[(B.tour((*r.p(u,v,0)[:2],z),[(.115,0),(.115,1.12),(.05,1.26),(.05,1.32),(0,1.32)],PE,9,c),B.tour((*r.p(u,v,0)[:2],z+1.32),[(.06,0),(.06,.09),(0,.09)],PE,6,SOMBRE)) for u,v,c in((-.27,0,BL_),(0,.03,VERT),(.27,0,CIELP))];bx(B,r,-.44,.44,-.16,.18,.62,.66,PE,"xXyYzZ",SOMBRE);B.bloc(r,-.42,.42,-.15,.15,0,1.4,"xXyYZ")
def chariot(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.34,.34,-.22,.22,.13,.90,PE,"xXyYz",BL_);bx(B,r,-.36,.36,-.24,.24,.90,.94,PE,"xXyYzZ",GRIS);[bx(B,r,-.31,.31,-.235,-.22,.2+i*.17,.35+i*.17,PE,"xXyYZ",(t,BL_,t,CIELP)[i]) for i in range(4)];roul(B,r,[(u,v) for u in(-.28,.28) for v in(-.17,.17)],.15);[bx(B,r,u,u+.12,-.1,.08,.94,1.06+.05*(i%2),PE,"xXyYZ",(JPALE,CIELP,ORANGE)[i]) for i,u in enumerate((-.28,-.08,.13))];B.bloc(r,-.36,.36,-.24,.24,0,.95,"xXyYZ")
def berceau(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.24,.24,-.4,.4,.72,.76,PE,"xXyYzZ",BL_);bx(B,r,-.22,.22,-.38,.38,.76,.86,'ind_toile',"xXyYZ",t);[bx(B,r,u-.02,u+.02,-.4,.4,.76,1.0,PE,"xXyYZ",BL_) for u in(-.24,.24)];[bx(B,r,-.24,.24,v-.02,v+.02,.76,1.04,PE,"xXyYZ",t) for v in(-.4,.4)];[bx(B,r,u-.02,u+.02,v-.02,v+.02,.08,.72,PE,"xXyY",GRIS) for u in(-.2,.2) for v in(-.34,.34)];roul(B,r,[(u,v) for u in(-.2,.2) for v in(-.34,.34)],.1);B.bloc(r,-.24,.24,-.4,.4,0,1.,"xXyYZ")
def panier(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.45,.45,-.3,.3,.16,.85,'ind_toile',"xXyYz",t);bx(B,r,-.41,.41,-.26,.26,.72,.80,'ind_toile',"Z",BL_);[B.tube([r.p(u,v,.85),r.p(u2,v2,.85)],.02,PE,4,GRIS) for u,v,u2,v2 in((-.45,-.3,.45,-.3),(.45,-.3,.45,.3),(.45,.3,-.45,.3),(-.45,.3,-.45,-.3))];roul(B,r,[(u,v) for u in(-.38,.38) for v in(-.24,.24)],.18);B.bloc(r,-.45,.45,-.3,.3,0,.85,"xXyYZ");B.boite(r.a(-.1,0,.78).rz(.3),-.22,.2,-.16,.16,0,.16,'ind_toile',"xXyYZ",CIELP)
def machine_l(B,x,y,z,a,t,n=3):
    r=_m(B,x,y,z,a)
    for i in range(n): u=(i-(n-1)/2)*.95;bx(B,r,u-.45,u+.45,-.42,.42,0,1.35,PE,"xXyYZ",BL_,True);w=mural(*r.p(u,-.42,.72),a);B.tube([w.p(0,0,0),w.p(0,0,.05)],.29,PE,16,GRIS,True);B.tube([w.p(0,0,.05),w.p(0,0,.06)],.22,PE,16,SOMBRE,True);bx(B,r,u-.4,u+.4,-.44,-.42,1.14,1.29,PE,"xXyYZ",t)
def frigo(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.4,.4,-.34,.34,.0,1.9,PE,"xXyYZ",BL_,True);bx(B,r,-.37,.37,-.36,-.34,.7,1.86,PE,"xXyYZ",CIELP);bx(B,r,.27,.31,-.40,-.36,1.,1.4,PE,"xXyYZ",GRIS)
def barres(B,x,y,z,a,t): r=_m(B,x,y,z,a);[B.tube([r.p(-1.3,v,.0),r.p(-1.3,v,.9),r.p(1.3,v,.9),r.p(1.3,v,0)],.024,PE,6,ORANGE if v<0 else JAUNE) for v in(-.32,.32)];bx(B,r,-1.5,1.5,-.5,.5,0,.05,'ind_toile',"xXyYZ",CIELP);[B.bute_barre(r.p(-1.3,v,.9),r.p(1.3,v,.9),.03) for v in(-.32,.32)]
def ballon(B,x,y,z,t,r_=.33): B.tour((x,y,z),[(r_*math.sin(k),r_-r_*math.cos(k)) for k in np.linspace(0.02,math.pi,8)],PE,12,t);B.bloc(sols(x,y,z,0),-.22,.22,-.22,.22,0,.6,"xXyYZ")
def tapis_s(B,x,y,z,a,t): r=_m(B,x,y,z,a);bx(B,r,-.95,.95,-.6,.6,0,.07,'ind_toile',"xXyYZ",t)
# ---------- salles : repere de la piece, fond (fenetre) vers +y, porte cote -y a gauche (x = -w/2+1) ----------
def salle(B,p,cx,cy,w,d,a,z,zt,k,g,dehors=False,bout=0):
    """bout: the side (+1, -1) whose wall is a front with windows: nothing is hung there"""
    if not B.pres: return
    ca,sa=math.cos(math.radians(a)),math.sin(math.radians(a));M=lambda x,y,da=0.:(cx+x*ca-y*sa,cy+x*sa+y*ca,z,a+da);W2,D2=w/2,d/2;mu=lambda x,y,h,da=0.:None if bout and abs(x-bout*W2)<.1 else mural(*M(x,y)[:2],z+h,a+da);co=(CIELP,VTENDRE,JPALE,ORANGE,ROSE)[g%5];neon(B,*M(.2,0)[:2],zt,a,1.25,lu=g%3==0 or p in 'Kslxo');w>6 and neon(B,*M(-W2*.6,0)[:2],zt,a)
    if dehors: p='h'
    if p in 'cm':        # chambre a deux lits ; m : maternite
        for i,y in enumerate((D2-1.,-.62)):
            if i and g%4==3: fauteuil(B,*M(W2-.7,y,-90),co);continue
            lit_h(B,*M(W2-1.12,y,-90),co if (g+i)%3 else VTENDRE);g%2==i and potence(B,*M(W2-.35,y+.62));bx(B,sols(*M(W2-.0,y,-90)),-.7,.7,-.08,0,1.15,1.38,PE,"xXyYzZ",BL_);sn(B,mu(W2-.0,y,1.75,-90),'a%d'%((g+i)%6),0,0,.42)
        chevet(B,*M(W2-.28,D2-1.78,-90),co);p=='m' and berceau(B,*M(W2-2.75,D2-.75,0),ROSE if g%2 else CIELP);rideau(B,M(W2-.1,.28)[:2],M(W2-2.5,.28)[:2],z,2.15,co,.35+.2*(g%3));armoire(B,*M(-W2+.33,.9,90),co);g%2 and fauteuil(B,*M(-W2+.6,D2-.6,35),co);g%3==0 and tab(B,*M(-W2+.95,D2-.95,90),co,1.,2)
    elif p=='o': bureau(B,*M(-.6,D2-1.3,180),co);brancard(B,*M(W2-.5,-.4,0),VTENDRE);armoire(B,*M(-W2+.33,.7,90),co);sn(B,mu(W2,-.4,1.6,-90),'vue',0,0,.4);sn(B,mu(-W2,-.3,1.65,90),'a%d'%(g%6),0,0,.5);lavabo(B,*M(W2-1.2,D2-.32,0),co,1,False);chaise_(B,*M(-.9,.1)[:2],z,a+190,co)
    elif p=='B': table_op(B,*M(0,.1,90));scialytique(B,*M(-.3,.1)[:2],zt,a+20);moniteur(B,*M(1.6,.9,150));chariot(B,*M(-1.5,1.2,20),VERT);bouteilles(B,*M(W2-.6,D2-.35,0));paillasse(B,*M(-W2*.45,D2-.36,0),VERT,2.6);chariot(B,*M(.9,-1.1,185),CIELP);armoire(B,*M(W2-.33,-.7,-90),VTENDRE,1.6);sn(B,mu(-W2,.4,1.7,90),'horloge',0,0,.5);w>6 and moniteur(B,*M(-2.6,.3,-120));neon(B,*M(1.3,0)[:2],zt,a,1.25)
    elif p=='x': radio_x(B,*M(.5,D2-1.1,0));bx(B,sols(*M(-W2,.2,90)),-1.1,1.1,-.06,0,1.1,2.1,PE,"xXyYzZ",BL_);[sn(B,mu(-W2+.06,-.4+i*.62,1.6,90),'rx',0,0,.52) for i in range(3)];bureau(B,*M(W2-1.,-D2+.75,180),CIELP);bx(B,sols(*M(W2-1.1,-D2+1.55,0)),-.9,.9,-.05,.05,0,1.9,PE,"xXyYZ",VTENDRE,True)
    elif p=='s': [wc_(B,*M(-W2+2.2+i*1.06,D2-.36,0),co) for i in range(int((w-2.4)/1.06))];lavabo(B,*M(W2-.3,-.7,-90),VTENDRE,2);chariot(B,*M(-W2+.5,D2-.6,90),JPALE);sn(B,mu(-W2,0,1.6,90),'a0',0,0,.55)
    elif p=='l': meuble(B,*M(.2,D2-.25,0),co,2.2,1.95,5,quoi='linge');meuble(B,*M(W2-.25,-.2,-90),co,2.2,1.95,5,quoi='linge');panier(B,*M(-W2+.7,D2-.8,80),VTENDRE);panier(B,*M(-.2,-.1,20),CIELP);bouteilles(B,*M(-W2+.35,.4,90))
    elif p=='i': comptoir_h(B,*M(.3,-D2+.95,0),co,min(3.,w-2.));meuble(B,*M(-W2+1.05,D2-.25,0),co,1.7,1.9,5,quoi='pharma');armoire(B,*M(W2-.33,.9,-90),co,1.4);tab(B,*M(.5,D2-1.1,0),co,1.2,3);sn(B,mu(W2,-.8,1.8,-90),'horloge',0,0,.45);chariot(B,*M(-W2+.5,.2,90),ORANGE)
    elif p=='a': sieges(B,*M(.2,D2-.4,0),co,5);sieges(B,*M(W2-.4,-.2,-90),co,4);w>6 and sieges(B,*M(-W2+.4,.4,90),VTENDRE,3);pots(B,*M(W2-.45,D2-.45)[:2],z,1,1.5,0,.6);tapis(B,*M(-.3,.0)[:2],z+.004,a,co);tab(B,*M(-.3,.0,0),co,.9,0);sn(B,mu(W2,.4,1.75,-90),'a%d'%(g%6),0,0,.6)
    elif p=='r':
        for x in np.linspace(-W2+1.4,W2-1.,max(2,round(w/2.5))): lit_h(B,*M(x,D2-1.35,0),CIELP);moniteur(B,*M(x+.78,D2-.45,0));potence(B,*M(x-.62,D2-.6));rideau(B,M(x+1.15,D2-.1)[:2],M(x+1.15,-.4)[:2],z,2.15,VTENDRE,.4)
        chariot(B,*M(W2-.5,-1.2,-90),ORANGE)
    elif p=='L': paillasse(B,*M(-.1,D2-.36,0),VTENDRE,min(3.2,w-1.4));w>4 and paillasse(B,*M(W2-.36,-.5,-90),CIELP,2.2);tab(B,*M(-.9,.0,0),co,1.5,2);frigo(B,*M(-W2+.4,D2-.5,90),0);sn(B,mu(-W2,.1,1.7,90),'a%d'%(g%6),0,0,.5)
    elif p=='k': barres(B,*M(.4,.9,0),0);tapis_s(B,*M(-W2+1.2,-.2,90),BLEU);[ballon(B,*M(W2-.5-i*.75,-.9+.3*i)[:2],z,c) for i,c in enumerate((ORANGE,CIELP,JAUNE))];brancard(B,*M(-W2+.6,D2-1.3,0),ORANGE);armoire(B,*M(W2-.33,1.4,-90),ORANGE);sn(B,mu(W2,-.2,1.7,-90),'a5',0,0,.7)
    elif p=='b': bureau(B,*M(.3,D2-1.5,0),co);meuble(B,*M(W2-.25,.0,-90),co,1.9,1.9,5);armoire(B,*M(-W2+.33,1.1,90),JPALE);tapis(B,*M(0,-.2)[:2],z+.004,a,co);[chaise_(B,*M(x,-.3)[:2],z,a+180+10*s,co) for s,x in((-1,-.2),(1,.7))];sn(B,mu(-W2,-.2,1.7,90),'plan',0,0,1.)
    elif p=='K': e_=1 if bout==-1 else -1;cuisine(B,*M(e_*(W2-.35),.5,-90*e_),co,2.4);tab(B,*M(-.35*e_,.1,90),co,1.6,4);frigo(B,*M(W2-.4,D2-.45,0),0)
    elif p=='n': tapis(B,*M(0,.2)[:2],z+.004,a,JPALE);[ballon(B,*M(x,y)[:2],z,c,.24) for x,y,c in((-.6,.6,ROUGE),(.5,.1,JAUNE))];meuble(B,*M(.3,D2-.25,0),ORANGE,1.9,1.1,3);[sn(B,mu(W2,-1.+i*.75,1.5,-90),'k%d'%((g+i)%4),0,0,.62) for i in range(3)];lit_h(B,*M(-W2+1.12,.9,90),JPALE);tab(B,*M(1.2,.9,0),ROUGE,.9,3)
    elif p=='q': [tab(B,*M(x,-.1,0),co,1.3,2) for x in np.arange(-W2+1.9,W2-.7,2.)];lit_h(B,*M(W2-1.12,D2-.7,-90),VTENDRE);bx(B,sols(*M(-W2,.9,90)),-1.2,1.2,-.05,0,.9,2.0,PE,"xXyYzZ",VERT)
    elif p=='h' and w>7:      # un grand accueil : comptoir, rangees de sieges dos a dos, plantes, plan, brancard
        comptoir_h(B,*M(.6,-D2+1.,0),co,3.2,'accueil');[sieges(B,*M(x+e*.36,.75,90*e),c,3) for x,c in((-W2*.52,co),(W2*.52,VTENDRE)) for e in(-1,1)];tapis(B,*M(0,.6)[:2],z+.004,a,co);[pots(B,*M(x,y)[:2],z,i,1.5,a,.7) for i,(x,y) in enumerate(((W2-.45,D2-.45),(-W2+.45,D2-.45),(.1,D2-.45)))];sn(B,mu(W2,-.4,1.75,-90),'plan',0,0,1.4);sn(B,mu(-W2,.2,1.75,90),'a%d'%(g%6),0,0,.6);brancard(B,*M(W2-.5,-.6,0),ORANGE);chariot(B,*M(-W2+2.6,-D2+.5,180),CIELP);[neon(B,*M(x,.4)[:2],zt,a,1.25,True) for x in(-W2*.55,W2*.6)]
    elif p=='h': pots(B,*M(W2-.4,D2-.4)[:2],z,2,1.4,a,.6);sieges(B,*M(W2-.35,-.6,-90),co,3);sn(B,mu(W2,-.6,1.75,-90),'plan',0,0,1.2);brancard(B,*M(-W2+.45,D2-1.3,0),ORANGE)
    elif p=='S': canape(B,*M(-.4,D2-.6,0),co);fauteuil(B,*M(-W2+.6,.4,70),ORANGE);g%2 and pots(B,*M(W2-.4,D2-.4)[:2],z,1,1.5,0,.6)
exec(open(D+'donnees/vrais_sf.py',encoding='utf8').read())
