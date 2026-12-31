"""bat_cf.py : les batiments autour des tribunes. club, internat, gardien, poste : generateur du centre-ville (immeuble) avec nos matieres ; les autres : salle(). py.sh bat_cf.py [vite] [noms]"""
from lib_cf import *
import plan_cf as PC
_s=open(D+'donnees/bat_vt.py',encoding='utf8').read().split('# ---------- la rangee')[0].replace('from lib_vt import *','').replace('import plan_vt as PV_','import plan_cf as PV_').replace("'entrepot_vt_'","'entrepot_cf_'").replace("u=S['usage'] if k else (","u=S['usage'] if k else S['usage0'] if 'usage0' in S else (")
_a="dalle_poly(B,PV_.rc(a-.35,b_+.35,c-.9,d+.35)";assert _s.count(_a)==1
_s=_s.replace(_a,"B.loin or [B.boite(repere((a-o,c),(b_+o,c))[0],*q_,-.12,.03,PE,'xXyYzZ',BL_) for q_ in((1.8,1.84,z,z+2.36),(2.83,3.1,z,z+2.36),(1.84,2.83,z+2.11,z+2.36))];"+_a)      # the frame closes the opening on the leaf (1 m x 2,1 m)
_n=len(re.findall(r"            for x_,s in\(\(T\[0\],-1\),\(T\[1\],1\)\):\n.*\n.*\n",_s));assert _n==1,_n
_s=re.sub(r"            for x_,s in\(\(T\[0\],-1\),\(T\[1\],1\)\):\n.*\n.*\n","            cage(B,T,z,zt,k)\n",_s)
def cage(B,T,z,zt,k):
    """the stair well is a closed room: solid walls on both sides and at the back, one framed opening per floor"""
    a,b_,c,d=T[0]-.07,T[1]+.07,T[2]-1.35,T[3]+.14;m=(EN['ciel'],EN['soleil'],EN['abricot'])[k%3];L=b_-a
    mur_m(B,(a,d),(a,c),z,zt,EN['blanc'],[],.14,k,m);mur_m(B,(b_,c),(b_,d),z,zt,EN['blanc'],[],.14,k,m);mur_m(B,(b_,d),(a,d),z,zt,EN['blanc'],[],.14,k,m);mur_m(B,(a,c),(b_,c),z,zt,EN['blanc'],[(L/2-.75,L/2+.75,z,z+2.35)],.14,k,m)
    B.pres and B.lampes.append(((a+b_)/2,c+.7,zt-.25,(2.6,2.4,2.),7.,False))
exec(_s);EP=.26
_st=dict(volet=None,bs=2,bt=BLEU,ens=[],st=[BLEU,JAUNE])
ST=dict(
 club=dict(_st,m0=EN['ciel'],m=lambda k,i:EN['blanc'],bande=None,t=BL_,tv=BLEU,balc=lambda k,i,j,n:i==0 and j%2==1,mot=['GbGbG','fGf','fff','G','ff'],esc=(5.4,-1.2),sol=PQ_,usage='bureau',usage0='magasin'),
 internat=dict(_st,m0=EN['soleil'],m=lambda k,i:EN['soleil'] if (k+i)%2 else EN['blanc'],bande=None,t=BLEU,tv=ORANGE,balc=lambda k,i,j,n:i in(1,4) and (j+k)%2==0,bs=1,bt=ORANGE,mot=['fff','fffff','ff','ff','fffffff'],esc=(3.6,-3.),sol=PQ_,usage='hotel',usage0='appart',sec=(4,20.)),
 gardien=dict(_st,m0=W_,m=lambda k,i:EN['blanc'],bande=None,t=VERT,tv=VERT,volet=VERT,balc=lambda k,i,j,n:i==0 and j==1,bs=0,bt=VERT,mot=['fbf','ff','fff','ff'],esc=(-3.4,-1.6),sol=PQ_,usage='appart',usage0='appart'),
 poste=dict(_st,m0=EN['blanc'],m=lambda k,i:BD,bande=None,t=SOMBRE,tv=ROUGE,balc=lambda *a:False,bt=ROUGE,mot=['G','GfG','G','fGf'],esc=(-3.2,-2.),sol=PQ_,usage='bureau',usage0='bureau'))
PLUS={}
def salle(n,h,prof,murs,tm,t,sol,ouv,meub,mezz=None,creux=None,toit=BD,verre=False,ens=None,cadres=6.):
    """one tall room: walls with bays, a roof drawn by its profile [(y,z)…] along x, a mezzanine, its furniture. ouv: letters per side (south, east, north, west)"""
    def f(B):
        P=PC.BAT[n]['P'];xs,ys=[p[0] for p in P],[p[1] for p in P];X0,X1,Y0,Y1=min(xs),max(xs),min(ys),max(ys);P=rect(X0,X1,Y0,Y1)
        dalle_poly(B,P,0.,1.2,[creux] if creux else (),sol,BB,2.6);trottoir(B,P,1.8)
        for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
            L=math.dist(p,q);mo=ouv[i];w=L/len(mo);O=[]
            for j,c in enumerate(mo): x=(j+.5)*w;o=dict(d=(x-.8,x+.8,0,2.5),D=(x-1.9,x+1.9,0,3.5),G=(x-w*.42,x+w*.42,.9,h-.7),H=(x-w*.42,x+w*.42,h-1.9,h-.5),V=(x-w*.46,x+w*.46,.25,h-.35)).get(c);o and O.append((*o,c,j))
            if ouv[i]!='O':
                r=mur6(B,p,q,0,h,EP,murs,EN['blanc'],trous=[o[:4] for o in O]);sale2(B,r,L,0,h,i,[o[:4] for o in O]);B.loin or [B.boite(r,a,b_,0,.6,0,.05,BB,"YZ") for a,b_ in zip([0]+[o[1] for o in O if o[2]<.3],[o[0] for o in O if o[2]<.3]+[L]) if b_-a>.1]
                for a,b_,c,e,k,j in O:
                    if k in 'GHV': fen(B,r,(a,b_,c,e),t,False,EP,j,croise=max(1,round((b_-a)/1.3)-1))
                    else: B.loin or [B.boite(r,*q_,-.03,.10,PE,"xXyYZ",t) for q_ in((a-.16,a,0,e+.16),(b_,b_+.16,0,e+.16),(a,b_,e,e+.16))];k=='D' and B.pres and B.boite(r,a,b_,e-.5,e,-.3,-.05,'ind_tole',"xXyYzZ",t)
            else: r,_=repere(p,q)
            B.boite(r,0,L,-1.2,0,-.05,.04,BB,"YZ");B.boite(r,0,L,h-.22,h+.12,-.05,.14,PE,"xXyYZ",t)
            if ens and ens[0]==i: enseigne(B,r,ens[1],L*ens[2],ens[3],ens[4],t)
            if not B.loin and L>9 and i in(1,3): descente(B,r,.5,h-.2)
        # roof: plates along the profile, gables, frames
        A=[(y*(Y1+ (.7 if abs(y)>.99 else 0)),z) for y,z in prof]
        for (ya,za),(yb,zb) in zip(A,A[1:]):
            k_=max(1,round((X1-X0)/6)) if B.pres else 1;n_=V3(0,-(zb-za),yb-ya)
            for k in range(k_): a,c=X0-.6+(X1-X0+1.2)*k/k_,X0-.6+(X1-X0+1.2)*(k+1)/k_;q=[(a,ya,za),(c,ya,za),(c,yb,zb),(a,yb,zb)];quad(B,q,n_,toit,tm,bute=False);quad(B,[(p[0],p[1],p[2]-.14) for p in q],-n_,EN['blanc'] if toit!=VE else VE)
            q=[V3(X0-.6,ya,za),V3(X1+.6,ya,za),V3(X1+.6,yb,zb),V3(X0-.6,yb,zb)];q=q if np.cross(q[1]-q[0],q[2]-q[0])[2]>0 else q[::-1];B.bute(q);B.bute([p-V3(0,0,.14) for p in q[::-1]])
            for x,s in((X0,-1),(X1,1)):
                B.barre((x+s*.62,ya,za-.06),(x+s*.62,yb,zb-.06),(0,0,1),.08,.34,PE,t);a_,b_=max(Y0,min(Y1,ya)),max(Y0,min(Y1,yb))
                if b_-a_>.05 and max(za,zb)>h+.05: g=[(x,a_,h),(x,b_,h),(x,b_,max(h,zb-.1)),(x,a_,max(h,za-.1))];g=net(g);len(g)>2 and (quad(B,g,(s,0,0),murs if not verre else VE,bute=True),quad(B,[(x-s*.1,*p[1:]) for p in g],(-s,0,0),EN['blanc'] if not verre else VE,bute=True))
            if B.pres or B.moyen: [B.barre((x,ya,za-.32),(x,yb,zb-.32),(0,0,1),.16,.34,W_ if murs is W_ or n in('gymnase','foot5','dojo') else PE,BL_) for x in np.linspace(X0+.4,X1-.4,max(2,round((X1-X0)/cadres)+1))]
        [B.barre((X0-.6,y,z-.06),(X1+.6,y,z-.06),(0,0,1),.08,.34,PE,t) for y,z in(A[0],A[-1])]
        if ouv[0]=='O' or ouv[2]=='O': [(bx(B,SOL,x-.15,x+.15,y-.15,y+.15,0,h,W_,"xXyY",0,True)) for i,y in((0,Y0+.2),(2,Y1-.2)) if ouv[i]=='O' for x in np.linspace(X0+.3,X1-.3,7)]
        if mezz:
            x0,x1,y0,y1,z,xe,d=mezz;dalle_poly(B,rect(x0,x1,y0,y1),z,.24,(),PQ_,EN['blanc'],2.6);[bx(B,SOL,x-.13,x+.13,y0+.1,y0+.36,0,z-.24,PE,"xXyY",t,True) for x in np.linspace(x0+.4,x1-.4,5)];L_=z*1.35;ya=y0-.75;xa_,xb_=sorted((xe-d*.3,xe+d*(L_+1.5)));mur_m(B,(xa_,y0),(xb_,y0),0,z-.24,EN['soleil'],[],.14,1,EN['blanc']);B.escalier((xe,ya,0),(d,0),L_,z,1.4,t,SOMBRE,marche=.18);xf=xe+d*L_;u,v=sorted((xf-d*.05,xf+d*1.5));B.tablier(u,y0-1.5,v,y0+.02,z,LM,.14,SOMBRE);garde(B,[(xf+d*1.45,y0,z),(xf+d*1.45,y0-1.45,z),(xf,y0-1.45,z)],1.05,t,plinthe=False);[garde(B,[(a,y0+.08,z),(b_,y0+.08,z)],1.05,t) for a,b_ in((x0,u),(v,x1)) if b_-a>.3]
        meub(B,X0,X1,Y0,Y1);B.dedans.append((X0,Y0,X1,Y1,-.1 if not creux else -1.8,h));B.pres and [B.lampes.append((x,0,h-.6,(1.9,1.75,1.5),11.,False)) for x in np.linspace(X0+4,X1-4,3)]
    return f
arcp=lambda h,H,n=8:[(math.sin(math.radians(-90+180*i/n)),h+(H-h)*math.cos(math.radians(-90+180*i/n))**.8) for i in range(n+1)]
def panier(B,x,y,s): bx(B,SOL,x-s*1.5-.2,x-s*1.5+.2,y-.5,y+.5,0,.5,PE,"xXyYZ",BLEU,True);B.barre((x-s*1.5,y,.4),(x-s*1.4,y,3.3),(0,1,0),.18,.18,PE,BLEU);B.barre((x-s*1.4,y,3.25),(x,y,3.3),(0,0,1),.14,.14,PE,BLEU);bx(B,SOL,x-.03,x+.03,y-.9,y+.9,2.9,3.95,PE,"xXyYzZ",BL_,True);B.loin or (bx(B,SOL,x+s*.04-.005,x+s*.04+.005,y-.3,y+.3,3.05,3.5,PE,"xX",ROUGE),B.tube([(x+s*.27+.23*math.cos(a),y+.23*math.sin(a),3.05) for a in np.linspace(0,6.283,13)],.02,PE,5,ORANGE))
def m_gym(B,X0,X1,Y0,Y1):
    z=.012;ligne_(B,[(-10.5,-8.6),(10.5,-8.6),(10.5,3.4),(-10.5,3.4),(-10.5,-8.6)],z);ligne_(B,[(0,-8.6),(0,3.4)],z);ligne_(B,arc_(0,-2.6,1.8,0,360,24),z);[(ligne_(B,arc_(s*9.2,-2.6,5.4,90 if s>0 else -90,270 if s>0 else 90),z),quad(B,[(s*6.,-4.6,z-.004),(s*10.45,-4.6,z-.004),(s*10.45,-.6,z-.004),(s*6.,-.6,z-.004)],(0,0,1),PE,CIELP),panier(B,s*9.3,-2.6,-s)) for s in(-1,1)]
    for k in range(5): x=-12.8+k*2.6;[bx(B,SOL,x-1.05,x+1.05,-10.72,-10.62,h,h+.05,W_,"xXyYzZ") for h in np.arange(.3,2.8,.28)];[bx(B,SOL,u-.05,u+.05,-10.74,-10.60,0,2.8,W_,"xXY") for u in(x-1.05,x+1.05)];B.bloc(SOL,x-1.05,x+1.05,-10.74,-10.6,0,2.8)
    [bx(B,SOL,-12+k*3.,-9.6+k*3.,3.9+j*.7,4.6+j*.7,0,.42*(j+1),W_,"xXyZ",0,True) for j in range(3) for k in range(3)];bx(B,SOL,8.,11.6,8.,10.3,0,.5,'ind_toile',"xXyYZ",BLEU,True);bx(B,SOL,8.3,11.3,8.2,10.1,.5,.9,'ind_toile',"xXyYZ",ROUGE,True);[velo_(B,-12+i*1.6,9.2,4.4,90,(ROUGE,CIELP,JPALE,VERT)[i%4]) for i in range(5)];[muscu(B,x,8.8,4.4,0,t) for x,t in((-2.,BLEU),(1.4,ORANGE),(4.8,VERT))];bar(B,11.,8.2,4.4,0,CIELP,4.5);B.pres and [ballon(B,3.2+i*.3,4.6,0,.13) for i in range(5)]
def tondeuse(B,x,y,z,a,t):
    r=sols(x,y,z,a);bx(B,r,-1.,.2,-.45,.45,.45,.75,PE,"xXyYZ",t,True);bx(B,r,.25,1.15,-.38,.38,.45,1.0,PE,"xXyYZ",t,True);bx(B,r,-.6,-.1,-.26,.26,.75,.9,'ind_toile',"xXyYZ",SOMBRE);bx(B,r,-.68,-.56,-.26,.26,.9,1.4,'ind_toile',"xXyYZ",SOMBRE);bx(B,r,-.5,.6,-.7,.7,.12,.36,PE,"xXyYzZ",JAUNE);B.tube([r.p(.2,0,.95),r.p(.0,0,1.25)],.02,PE,5,NOIR)
    for u,v,q in((-.75,.5,.38),(-.75,-.5,.38),(.85,.46,.26),(.85,-.46,.26)): B.tube([r.p(u,v-.12,q),r.p(u,v+.12,q)],q,PE,14 if B.pres else 7,NOIR,True);B.pres and B.tube([r.p(u,v-.13,q),r.p(u,v+.13,q)],q*.5,PE,8,BL_,True)
def rouleaux(B,x,y,z,a,n=3,L=1.3):
    """turf rolls on a pallet, stacked in a pyramid"""
    r=sols(x,y,z,a);palette(B,*r.p(0,0,0)[:2],z,a);R_=.24;[(B.tube([r.p((i-(n-j-1)/2)*2*R_,-L/2,.16+R_+j*.42),r.p((i-(n-j-1)/2)*2*R_,L/2,.16+R_+j*.42)],R_,GZ if 1 else PE,12 if B.pres else 6,0,True)) for j in range(n) for i in range(n-j)];B.bloc(r,-n*R_,n*R_,-L/2,L/2,0,.3+n*.42,"xXyYZ")
def etabli(B,x,y,z,a,t,L=3.):
    r=sols(x,y,z,a);bx(B,r,-L/2,L/2,-.38,.38,.82,.9,W_,"xXyYzZ");B.bloc(r,-L/2,L/2,-.38,.38,0,.9,"xXyYZ");[bx(B,r,u-.05,u+.05,v-.05,v+.05,0,.82,PE,"xXyY",t) for u in(-L/2+.1,L/2-.1) for v in(-.3,.3)];bx(B,r,L/2-.9,L/2-.2,-.3,.3,.1,.8,PE,"xXyYZ",ROUGE);bx(B,r,-L/2,L/2,.38,.42,.9,1.9,PY,"yYXxZ");B.pres and [bx(B,r,-L/2+.2+i*.3,-L/2+.26+i*.3,.34,.38,1.2+.1*(i%3),1.65,PE,"xXyYzZ",(GRIS,ROUGE,ORANGE,BLEU)[i%4]) for i in range(int(L/.3)-1)];bx(B,r,-.8,-.4,-.15,.2,.9,1.12,PE,"xXyYZ",BLEU)
def m_halle(B,X0,X1,Y0,Y1):
    [tondeuse(B,x,y,0,a,t) for x,y,a,t in((-11.,-4.,80,VERT),(-8.,-4.6,95,ROUGE),(8.,2.,-20,ORANGE))];[rouleaux(B,x,y,0,a) for x,y,a in((-1.,-6.4,0),(1.8,-6.2,8),(12.6,-5.6,90))];etabli(B,-6.,3.6,0,0,BLEU,3.6);etabli(B,4.,7.8,0,0,VERT,3.);[bidon(B,x,y,0,c) for x,y,c in((13.6,1.,'bleu'),(13.7,1.7,'orange'),(13.,1.4,'vert'))];but(B,11.4,6.6,0,180,3.,2.,1.);[tab(B,x,7.,2.9,a,t) for x,a,t in((-9.,5,ORANGE),)];bureau(B,-12.4,6.4,2.9,90,BLEU);[bx(B,SOL,u,u+1.,7.4,8.4,2.9,3.7,W_,"xXyYZ",0,True) for u in(-5.4,-4.2)];canape(B,-1.8,7.9,2.9,0,VERT)
    B.pres and [B.tour((x,-7.9,0),[(.2,0),(.2,.04),(.13,.05),(.05,.62),(0,.64)],PE,8,ORANGE) for x in(4.,4.5,5.1)]
def m_piscine(B,X0,X1,Y0,Y1):
    T=(-5.,3.,-8.,4.);z=-1.5;quad(B,[(T[0],T[2],z),(T[1],T[2],z),(T[1],T[3],z),(T[0],T[3],z)],(0,0,1),CA,0,bute=True);[(quad(B,[(*p,z),(*q,z),(*q,0),(*p,0)],n_,CA,0,bute=True),B.barre((*p,.03),(*q,.03),(0,0,1),.3,.1,PE,CIELP)) for p,q,n_ in(((T[0],T[2]),(T[1],T[2]),(0,1,0)),((T[1],T[2]),(T[1],T[3]),(-1,0,0)),((T[1],T[3]),(T[0],T[3]),(0,-1,0)),((T[0],T[3]),(T[0],T[2]),(1,0,0)))]
    bx(B,SOL,T[0]-.2,T[1]+.2,T[2]-.2,T[3]+.2,-2.3,-.32,BB,'xXyY')      # the shell of the pool goes down into the ground
    [bx(B,SOL,-5.+.0,-3.4,-8.+.3*k,-7.7+.3*k,z,-.19*(k+1)+.0,CA,"xXyYZ",0,True) for k in range(7)];[bx(B,SOL,1.4,3.,4.-.3*(k+1),4.-.3*k,z,-.19*(k+1),CA,"xXyYZ",0,True) for k in range(7)];[ligne_(B,[(x,-7.4),(x,3.4)],z+.01,.2,BLEU) for x in(-3.,-1.,1.)];bx(B,SOL,-1.6,.2,-.4,.4,z,z+.9,CA,"xXyYZ",0,True)
    [B.tube([(u,v,-.4),(u,v,.95),(u,v+s*.5,.95),(u,v+s*.5,-.6)],.03,PE,6,GRIS) for u in(-3.2,1.2) for v,s in((-8.2 if u<0 else 4.2,1 if u<0 else -1),)];[massage(B,6.8,y,0,90,t) for y,t in((-9.,CIELP),(-6.4,VERT),(-3.8,ORANGE))];[(bx(B,SOL,5.2,8.6,y-.04,y+.04,.2,2.2,'ind_toile',"yYXxZ",BL_)) for y in(-7.7,-5.1)];[velo_(B,6.8,y,0,180,t) for y,t in((3.,ROUGE),(5.,BLEU))];casier(B,-1.,11.5,0,0,CIELP,8);[bx(B,SOL,-8.4,-7.6,y,y+1.9,.25,.36,'ind_toile',"xXyYzZ",(JPALE,CIELP,ROSE)[i],True) for i,y in enumerate((-9.,-5.,-1.))];bar(B,4.,9.6,3.4,0,VERT,5.);[pots(B,x,y,0,i,1.5,0,1.2) for i,(x,y) in enumerate(((-7.6,3.6),(4.4,-11.),(-7.8,-11.2)))];tab(B,-5.4,9.2,3.4,10,ORANGE);canape(B,-1.,11.2,3.4,0,CIELP)
def m_dojo(B,X0,X1,Y0,Y1):
    tatami(B,-7.,7.,-5.6,2.4,.0,ROUGE,CIELP);[(B.tube([(x,4.4,4.6),(x,4.4,2.1)],.02,PE,4,GRIS),B.tube([(x,4.4,.7),(x,4.4,2.1)],.2,'ind_toile',10,t,True),B.bloc(SOL,x-.18,x+.18,4.2,4.6,.7,2.1,"xXyY")) for x,t in((.6,ROUGE),(2.4,ORANGE),(4.2,BLEU))];[bx(B,SOL,-10.4,-9.9,y,y+2.6,0,.45,W_,"xXyYZ",0,True) for y in(-6.,-2.8,.4)];casier(B,3.2,7.5,0,0,ORANGE,7);casier(B,9.6,7.4,0,0,BLEU,3) if 0 else None;[muscu(B,9.2,y,0,90,t) for y,t in((-5.6,ROUGE),(-2.6,JPALE))];f=R((-10.7,-1.,0),(0,-1,0),(0,0,1));f=R((X0+.28,0.,0),(0,1,0),(0,0,1));ec(B,f,'blason2',0,3.,1.7);[bx(B,SOL,x-.8,x+.8,6.6,7.5,2.8,3.2,'ind_toile',"xXyYZ",t,True) for x,t in((-9.,BLEU),(-6.8,ROUGE))]
def m_foot5(B,X0,X1,Y0,Y1):
    [quad(B,[(X0+2+(X1-X0-4)*i/8,-6.4,.02),(X0+2+(X1-X0-4)*(i+1)/8,-6.4,.02),(X0+2+(X1-X0-4)*(i+1)/8,4.4,.02),(X0+2+(X1-X0-4)*i/8,4.4,.02)],(0,0,1),GZ,(0,VTENDRE)[i%2]) for i in range(8)];a,b_=X0+2,X1-2;ligne_(B,[(a,-6.4),(b_,-6.4),(b_,4.4),(a,4.4),(a,-6.4)],.035);ligne_(B,[(0,-6.4),(0,4.4)],.035);ligne_(B,arc_(0,-1,2.,0,360,24),.035);[ligne_(B,arc_(s*(b_),-1,4.,90 if s>0 else -90,270 if s>0 else 90),.035) for s in(-1,1)];but(B,b_-.1,-1.,0,-90,3.,2.,1.);but(B,a+.1,-1.,0,90,3.,2.,1.)
    for y,G_ in((-6.6,[(X0+2,-4),(-1,6),(9,X1-2)]),(4.6,[(X0+2,-8),(-5,2),(5,X1-2)])):
        for i,(u,v) in enumerate(G_): bx(B,SOL,u,v,y-.06,y+.06,0,1.05,PE,"xXyYZ",(BLEU,JAUNE,VERT)[i],True);[ec(B,R(((u+v)/2,y+s*.06,0),(-s,0,0),(0,0,1)),'pub%d'%((i+(s>0)*3)%6),0,.56,min(v-u-.3,6.4),.8,.01) for s in(-1,1)]
    [bx(B,SOL,-10+k*7.,-5+k*7.,5.4+j*.75,6.2+j*.75,0,.42*(j+1),W_,"xXyZ",0,True) for j in range(3) for k in range(3)];bar(B,12.,6.,0,0,VERT,4.) if 0 else None
def m_serre(B,X0,X1,Y0,Y1):
    for y in(-2.6,.2,3.):
        for k in range(4):
            x=-10.+k*6.3+(.6 if y>0 else 0);bx(B,SOL,x-2.1,x+2.1,y-.75,y+.75,.72,.92,W_,"xXyYz",0,True);bx(B,SOL,x-2.,x+2.,y-.68,y+.68,.90,.98,GZ,"xXyYZ",(0,VTENDRE,0)[(k+int(y))%3]);B.bloc(SOL,x-2.1,x+2.1,y-.75,y+.75,0,.95,"xXyYZ");[bx(B,SOL,u-.05,u+.05,v-.05,v+.05,0,.72,PE,"xXyY",BL_) for u in(x-1.9,x+1.9) for v in(y-.6,y+.6)]
    B.loin or [B.tube([(X0+.5,y,2.7),(X1-.5,y,2.7)],.03,PE,5,CIELP) for y in(-2.6,.2,3.)]
def m_guing(B,X0,X1,Y0,Y1): bar(B,3.,3.8,0,0,ORANGE,6.,'guinguette');[tab(B,x,y,0,a,t) for x,y,a,t in((-5.6,-3.,10,JPALE),(-1.4,-3.2,-12,ROUGE),(3.4,-3.4,5,CIELP),(-5.8,1.,20,VERT))];cuisine(B,-6.,5.2,0,0,ROUGE);banc(B,7.6,-3.,0,90)
def terrasse_(B,X0,X1,Y0,Y1,z,t,xe,cote=1):
    """a flat roof one can live on: rail, outside stairs, pergola with cloth"""
    e=xe;garde(B,[(e-.75,Y1+.0,z),(X0,Y1,z),(X0,Y0,z),(X1,Y0,z),(X1,Y1,z),(e+.75,Y1,z)],1.05,t);L_=z*1.35;B.escalier((e+.75+L_-.0,Y1+.85,0),(-1,0),L_,z,1.4,t,SOMBRE,marche=.18);B.tablier(e-.8,Y1-.05,e+.8,Y1+1.6,z,LM,.14,SOMBRE);garde(B,[(e-.75,Y1,z),(e-.75,Y1+1.55,z),(e+.75,Y1+1.55,z)],1.05,t,plinthe=False);[B.tube([(e+s*.7,Y1+1.5,0),(e+s*.7,Y1+1.5,z)],.05,PE,6,t) for s in(-1,1)]
    a,b_,c,d=X0+1.,X0+8.,Y0+1.,Y0+5.5;[bx(B,SOL,x-.08,x+.08,y-.08,y+.08,z,z+2.5,W_,"xXyY",0,True) for x in(a,(a+b_)/2,b_) for y in(c,d)];[bx(B,SOL,a-.3,b_+.3,y-.06,y+.06,z+2.5,z+2.66,W_,"xXyYzZ") for y in(c,d)];B.loin or [bx(B,SOL,x-.04,x+.04,c-.4,d+.4,z+2.66,z+2.78,W_,"xXyYzZ") for x in np.arange(a,b_+.1,.7)];[quad(B,[(x,c,z+2.8),(x+1.1,c,z+2.8),(x+1.1,d,z+2.8),(x,d,z+2.8)],(0,0,s),'ind_toile',(t,BL_)[i%2]) for i,x in enumerate(np.arange(a,b_-1.,1.4)) for s in(-1,1)]
    [tab(B,x,y,z,g,k) for x,y,g,k in((a+2.,(c+d)/2,10,ORANGE),(a+5.2,(c+d)/2,-15,CIELP),(X1-2.6,Y0+2.2,30,JPALE))];[pots(B,x,y,z,i,1.3,0,1.6) for i,(x,y) in enumerate(((X1-1.4,Y1-1.),(X0+1.4,Y1-.8),(0.,Y0+.7)))]
def plate(f,z,t,xe):
    def g(B): f(B);q=[];P=None;X0,X1,Y0,Y1=g.b;terrasse_(B,X0,X1,Y0,Y1,z,t,xe)
    return g
def chaud(B,X0,X1,Y0,Y1):
    [(B.tube([(x,3.6,1.3),(x,-1.2,1.3)],1.05,PE,16 if B.pres else 8,t,True),B.bloc(SOL,x-.9,x+.9,-1.2,3.6,0,2.3,"xXyYZ"),[bx(B,SOL,x-.8,x+.8,y-.12,y+.12,0,.5,BB,"xXyYZ") for y in(-.6,3.)],B.tube([(x,1.,2.3),(x,1.,3.4),(4.6,1.,3.4)],.12,PE,8,GRIS)) for x,t in((-3.8,ORANGE),(-.4,CIELP))];B.tour((4.9,5.2,0),[(.95,-1.),(.95,.6),(.85,.7),(.62,14.4),(.74,14.5),(.74,15.),(.5,15.)],MQ,14 if B.pres else 8,0);B.bloc(SOL,4.2,5.6,4.5,5.9,0,14.,"xXyY");etabli(B,3.4,-5.8,0,180,VERT,3.);coffret(B,R((X1-.27,-2.,0),(0,-1,0),(0,0,1)),0,1.4)
def scene(B):
    """concert stage being put up: deck on legs, back wall of cloth on scaffold, side towers, roof truss half raised"""
    z=1.5;B.tablier(-12,-5,12,5.4,z,LM,.16,SOMBRE);bx(B,SOL,-12,12,-5.02,-4.98,0,z-.1,'ind_toile',"yY",BLEU,True);[bx(B,SOL,x-.02,x+.02,-5,5.4,0,z-.1,'ind_toile',"xX",BLEU,True) for x in(-12,12)];bx(B,SOL,-12,12,5.38,5.42,0,z-.1,PY,"yY",0,True)
    for x in np.linspace(-12,12,9):
        for y in(4.4,5.4): B.tube([(x,y,0),(x,y,8.4)],.05,PE,5,GRIS)
    [[B.tube([(-12,y,h),(12,y,h)],.035,PE,4,GRIS) for y in(4.4,5.4)] for h in(3.3,5.2,7.1,8.4)];[bx(B,SOL,-12,12,4.5,5.3,h-.05,h,W_,"yYzZxX") for h in(5.2,)]
    for i in range(6): x=-12+4*i;t=(BLEU,JAUNE,CIELP,BLEU,ORANGE,CIELP)[i];[quad(B,[(x+.05,4.34+(.02 if s>0 else 0),1.6),(x+3.95,4.34+(.02 if s>0 else 0),1.6),(x+3.95,4.34+(.02 if s>0 else 0),8.3),(x+.05,4.34+(.02 if s>0 else 0),8.3)],(0,s,0),'ind_toile',t) for s in(-1,1)]
    B.bloc(SOL,-12,12,4.3,5.4,z,8.4);ec(B,R((0,4.33,0),(1,0,0),(0,0,1)),'ecran',0,5.3,7.6,dz=.03);ec(B,R((0,5.46,0),(-1,0,0),(0,0,1)),'stade',0,5.6,15.,dz=.03);[ec(B,R((s*9.4,4.33,0),(1,0,0),(0,0,1)),'gala',0,4.9,3.,dz=.03) for s in(-1,1)]
    for s in(-1,1):       # towers of loudspeakers and truss legs
        for y in(-4.2,3.6):
            [B.tube([(s*11.2+a,y+c,z),(s*11.2+a,y+c,9.4)],.04,PE,5,BL_) for a in(-.3,.3) for c in(-.3,.3)];B.bloc(SOL,s*11.2-.3,s*11.2+.3,y-.3,y+.3,z,9.4,"xXyY");B.pres and [B.tube([(s*11.2-.3,y+c,z+.8*k),(s*11.2+.3,y+c,z+.8*k+.8)],.02,PE,4,BL_) for k in range(9) for c in(-.3,.3)]
        [bx(B,SOL,s*13.6-1.1,s*13.6+1.1,-4.4,-3.2,1.1*k,1.1*k+1.06,PE,"xXyYZ",(SOMBRE,GRIS)[k%2],True) for k in range(4)];B.pres and [B.tour((s*13.6+u,-4.42,1.1*k+.55),[(0,0)],PE,10,NOIR) for k in() for u in()]
        if B.pres: [B.tube([(s*13.6+u,-4.40,1.1*k+.54),(s*13.6+u,-4.46,1.1*k+.54)],.38,PE,14,NOIR,True) for k in range(4) for u in(-.52,.52)]
    for y in(-4.2,3.6): [B.tube([(-11.2,y+c,9.2+d),(11.2,y+c,9.2+d)],.04,PE,5,BL_) for c in(-.25,.25) for d in(0,.5)];B.pres and [B.tube([(-11.2+.8*k,y-.25,9.2),(-10.8+.8*k,y-.25,9.7),(-10.4+.8*k,y-.25,9.2)],.02,PE,4,BL_) for k in range(27)]
    for s in(-1,1): [B.tube([(s*11.2,-4.2,9.2+d),(s*11.2,3.6,9.2+d)],.04,PE,5,BL_) for d in(0,.5)]
    if not B.loin: [(B.tube([(-10+2.5*k,-4.2,9.15),(-10+2.5*k,-4.35,8.75)],.16,PE,8,(ROUGE,JAUNE,CIELP)[k%3],True)) for k in range(9)]
    [bx(B,SOL,x-.6,x+.6,y-.35,y+.35,z,z+h,PE,"xXyYZ",t,True) for x,y,h,t in((-6.,2.6,.9,SOMBRE),(-4.6,2.7,1.3,BLEU),(6.4,2.4,1.,ORANGE),(7.8,2.8,.7,GRIS))];bx(B,SOL,-1.6,1.6,.9,3.2,z,z+.6,PY,"xXyYZ",0,True)
    if B.pres: B.tube([(-.5,1.5,2.65),(-.5,2.1,2.65)],.36,PE,14,ROUGE,True);[B.tour((x,1.7,2.1),[(.2,0),(.2,.3),(0,.3)],PE,12,BL_) for x in(-1.2,.3)]
    for x in(-9.,9.): [bx(B,SOL,x-.8,x+.8,-5.-.3*(k+1),-5.-.3*k,0,z-.1875*(k+1),PY,"xXyYZ",0,True) for k in range(7)]
    [bx(B,SOL,-11.8+.0,-10.2,5.42+.3*k,5.42+.3*(k+1),0,z-.1875*(k+1),PY,"xXyYZ",0,True) for k in range(7)];B.dedans.append((-12,-5,12,5.4,-.1,z-.2))
def regie(B):
    [B.tube([(x,y,-.2),(x,y,5.4)],.06,PE,6,GRIS) for x in(-3.2,0,3.2) for y in(-2.4,2.4)];[(dalle_poly(B,rect(-3.4,3.4,-2.6,2.6),z,.14,(),PY,PY,3.),garde(B,[(1.6,-2.5,z),(3.3,-2.5,z),(3.3,2.5,z),(-3.3,2.5,z),(-3.3,-2.5,z),(-.7,-2.5,z)],1.05,JAUNE)) for z in(2.8,)];quad(B,[(-3.6,-2.8,5.2),(3.6,-2.8,5.2),(3.6,0,6.1),(-3.6,0,6.1)],(0,-.3,1),'ind_toile',BLEU,bute=True);quad(B,[(-3.6,0,6.1),(3.6,0,6.1),(3.6,2.8,5.2),(-3.6,2.8,5.2)],(0,.3,1),'ind_toile',JAUNE,bute=True);quad(B,[(-3.6,-2.8,5.18),(3.6,-2.8,5.18),(3.6,2.8,5.18),(-3.6,2.8,5.18)],(0,0,-1),'ind_toile',BL_)
    [bx(B,SOL,x-.03,x+.03,-2.5,2.5,.1,2.5,'ind_toile',"xX",(BLEU,JAUNE)[x>0],True) for x in(-3.3,3.3)];ec(B,R((3.34,0,0),(0,1,0),(0,0,1)),'pub4',0,1.5,4.6);ec(B,R((-3.34,0,0),(0,-1,0),(0,0,1)),'pub0',0,1.5,4.6);B.escalier((4.6,-3.35,0),(-1,0),3.8,2.8,1.3,JAUNE,SOMBRE,marche=.2);B.tablier(-.75,-4.05,.85,-2.55,2.8,LM,.12,SOMBRE);garde(B,[(-.7,-2.6,2.8),(-.7,-4.,2.8),(.8,-4.,2.8)],1.05,JAUNE,plinthe=False);[bx(B,SOL,x-.7,x+.7,.9,1.7,2.8,3.75,PE,"xXyYZ",t,True) for x,t in((-1.6,SOMBRE),(1.4,GRIS))];B.pres and [bx(B,SOL,x-.6,x+.6,1.0,1.6,3.75,3.8,PE,"Z",c) for x,c in((-1.6,CIELP),(1.4,JPALE))];[bx(B,SOL,x-.6,x+.6,-.4,.4,0,h,PE,"xXyYZ",t,True) for x,h,t in((-2.2,1.2,ORANGE),(2.,.9,BLEU))]
def mat(B):
    """floodlight mast: lattice, stairs to a nest at 10.5 m, a big frame of lamps at 25 m"""
    bx(B,SOL,-1.7,1.7,-3.4,-.4,-.9,.5,BB,"xXyYZ",0,True);Z=[0,3.5,7.,10.5];pose(B,lambda q:tour_esc(q,Z,.0,4.8,1.4,JAUNE),0,-.3,0,0)
    w=lambda z:1.35-.03*z;c=lambda z:[(s*w(z),-1.9+q*w(z)) for s,q in((-1,-1),(1,-1),(1,1),(-1,1))];H=[.5]+list(np.arange(3.,25.1,2.75))
    for a,b_ in zip(c(.5),c(25.)): B.tube([(*a,.4),(*b_,25.)],.09,PE,6,BL_);B.bloc(SOL,a[0]-.1,a[0]+.1,a[1]-.1,a[1]+.1,0,10.,"xXyY")
    for z,z2 in zip(H,H[1:]):
        P,Q=c(z),c(z2)
        for i in range(4): B.loin or (B.tube([(*P[i],z),(*Q[(i+1)%4],z2)],.045,PE,4,BL_),B.tube([(*Q[i],z2),(*Q[(i+1)%4],z2)],.045,PE,4,BL_),B.pres and B.tube([(*P[(i+1)%4],z),(*Q[i],z2)],.045,PE,4,BL_))
    dalle_poly(B,rect(-2.,3.55,-3.8,-.24),10.5,.14,(),LM,LM,3.);garde(B,[(2.35,-.3,10.5),(-1.95,-.3,10.5),(-1.95,-3.75,10.5),(3.5,-3.75,10.5),(3.5,-.3,10.5)],1.05,JAUNE);f=R((0,-2.2,25.),(1,0,0),N3(V3(0,.25,1)));B.boite(f,-3.4,3.4,-.2,4.,-.3,-.1,PE,"xXyYzZ",GRIS);n,m=(6,4)
    [B.boite(f,-3.3+i*1.12,-2.3+i*1.12,.0+j*1.,.86+j*1.,-.1,.16,PE,"xXyYZ" if B.pres else "Z",BL_) for i in range(n) for j in range(m)];B.pres and [B.boite(f,-3.2+i*1.12,-2.4+i*1.12,.08+j*1.,.78+j*1.,.16,.18,PE,"Z",JPALE) for i in range(n) for j in range(m)]
BA_=PC.BAT;bb=lambda n:(min(p[0] for p in BA_[n]['P']),max(p[0] for p in BA_[n]['P']),min(p[1] for p in BA_[n]['P']),max(p[1] for p in BA_[n]['P']))
guing=plate(salle('guinguette',3.3,[(-.989,3.4),(.989,3.4)],W_,0,ORANGE,PQ_,['VdVV','Gd','fVd'.replace('f','V'),'GG'],m_guing,toit=W_,ens=(0,'guinguette',.42,2.9,4.6)),3.4,ORANGE,-3.);guing.b=bb('guinguette')
FB={**{n:immeuble(n) for n in ST},
 'gymnase':salle('gymnase',6.6,arcp(6.7,9.6),EN['ciel'],0,BLEU,PQ_,['HHDHH','dHH','HdHHdH','HHd'],m_gym,mezz=(-14.7,14.7,6.6,10.7,4.4,-8.,1),ens=(0,'gymnase',.17,4.3,6.)),
 'halle_t':salle('halle_t',5.0,[(-1,5.1),(-.45,7.2),(-.44,5.6),(.12,7.4),(.13,5.7),(1,7.6)],BD,0,ORANGE,MS,['DHD','HdH','HHdHH','HDH'],m_halle,mezz=(-14.7,-.6,5.2,8.7,2.9,-7.6,1),ens=(0,'atelier',.5,4.1,7.)),
 'piscine':salle('piscine',6.4,[(-1,6.5),(-.2,7.9),(1,6.7)],EN['blanc'],0,VERT,CA,['VDV','VVVVd','VdV','dVVVV'],m_piscine,mezz=(-8.7,8.7,7.9,11.7,3.4,-6.2,1),creux=(-5.,3.,-8.,4.),ens=(1,'soins',.5,5.95,5.)),
 'dojo':salle('dojo',4.6,[(-1.1,4.3),(-.6,5.4),(0,7.8),(.6,5.4),(1.1,4.3)],W_,VERT,BL_,PQ_,['GDG','GG','GdGd','dG'],m_dojo,mezz=(-10.7,-1.5,5.,7.7,2.8,-8.4,1),toit='ind_tole',ens=(0,'dojo',.2,3.95,4.)),
 'foot5':salle('foot5',3.4,arcp(3.5,7.4),W_,JPALE,VERT,PIS,['O','GdG','O','GdG'],m_foot5,toit='ind_toile',ens=(1,'foot5',.5,3.02,5.),cadres=5.),
 'serre':salle('serre',2.9,[(-1,3.),(0,4.7),(1,3.)],EN['blanc'],0,BL_,PV,['VVdVV','d','VVVdVV','d'],m_serre,toit=VE,verre=True,cadres=2.6),
 'guinguette':guing,
 'chaufferie':salle('chaufferie',5.2,[(-1,5.3),(1,6.6)],MQ,0,JAUNE,MS,['GdG','GG','GDG','dG'],chaud,mezz=(-6.7,2.,5.,6.7,2.9,-4.6,1)),
 'scene':scene,'regie':regie,'mat_n':mat,'mat_s':mat}
if __name__=='__main__':
    v='vite' in sys.argv
    for n in [a for a in sys.argv[1:] if a!='vite'] or FB:
        nm='entrepot_cf_'+n
        try: BATT.pop(nm,None);P=Paquet();fab(P,nm,FB[n],4 if v else 14);nm in BATT and P.assets[nm].update(battants=BATT[nm][:1]);nm in BATT and fab(P,'tf_porte',KIT['tf_porte'],8);ecrit(P,nm)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-700:],flush=True)
