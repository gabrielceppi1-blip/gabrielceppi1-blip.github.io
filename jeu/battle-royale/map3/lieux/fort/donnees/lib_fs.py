"""lib_fs.py : outils de FORT-SILENCE (pierre, voutes, lierre, herbe, couloirs, tours) au-dessus de kit_bf, kit31, base27."""
from kit_bf import *
import kit31,base27,base
import plan_fs as F
from base26 import echaf
PI_,VI,PV,TL,LI='ind_fs_pierre','ind_fs_vieux','ind_fs_pave','ind_fs_tuile','ind_fs_feuille_wire'
for n,c,k in((PI_,'pierre',3.),(VI,'vieux',2.8),(PV,'pave',2.6),(TL,'tuile',2.2)): MATB[n]=dict(couleur='fs_%s_col.webp'%c,relief='fs_%s_nor.webp'%c,rugosite_metal='fs_%s_arm.webp'%c,rugosite=.9,metal=0.,verre=False);COTE[n]=k
MATB[LI]=dict(couleur='fs_feuille_col.webp',rugosite=.9,metal=0.,verre=False);COTE[LI]=1.;base.SANS=tuple(base.SANS)+(LI,);b.SANS=base.SANS
kit31.NEUVES.update({'ind_moellon':PI_,'kit_pierre_taille':PI_,'ind_pierre':PI_,'ind_seuil':PV,'ind_tuile':TL,'ind_ardoise':TL,'ind_poutre':W_,'ind_fer':PE});C_=math.cos;S__=math.sin;rd=math.radians
ici=lambda f,c:(lambda B:pose(B,f,-c[0],-c[1]))
def carte(B,r,x,y,w,h,u,dz=.1,pli=0.,v=(0.,1.)):
    """a card of leaves in the frame r; u: columns of the sheet"""
    B.face(r,[(x-w/2,y,dz),(x+w/2,y,dz+pli),(x+w/2,y+h,dz+pli*.4),(x-w/2,y+h,dz*.5)],LI,0,uv=np.array([(u[0],v[1]*HA_),(u[1],v[1]*HA_),(u[1],v[0]*HA_),(u[0],v[0]*HA_)]))
HA_=2/3.      # the lower third of the sheet holds the four bunches
def bouquet(B,r,x,y,w,h,k,bas=.35,haut=.05,lac=0.,tour=0.):
    """a bunch of leaves that stands out of a wall (its foot far from it): k 0-1 ivy, 2-3 flowers"""
    c,s=C_(tour),S__(tour);Q=[]
    for a,b_,d in((-1,-1,bas-lac),(1,-1,bas+lac),(1,1,haut+lac),(-1,1,haut-lac)): p,q=a*w/2,b_*h/2;Q.append((x+p*c-q*s,y+p*s+q*c,max(.03,d)))
    u0,u1=k*.25+.004,k*.25+.246;B.face(r,Q,LI,0,uv=np.array([(u0,.997),(u1,.997),(u1,HA_+.004),(u0,HA_+.004)]))
def lierre(B,r,x,top,w,h,g=1):
    """strands against the wall, longer in the middle, and bunches that come out of it"""
    if B.loin: return
    q=random.Random(g*13+int(x*7));n=max(1,round(w/1.25)) if B.pres else max(1,round(w/2.4))
    for i in range(n):
        m=1-.5*abs((i+.5)/n-.5)*2
        for k in range(2 if B.pres else 1): l=w/n*1.5;H=h*m*q.uniform(.55,1.);a=q.randrange(3)/6;carte(B,r,x-w/2+(i+.5)*w/n+q.uniform(-.25,.25),top-H+q.uniform(-.35,.1),l,H,(a+.002,a+.1645)[::1 if q.random()<.5 else -1],.07+.12*k+q.uniform(0,.06),q.uniform(-.06,.12))
    for i in range(min(18,int(w*h*1.05)+3) if B.pres else min(5,int(w*h*.3)+1)):
        t=q.random()**1.35;s=q.uniform(.65,1.2)*(1. if B.pres else 1.5);bouquet(B,r,x+max(-.46,min(.46,q.gauss(0,.27)))*w*(1-.4*t),top-.15-t*h*.86,s,s*q.uniform(.85,1.1),int(q.random()<.35),q.uniform(.2,.5),q.uniform(.03,.13),q.uniform(-.17,.17),q.uniform(-.5,.5))
def fleur(B,x,y,z,s=.8,g=0):
    """a small bush in flower: two crossed cards"""
    if B.loin: return
    q=random.Random(int(x*41+y*23)+g);k=2+(q.random()<.45);a=q.uniform(0,3.14);u0,u1=k*.25+.004,k*.25+.246
    for j in range(2 if B.pres else 1): r=R((x,y,0),(C_(a+j*1.5),S__(a+j*1.5),0),(0,0,1));w=s*q.uniform(.85,1.2);h=w*q.uniform(.7,.95);B.face(r,[(-w/2,z-.05,0),(w/2,z-.05,0),(w/2,z+h,.06),(-w/2,z+h,.06)],LI,0,uv=np.array([(u0,.997),(u1,.997),(u1,HA_+.004),(u0,HA_+.004)]))
def sale(B,r,L,z0,z1,g=0,T=()):
    """dirt at the foot by places, a few streaks of all lengths, others under the sills: no row"""
    if not B.pres: return
    q=random.Random(g*7+1);x=q.uniform(.4,3.)
    while x<L-.7:
        w=q.uniform(1.5,3.3)
        if q.random()<.62 and all(x+w*.4<t[0] or x-w*.4>t[1] or t[2]>z0+.8 for t in T): sg(B,r,'bas',x,z0+.38,min(w,L-.1),q.uniform(.5,1.),.012)
        x+=w*q.uniform(.9,2.3)
    if z1-z0<1.3: return
    for t in T:
        if len(t)>4 and t[4] in 'fs' and q.random()<.34:
            h=q.uniform(.5,1.3)
            if t[2]-h>z0+.1: sg(B,r,'coule',t[0]+.1 if q.random()<.5 else t[1]-.1,t[2]-.13-h/2,q.uniform(.28,.6),h,.014)
    x=q.uniform(.6,7.)
    while x<L-.6:
        h=q.uniform(.7,min(3.4,(z1-z0)*.75));w=q.uniform(.4,1.5)
        if q.random()<.6 and all(x+w/2<t[0] or x-w/2>t[1] or t[3]<z1-h for t in T): sg(B,r,'coule',x,z1-h/2-.03,min(w,2*x,2*(L-x)),h,.014)
        x+=q.uniform(2.6,8.)
def touffe(B,x,y,z,s=1.,g=0):
    if B.loin: return
    q=random.Random(int(x*31+y*57)+g);f=q.random()<.3
    for k in range(3 if B.pres else 1): r=sols(x,y,0,0);a=q.uniform(0,3.14);r=R((x,y,0),(C_(a),S__(a),0),(0,0,1));w=s*q.uniform(.8,1.25);carte(B,r,0,z-.05,w,s*q.uniform(.5,.8),(.755,.995) if f else (.505,.745),0.,0.)
def pied(B,r,L,z,g=0,pas=1.1,dz=.3):
    """grass at the foot of a wall, by bunches"""
    if B.loin: return
    q=random.Random(g*3+int(L*11));x=q.random()
    while x<L: p=r.p(x,0,dz+q.uniform(-.1,.35));q.random()<.72 and touffe(B,p[0],p[1],z,q.uniform(.7,1.25),g);q.random()<.13 and fleur(B,p[0],p[1],z,q.uniform(.7,1.1),g);x+=pas*q.uniform(.5,1.7)*(1 if B.pres else 2.4)
def mp(B,p,q,z0,z1,ep=.5,T=(),me=PI_,mi=None,g=0,dos=True,ch=.42,bande=(),l=.24):
    """a wall of cut stone, outside on the right hand of p->q; openings (a0,a1,z0,z1,'p' door with arch | 'f' window with arch | 's' slit | 'r' plain)"""
    L=math.dist(p,q);r=base27.mur(B,p,q,z0,z1,ep,me,mi or me,trous=[t[:4] for t in T])
    for t in T:
        w=t[1]-t[0];k=t[4] if len(t)>4 else 'r'
        if k in 'pf': base27.arc(B,r,t[0],t[1],t[3]-min(w*ch,(t[3]-t[2])*.45),t[3],ep,me,jamb=t[2],dos=dos,l=l,mv=PI_)
        if k=='f' and B.pres: B.boite(r,t[0]-.12,t[1]+.12,t[2]-.12,t[2],-ep-.05,.09,PI_,"xXyYzZ")
        if k=='s' and B.pres: [B.boite(r,*u,t[2]-.12,t[3]+.12,0,.05,PI_,"xXyYZ") for u in((t[0]-.18,t[0]),(t[1],t[1]+.18))]
    for z in bande: B.loin or B.boite(r,0,L,z,z+.2,0,.1,PI_,"yYZ")
    sale(B,r,L,max(z0,-.3) if z0<0 else z0,z1,g+int(abs(p[0])*3),T);return r
def bloc_p(B,r,x0,x1,y0,y1,z0,z1,m=PI_,f="xXyYZ",ch=0): B.boite(r,x0,x1,y0,y1,z0,z1,m,f);B.bloc(r,x0,x1,y0,y1,z0,z1,f)
def mur_bas(B,p,q,z,h=1.,ep=.4,m=PI_,zb=.4):
    r,L=repere(p,q);B.boite(r,0,L,z-zb,z+h,-ep,0,m,"xXyzZ");B.bloc(r,0,L,z-zb,z+h,-ep,0);B.loin or B.boite(r,-.04,L+.04,z+h,z+h+.1,-ep-.05,.05,PI_,"xXyYzZ");return r
def contrefort(B,r,x,z0,z1,w=.9,d=.8,m=PI_):
    B.boite(r,x-w/2,x+w/2,z0,z1-.9,0,d,m,"xXZ");quad(B,[r.p(x-w/2,z1-.9,d),r.p(x+w/2,z1-.9,d),r.p(x+w/2,z1,0),r.p(x-w/2,z1,0)],r.y+r.z,PI_);[quad(B,[r.p(x+s*w/2,z1-.9,0),r.p(x+s*w/2,z1-.9,d),r.p(x+s*w/2,z1,0)],r.x*s,m) for s in(-1,1)];B.bloc(r,x-w/2,x+w/2,z0,z1-.5,0,d,"xXYZ")
def rampe(B,q,w,l,z0,z1=-.12):
    '''a paved ramp before a door, closed on its sides'''
    P=[q.p(0,-w,z0),q.p(0,w,z0),q.p(l,w,z1),q.p(l,-w,z1)];quad(B,P,(0,0,1),PV,bute=True);[quad(B,[a,b_,(b_[0],b_[1],-1.),(a[0],a[1],-1.)],n,VI,bute=True) for a,b_,n in((P[1],P[2],q.y),(P[2],P[3],q.x),(P[3],P[0],-q.y))]
def ruine(B,p,q,z0,h,ep=.6,m=PI_,g=0,trou=None,prof=(1.,.86,.94,.7,.82,.5,.62)):
    """a broken wall: its top goes up and down by blocks; trou: (a0,a1,h) an arched way through"""
    r,L=repere(p,q);k=random.Random(g+7);n=max(2,round(L/(.95 if B.pres else 1.9 if B.moyen else 3.2)));X=[L*i/n for i in range(n+1)]
    if trou: X=sorted({*[x for x in X if min(abs(x-trou[0]),abs(x-trou[1]))>.25],trou[0],trou[1]})
    Hh=lambda x:h*prof[int(x/1.9+g)%len(prof)]
    for i,(a,b_) in enumerate(zip(X,X[1:])):
        c=(a+b_)/2;t=trou and trou[0]<c<trou[1];zb=z0+trou[2]*(1-.0) if t else z0-.5;u=max(Hh(c)+k.uniform(-.14,.14),(trou[2]+.5) if t else .5);B.boite(r,a,b_,zb,z0+u,-ep,0,m,"xXyYzZ" if t else "xXYzZ");B.bloc(r,a,b_,zb,z0+u,-ep,0)
        if B.pres and k.random()<.6: a_=k.uniform(a,b_-.3);B.boite(r,a_,a_+k.uniform(.35,.6),z0+u,z0+u+k.uniform(.16,.3),-ep+.05,-.06,PI_,"xXYzZ")
    if h>4.4: [(contrefort(B,r,x,z0-.5,z0+h*k.uniform(.5,.7),1.,.8,VI),contrefort(B,R(r.p(0,0,-ep),-r.x,r.y),-x,z0-.5,z0+h*k.uniform(.45,.65),1.,.7,PI_)) for x in np.arange(1.1,L-.6,3.4) if not trou or abs(x-(trou[0]+trou[1])/2)>2.];lierre(B,R(r.p(0,0,-ep),-r.x,r.y),-L*k.uniform(.35,.65),z0+h*.84,k.uniform(2.,3.2),h*.75,g+5)
    if trou: base27.arc(B,r,trou[0],trou[1],z0+trou[2]-.55,z0+trou[2],ep,m,jamb=z0)
    sale(B,r,L,z0,z0+.9,g);_x=max((L*k.uniform(.15,.85) for _ in range(6)),key=lambda x:min(Hh(max(.1,x-.6)),Hh(min(L-.1,x+.6)))-(9 if trou and trou[0]-1.<x<trou[1]+1. else 0));_h=min(Hh(max(.1,_x-.6)),Hh(min(L-.1,_x+.6)));k.random()<.75 and lierre(B,r,_x,z0+_h-.12,min(k.uniform(1.3,2.),2*_x,2*(L-_x)),_h*.85,g);pied(B,r,L,z0,g);pied(B,R(r.p(L,0,-ep),-r.x,r.y),L,z0,g+3);return r
def pierres(B,x,y,z,rx,ry,n=14,s=.55,g=0,bute=True): base27.eboulis(B,x,y,z,(rx,ry),n,s,g,bute)
# ---------- les couloirs voutes ----------
LG,HA,SP=3.,2.95,1.7      # largeur, hauteur sous voute, naissance
def paroi(B,p,q,z0,z1,T=(),g=0): return mp(B,p,q,z0,z1,.5,T,VI,VI,g,dos=False)
def couloir(B,p,q,z=F.ZT,couv=True,g=1,z_=0.):
    """a straight vaulted corridor from p to q (its two mouths), with what covers it: a wide paved way"""
    L=math.dist(p,q);a=math.degrees(math.atan2(q[1]-p[1],q[0]-p[0]));r=sols(p[0],p[1],0,a);w=LG/2;n=8 if B.pres else 4;A=[math.pi*i/n for i in range(n+1)];P=[(-C_(t)*w,z+SP+S__(t)*(HA-SP)) for t in A];m=max(1,round(L/2.));X=[L*i/m for i in range(m+1)]
    if not B.loin:
        for a_,b_ in zip(X,X[1:]):
            quad(B,[r.p(a_,-w,z),r.p(b_,-w,z),r.p(b_,w,z),r.p(a_,w,z)],(0,0,1),PV)
            for s in(-1,1): [quad(B,[r.p(a_,s*w,u),r.p(b_,s*w,u),r.p(b_,s*w,v),r.p(a_,s*w,v)],r.y*-s,VI) for u,v in((z,z+.9),(z+.9,z+SP))]
            for (y0,z0),(y1,z1) in zip(P,P[1:]): quad(B,[r.p(a_,y0,z0),r.p(b_,y0,z0),r.p(b_,y1,z1),r.p(a_,y1,z1)],r.y*-(y0+y1)-r.z*1.2,PI_)
        if B.pres:
            for x in np.arange(1.2,L-.6,3.4):      # the ribs, their feet, the lamps between
                for (y0,z0),(y1,z1) in zip(P,P[1:]): c=V3(0,0,0);i0,i1=[(y*.88,z+SP+(k-z-SP)*.9) for y,k in((y0,z0),(y1,z1))];quad(B,[r.p(x,*i0),r.p(x+.42,*i0),r.p(x+.42,*i1),r.p(x,*i1)],r.y*-(y0+y1)-r.z*1.2,PI_);[quad(B,[r.p(e,y0,z0),r.p(e,*i0),r.p(e,*i1),r.p(e,y1,z1)],r.x*f,PI_) for e,f in((x,-1),(x+.42,1))]
                for s in(-1,1): B.boite(r,x,x+.42,*sorted((s*w,s*w*.88)),z,z+SP,PI_,"xXyYZ");B.bloc(r,x,x+.42,*sorted((s*w,s*w*.88)),z,z+SP,"xXyY")
            for i,x in enumerate(np.arange(2.9,L-.4,6.8)): s=1 if i%2 else -1;l=r.p(x,s*(w-.16),z+1.95);B.boite(sols(*l[:2],0,a),-.11,.11,-.07,.07,l[2]-.16,l[2]+.16,LA_,"xXyYzZ");B.boite(sols(*l[:2],0,a),-.14,.14,-.1,.1,l[2]+.16,l[2]+.2,PE,"xXyYzZ",SOMBRE);B.lampes.append((*r.p(x,s*(w-.5),z+2.),(.92,.85,.72),8.,False))
            [sg(B,R(r.p(0 if s<0 else L,s*w,0),r.x*(-s),(0,0,1)),'coule',x,z+1.2,1.1,1.5,.012) for s in(-1,1) for x in np.arange(2.2,L-1,4.7)]
    B.bute([r.p(0,-w,z),r.p(L,-w,z),r.p(L,w,z),r.p(0,w,z)]);[B.bloc(r,0,L,*sorted((s*w,s*(w+.5))),z-.4,-.1,"xXyY") for s in(-1,1)];B.bloc(r,0,L,-w,w,z+HA-.15,-.1,"yYz")
    if couv: allee(B,r,L,z_,g)
def allee(B,r,L,z_=0.,g=1,h=4.25):
    k=random.Random(g);n=max(1,round(L/1.7)) if not B.loin else 1;E=[(h+k.uniform(0,.75),h+k.uniform(0,.75)) for _ in range(n)]
    for i in range(n): x0,x1=L*i/n,L*(i+1)/n;B.boite(r,x0,x1,-E[i][0],E[i][1],-.55,z_+.07,PV,"xXyYZz")
    B.bloc(r,0,L,-h-.3,h+.3,-.55,z_+.07);B.loin or [touffe(B,*r.p(k.uniform(0,L),s*(h+k.uniform(-.7,.7)),0)[:2],z_+.07,k.uniform(.6,1.1),g) for s in(-1,1) for _ in range(int(L*.7))]
def noeud(B,c,G,d=2.75,z=F.ZT,puits=1.1,extra=(),zc=-.55,couv=True,g=0,bord=True):
    """where corridors meet, under a well of light. G: angles of the mouths; extra: angles of corners between them"""
    w=LG/2+.25;V=[]
    for a in sorted(G): e=rd(a);V+=[(d*C_(e)+w*S__(e),d*S__(e)-w*C_(e),a,0),(d*C_(e)-w*S__(e),d*S__(e)+w*C_(e),a,1)]
    for a in extra: V.append((math.hypot(d,w)*C_(rd(a)),math.hypot(d,w)*S__(rd(a)),a,2))
    V.sort(key=lambda v:math.atan2(v[1],v[0]));P=[(c[0]+v[0],c[1]+v[1]) for v in V];n=len(V)
    dalle_poly(B,P,z,.3,(),PV,PV,2.)
    for i in range(n):
        p,q=P[(i+1)%n],P[i];m=V[i][2]==V[(i+1)%n][2] and V[i][3]==0 and V[(i+1)%n][3]==1;l=math.dist(p,q);r=paroi(B,p,q,z,zc if zc<-.3 else zc,[(.25,l-.25,z,z+HA,'p')] if m else [],i+g) if l>.2 else None
        if r and not m and l>1.8 and B.pres: x=l/2;B.boite(r,x-.12,x+.12,z+1.8,z+2.1,.02,.16,LA_,"xXyYzZ");B.lampes.append((*r.p(x,z+2.,.5),(1.02,.94,.8),9.,False))
    if couv:
        T=[(c[0]-puits,c[0]+puits,c[1]-puits,c[1]+puits)] if puits else [];O=[(c[0]+5.6*C_(rd(a)),c[1]+5.6*S__(rd(a))) for a in range(12,372,45)];dalle_poly(B,O,.09,.64,T,PV,PI_,2.);k=puits
        if puits and bord:
            K=[(c[0]-k,c[1]-k),(c[0]-k,c[1]+k),(c[0]+k,c[1]+k),(c[0]+k,c[1]-k)]
            for i in range(4): r=mur_bas(B,K[i],K[(i+1)%4],.09,(.95,.8,.95,.5)[(i+g)%4],.38,VI);
            if not B.loin: [B.barre((c[0]-k-.1,c[1]+y,1.12),(c[0]+k+.1,c[1]+y,1.12),(0,0,1),.05,.05,PE,SOMBRE) for y in np.linspace(-k+.3,k-.3,4)[:: 1 if g%2 else 3]]
    B.pres and B.lampes.append((c[0],c[1],z+2.4,(1.7,1.6,1.4),9.,False))
# ---------- les tours du mur ----------
def oriente(n,A):
    """turn of a tower so that its sides look best along the walls"""
    e=lambda g,r_:abs((g-r_+180/n)%(360/n)-180/n);return min((max(e(a,r_/4) for a in A),r_/4) for r_ in range(int(1440/n)))[1]
def facette(n,rot,g): k=round((g-rot)/(360/n))%n;return round((rot+360.*k/n)%360,1)
def tour(B,nom,g=0):
    t=F.TOURS[nom];c,ape,Z,n,top=t['c'],t['ape'],t['Z'],t['n'],t['toit'];i=[1,3,5,7][['se','est','nord','nw'].index(nom)];an=lambda p:math.degrees(math.atan2(p[1]-c[1],p[0]-c[0]));A=[an(F.MUR[i-1]),an(F.MUR[(i+1)%len(F.MUR)])];rot=oriente(n,A);fw=[facette(n,rot,a) for a in A];fc=facette(n,rot,an(F.DON));ep=1.;O=(0.,0.);ouv={}
    for k in range(n):
        a=round((rot+360.*k/n)%360,1);v=ouv.setdefault(a,[])
        if a==fc: v.append((1.4,Z[0],Z[0]+2.4,'p'))
        else: v.append((.3,Z[0]+1.1,Z[0]+2.5,'s'))
        if a in fw: v.append((1.35,Z[1],Z[1]+2.35,'p'))
        elif len(Z)>2 and k%2==g%2: v.append((.34,Z[1]+.9,Z[1]+2.4,'s'))
        elif len(Z)>2: v.append((.95,Z[1]+1.,Z[1]+2.3,'f'))
        for z in Z[2:-1]: v.append((.95,z+.95,z+2.4,'f') if k%2!=g%2 else (.3,z+1.,z+2.4,'s'))
    if top=='ruine': return tour_ruine(B,t,rot,fw,fc,ouv)
    zt=Z[-1];FA=base27.tour_murs(B,O,ape,ep,-4.8,zt,n,rot,ouv,me=PI_,mi=VI,chaine=n<9,bandes=[z-.25 for z in Z[1:]]);base27.anneau(B,O,ape-ep+.02,Z[0],n,rot,0,PV,.3)
    for z in Z[1:]: base27.anneau(B,O,ape-(ep if z<zt else 0)+.02,z,n,rot,1.8,PV if z==zt else W_,.24,W_)
    K=[(0,Z[0])];a=0
    for z in Z[1:]: K+=[(a+315,z),(a+360,z)];a+=360
    base27.colimacon(B,O,.24,1.74,K,m=PV,mb=PI_,noyau=(Z[0],zt+1.05));base27.rond_garde(B,O,1.84,zt,60,300,1.);[base27.rond_garde(B,O,1.84,z,60,300,.95) for z in Z[1:-1]]
    for k,(p,q) in FA.items():      # the battered foot, grass, ivy
        r,L=repere(p,q);d=.55;quad(B,[r.p(-d*.3,-4.8,d),r.p(L+d*.3,-4.8,d),r.p(L,-.6,.02),r.p(0,-.6,.02)],r.z,VI);pied(B,r,L,.0,k,1.3,.45);(k*5+g)%4==0 and lierre(B,r,L/2,Z[1]+1.6,L*.95,4.6,k+g)
    B.pres and [B.lampes.append((1.9*C_(e),1.9*S__(e),z+2.6,(2.2,1.7,1.05),8.,False)) for e,z in zip((1.,3.,5.),Z[:-1])]
    if top=='creneaux': base27.couronne(B,O,ape,zt,n,rot,m=PI_)
    if top=='hourd':        # a gallery of wood that sticks out, under a pointed roof
        e=1.1;A8=base27.facettes(O,ape+e,n,rot);T8=base27.facettes(O,ape-.35,n,rot)
        for k,(p,q) in A8.items():
            r,L=repere(p,q);a_,b_=T8[k];quad(B,[(*a_,zt),(*b_,zt),(*q,zt),(*p,zt)],(0,0,1),W_,bute=True);quad(B,[(*a_,zt-.12),(*b_,zt-.12),(*q,zt-.12),(*p,zt-.12)],(0,0,-1),W_);B.boite(r,0,L,zt-.15,zt+1.05,-.09,0,W_,"YzZ",fil='y');B.bloc(r,0,L,zt-.15,zt+1.05,-.09,0,"YzZ");B.boite(r,0,L,zt+2.05,zt+2.5,-.09,0,W_,"yzZ",fil='y');B.poteau_b=0;u=V3(*p,0);B.barre(u+V3(0,0,zt-.1),u+V3(0,0,zt+2.5),(1,0,0),.18,.18,W_);B.loin or B.barre(V3(*a_,zt-1.6)*V3(1.05,1.05,1),u+V3(0,0,zt-.1),(0,0,1),.14,.14,W_)
        base27.cone_toit(B,O,ape+e,zt+2.45,4.4,n,rot,.35,TL,fleche=True);B.pres and base27.banniere(B,repere(*A8[fc and 1])[0],1.6,zt-1.9,zt+.9,1.,ROUGE,CREME,0,.08)
    if top=='tuiles':       # open arches under a roof of tiles
        A8=base27.facettes(O,ape,n,rot)
        for k,(p,q) in A8.items(): L=math.dist(p,q);l=(L-1.)/2;mp(B,p,q,zt,zt+3.4,.6,[(.5+j*(l+.3)-.1,.5+j*(l+.3)+l-.2,zt+.95,zt+2.9,'f') for j in(0,1)] if k%3 else [(L/2-1.5,L/2+1.5,zt+.95,zt+3.,'f')],PI_,g=k)
        base27.cone_toit(B,O,ape,zt+3.4,3.9,n,rot,.55,TL,fleche=True)
def tour_ruine(B,t,rot,fw,fc,ouv):
    ape,n,Z=t['ape'],t['n'],t['Z'];O=(0.,0.);FA=base27.facettes(O,ape,n,rot);I_=base27.facettes(O,ape-1.,n,rot);H=lambda a:max(1.1,5.6+4.6*C_(rd(a-ht)));ht=fw[0]+((fw[1]-fw[0]+180)%360-180)/2;out=(ht+180)%360
    dalle_poly(B,[FA[k][0] for k in range(n)],Z[0],.5,(),PV,PV,2.)
    for k,(p,q) in FA.items():
        a=round((rot+360.*k/n)%360,1);h=H(a);L=math.dist(p,q);v=[o for o in ouv[a] if o[2]<h-.4];T=[(L/2-w/2,L/2+w/2,u,o,'p' if j=='p' else 's') for w,u,o,j in v];near=any(abs((a-f+180)%360-180)<50 for f in fw)
        h=max(h,9.2) if a in fw else h;mp(B,p,q,-4.8,h-.8,1.,T,PI_,VI,k) if h>2.4 else mp(B,p,q,-4.8,h-.6,1.,[],VI,VI,k);r,_=repere(p,q)
        s=random.Random(k+5);m=4 if B.pres else 2;[(B.boite(r,L*j/m,L*(j+1)/m,h-.8,h-.8+u,-1.,0,PI_,"xXYzZ"),B.bloc(r,L*j/m,L*(j+1)/m,h-.8,h-.8+u,-1.,0,"xXYzZ")) for j in range(m) for u in(s.uniform(.1,1.2),)];quad(B,[r.p(-.2,-4.8,.6),r.p(L+.2,-4.8,.6),r.p(L,-.6,.02),r.p(0,-.6,.02)],r.z,VI);pied(B,r,L,0.,k,1.,.4);k%3==0 and h>5 and lierre(B,r,L/2,h-.6,L,h*.6,k)
    P=[p for k,(p,q) in I_.items() for p in(p,q) if p[0]*C_(rd(ht))+p[1]*S__(rd(ht))>2.2];c,s_=C_(rd(ht)),S__(rd(ht));P=sorted(net(P),key=lambda p:math.atan2(-p[0]*s_+p[1]*c,p[0]*c+p[1]*s_));dalle_poly(B,P,Z[1],.35,(),PV,W_,2.)
    r=R((c*2.5,s_*2.5,Z[1]),N3(V3(-c*6.4,-s_*6.4,-4.8)),(-s_,c,0));r=R(r.o,r.x,N3(np.cross(r.x,V3(0,0,1)))*-1.);bl=math.hypot(6.4,4.8)
    for y0,y1,e in((-1.5,1.7,0.),(1.7,2.5,-1.4)): q=[(*r.p(x,y,0),) for x,y in((0,y0),(bl+e,y0),(bl+e,y1),(0,y1))];quad(B,q,(0,0,1),PV,bute=True);w=[(p[0],p[1],p[2]-.4) for p in q];quad(B,w,(0,0,-1),PI_,bute=True);[quad(B,[q[i],q[j],w[j],w[i]],V3(*q[i])+V3(*q[j])-V3(*q[(i+2)%4])-V3(*q[(j+2)%4]),PI_,bute=True) for i,j in((0,1),(1,2),(2,3),(3,0))]
    pierres(B,-c*8.2,-s_*8.2,-1.6,3.6,3.6,22,.8,4);pierres(B,c*3.4,s_*3.4,.1,1.6,1.6,9,.5,5)
