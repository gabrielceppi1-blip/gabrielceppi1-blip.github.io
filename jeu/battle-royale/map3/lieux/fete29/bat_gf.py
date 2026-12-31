"""bat_gf.py : les batiments autour des tribunes. club, internat, gardien, poste : generateur du centre-ville (immeuble) avec nos matieres ; les autres : salle(). py.sh bat_gf.py [vite] [noms]"""
from lib2 import *
import plan_gf as PC,os,json
sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/batir/donnees')
import facade as FK      # le kit de facades (FA est pris : devanture de lib2)
cheval=VR.cheval
_s=open(D+'donnees/bat_vt.py',encoding='utf8').read().split('# ---------- la rangee')[0].replace('from lib_vt import *','').replace('import plan_vt as PV_','import plan_gf as PV_').replace("'entrepot_vt_'","'entrepot_gf_'").replace("u=S['usage'] if k else (","u=S['usage'] if k else S['usage0'] if 'usage0' in S else (")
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
_st=dict(volet=None,bs=2,bt=ROUGE,ens=[],st=[ROUGE,JAUNE])
ST=dict(
 direction=dict(_st,m0=EN['ciel'],m=lambda k,i:EN['blanc'] if k%2 else EN['soleil'],bande=None,t=BL_,tv=ROUGE,balc=lambda k,i,j,n:i==0 and j%2==1,mot=['fbf','fff','ff','ff','fff'],esc=(3.0,-1.6),sol=PQ_,usage='bureau',usage0='bureau'),
 gaufre=dict(_st,m0=EN['abricot'],m=lambda k,i:EN['blanc'],bande=None,t=BL_,tv=ROUGE,balc=lambda k,i,j,n:i==0 and j==1,mot=['GbG','fGf','fff','ff'],esc=(3.0,-1.6),sol=PQ_,usage='appart',usage0='magasin'),
 cantine=dict(_st,m0=EN['ciel'],m=lambda k,i:EN['soleil'],bande=None,t=VERT,tv=VERT,volet=VERT,balc=lambda k,i,j,n:i==0 and j==1,bs=1,bt=VERT,mot=['fbf','ff','fff','ff'],esc=(3.0,-1.6),sol=PQ_,usage='hotel',usage0='appart'))
PLUS={}
def salle(n,h,prof,murs,tm,t,sol,ouv,meub,mezz=None,creux=None,toit=BD,verre=False,ens=None,cadres=6.):
    """one tall room: walls with bays, a roof drawn by its profile [(y,z)…] along x, a mezzanine, its furniture. ouv: letters per side (south, east, north, west)"""
    def f(B):
        P=PC.BAT[n]['P'];xs,ys=[p[0] for p in P],[p[1] for p in P];X0,X1,Y0,Y1=min(xs),max(xs),min(ys),max(ys);P=rect(X0,X1,Y0,Y1)
        dalle_poly(B,P,0.,1.2,[creux] if creux else (),sol,BB,2.6,sauf=(0,1,2,3) if n in KS else ());trottoir(B,P,1.8);n in KS and KS[n](B,P,h)
        for i,(p,q) in () if n in KS else enumerate(zip(P,P[1:]+P[:1])):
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
def etabli(B,x,y,z,a,t,L=3.):
    r=sols(x,y,z,a);bx(B,r,-L/2,L/2,-.38,.38,.82,.9,W_,"xXyYzZ");B.bloc(r,-L/2,L/2,-.38,.38,0,.9,"xXyYZ");[bx(B,r,u-.05,u+.05,v-.05,v+.05,0,.82,PE,"xXyY",t) for u in(-L/2+.1,L/2-.1) for v in(-.3,.3)];bx(B,r,L/2-.9,L/2-.2,-.3,.3,.1,.8,PE,"xXyYZ",ROUGE);bx(B,r,-L/2,L/2,.38,.42,.9,1.9,PY,"yYXxZ");B.pres and [bx(B,r,-L/2+.2+i*.3,-L/2+.26+i*.3,.34,.38,1.2+.1*(i%3),1.65,PE,"xXyYzZ",(GRIS,ROUGE,ORANGE,BLEU)[i%4]) for i in range(int(L/.3)-1)];bx(B,r,-.8,-.4,-.15,.2,.9,1.12,PE,"xXyYZ",BLEU)
for _n,_p in dict(caisse_=1).items(): pass
def murs_n(B,P,k,z,zt,me,t,mots,mi,ens_=None,sauf=()):
    """the outer walls of a storey with its bays: d door, D wide door, f window, v shop window, O nothing"""
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        if i in sauf: continue
        L=math.dist(p,q);mo=mots[i] or ' ';w=L/len(mo);O=[]
        for j,c in enumerate(mo): x=(j+.5)*w;o=dict(d=(x-.8,x+.8,z,z+2.45),D=(x-1.6,x+1.6,z,z+2.8),f=(x-.7,x+.7,z+.95,z+2.4),v=(x-min(1.5,w*.44),x+min(1.5,w*.44),z+.5,z+2.55)).get(c);o and O.append((*o,c,j))
        m=me[i%len(me)] if isinstance(me,(list,tuple)) else me;r=mur6(B,p,q,z,zt,EP,m,mi,trous=[o[:4] for o in O]);sale2(B,r,L,z,zt,i,[o[:4] for o in O],pied=k==0)
        for a,b_,c,e,l,j in O:
            if l in 'fv': fen(B,r,(a,b_,c,e),t,False,EP,j,croise=1 if l=='f' else 2)
            else: B.loin or [B.boite(r,*q_,-.03,.10,PE,"xXyYZ",t) for q_ in((a-.14,a,z,e+.14),(b_,b_+.14,z,e+.14),(a,b_,e,e+.14))]
        B.boite(r,0,L,zt-.12,zt+.10,-.04,.12,PE,"xXyYZ",t)
def maison(n,Z,me,t,sol,mots,clo,esc,deco=None,meub=None,mi=None,rdc=None):
    """storeys with true partitions, a closed stair well up to a roof one can live on"""
    def f(B):
        P=PC.BAT[n]['P'];xs,ys=[p[0] for p in P],[p[1] for p in P];X0,X1,Y0,Y1=min(xs),max(xs),min(ys),max(ys);P=rect(X0,X1,Y0,Y1);mi_=mi or EN['blanc'];B.gf_n=n;CLOS[n]=[[(a,b_) for a,b_,*_ in c] for c in clo];TS=(0,1,2,3);dalle_poly(B,P,0.,1.2,(),sol,BB,2.6,sauf=TS);trottoir(B,P,1.6);tr=cage2(B,*esc,Z,EN['soleil'],EN['ciel'])
        for k,z in enumerate(Z[:-1]):
            zt=Z[k+1];(rdc(B,z,zt) if rdc and k==0 else murs_n(B,P,k,z,zt,me[k%len(me)],t,mots[k],mi_));dalle_poly(B,P,zt,.24,(tr,),PQ_ if k<len(Z)-2 else SE,EN['blanc'],2.6,sauf=TS)
            for p,q,T,c in clo[k]: mur_m(B,p,q,z,zt-.24,c,[(a-.62,a+.62,z,z+2.25) for a in T],.15,k,c)
            B.dedans.append((X0,Y0,X1,Y1,z-.1,zt-.2));B.pres and [B.lampes.append((x,y,zt-.5,(2.1,1.95,1.7),9.,False)) for x in(X0*.55,X1*.4) for y in(Y0*.45,Y1*.45)]
        toit2(B,n,P,Z[-1])
        meub and meub(B);deco and deco(B)
    return f
SE=DL
def soleil_(B,f,x,y,r_,t,t2,n=13):
    "half sun of painted rays on a front"
    for i in range(n): a,b_=math.pi*i/n,math.pi*(i+1)/n;[B.face(f if s>0 else R(tuple(f.p(2*x,0,-.12)),tuple(-f.x),tuple(f.y)),[(x,y),(x+r_*math.cos(a),y+r_*math.sin(a)),(x+r_*math.cos(b_),y+r_*math.sin(b_))],PE,(t,t2)[i%2]) for s in(1,-1)]
    amp(B,[f.p(x+r_*math.cos(math.pi*i/12),y+r_*math.sin(math.pi*i/12),.02) for i in range(13)],2)
# ---- l'entree
def e_rdc(B,z,zt):
    for x0,x1,M in((-15.,-8.,('f','d','d','')),(8.,15.,('d ','','d ' if 0 else ' d','d'))): murs_n(B,rect(x0,x1,-4.,4.),0,z,zt,EN['abricot'],BL_,[m or ' ' for m in M],EN['blanc'])
    for x in(-2.7,2.7): bx(B,SOL,x-.45,x+.45,-4,4,0,zt-.2,EN['abricot'],"xXyY",0,True);B.loin or [ec(B,FA(s*4.01,s),'af%d'%(1+(x>0)*2+(s>0)),x*-s,1.75,.8) for s in(-1,1)]
    for x in(-5.35,0,5.35):       # the three arches
        w=2.2
        for s in(-1,1): A=[(x+w*math.cos(math.pi*i/8),2.2+.95*math.sin(math.pi*i/8)) for i in range(9)];f=FA(s*4.02,s);[B.barre((a,s*4.0,b_),(c,s*4.0,d),(0,1,0),.2,.22,PE,JAUNE) for (a,b_),(c,d) in zip(A,A[1:])];amp(B,[(a,s*4.14,b_) for a,b_ in A],2)
    [(B.tour((x,y,0),[(.2,0),(.2,.04),(.04,.08),(.04,1.0),(0,1.05)],PE,8,JAUNE),B.bloc(SOL,x-.08,x+.08,y-.08,y+.08,0,1.)) for x in(-6.2,-1.2,1.2,6.2) for y in(-1.5,)]
def e_deco(B):
    f=FA(-4.14);B.boite(f,-7.2,7.2,6.7,9.0,-.16,0,BR_,"xXyYzZ");B.bloc(f,-7.2,7.2,6.7,9.,-.16,0);enseigne(B,f,'nom',0,8.05,12.2,JAUNE);amp(B,[(-7.1,-4.2,9.05),(7.1,-4.2,9.05)],24);soleil_(B,FA(-4.2),0,9.0,3.6,ROUGE,JAUNE);ec(B,FA(-4.22),'etoile',0,10.35,1.5,dz=.03);ec(B,FA(4.16,1),'nom',0,5.2,12.2) if 0 else enseigne(B,FA(4.02,1),'sortie',0,2.95,2.4,BL_) if 0 else None
    for s in(-1,1): ec(B,f,('cheval','roue')[s>0],s*11.4,5.2,1.5);ec(B,FA(-4.01),'fres0',0,4.95,5.0) if s>0 else None;enseigne(B,FA(-4.03),'caisses',s*11.6,2.95,2.4,JAUNE);[fanion(B,x,-3.8,7.9,c,1.8) for x,c in((s*14.6,JAUNE),(s*8.4,CIELP))]
    enseigne(B,FA(4.03,1),'nom',0,5.0,12.,JAUNE);[store(B,FA(-4.0),s*9.5-(1.2 if s>0 else 3.6)+1.2*(s<0),s*9.5+(1.2 if s>0 else 1.2),2.9,ROUGE,1.) for s in(1,)]
def e_meub(B):
    comptoir(B,-11.6,-2.6,0,180,ROUGE,3.);bureau(B,-13.6,2.4,0,0,CIELP);meuble(B,-14.4,-1.,0,90,JAUNE,1.6);[bx(B,SOL,-9.1,-8.4,y,y+.6,0,1.9,PE,"xXyYZ",c,True) for y,c in((-3.4,ROUGE),)]
    bx(B,SOL,-3.4,3.4,1.9,3.4,3.4,4.0,BC,"xXyYZ",0,True);[B.tube([(x,2.7,4.0),(x,2.7,4.75+.75*math.cos(x*.62))],.13,PE,9 if B.pres else 5,JAUNE if i%2 else CREME,True) for i,x in enumerate(np.linspace(-2.9,2.9,15))];[bx(B,SOL,s*3.5-.35,s*3.5+.35,2.,3.4,3.4,5.6,BR_,"xXyYZ",0,True) for s in(-1,1)];bx(B,SOL,-1.1,1.1,1.45,1.95,3.4,4.25,W_,"xXyYZ",0,True);bx(B,SOL,-.9,.9,1.2,1.5,4.12,4.18,PE,"xXyYzZ",BL_);banc(B,0,.7,3.4,180)
    canape(B,-12.,3.2,3.4,0,ROUGE);tab(B,-12.,.6,3.4,10,JAUNE);[cheval(B,x,-2.6,3.4,a,t,t2,.8,False) for x,a,t,t2 in((-7.4,10,CREME,ROUGE),(5.6,170,CIELP,JAUNE))];[(B.boite(R((x,-2.6,3.4),(1,0,0),(0,0,1)),-.06,.06,0,.75,-.06,.06,PE,"xXZz",GRIS)) for x in(-7.4,5.6)]
    [banc(B,x,-2.6,6.8,180) for x in(-10.,10.)];[pots(B,x,2.9,6.8,i,1.4,0,1.) for i,x in enumerate((-13.,-4.,4.))];tab(B,-6.4,.6,6.8,20,ROUGE)
E_CL=[[],[((-8.,-4.),(-8.,4.),[2.2],EN['ciel']),((8.6,-4.),(8.6,4.),[2.],EN['ciel'])]]
# ---- le palais des glaces
G_CL=[[((-5.2,-6),(-5.2,.3),[3.2],MIR),((-2.2,-3.),(-2.2,6),[1.6,7.6],MIR),((1.,-6),(1.,2.8),[1.4,7.2],MIR),((4.6,-3.2),(4.6,6),[2.2,7.8],MIR),((-2.2,-3.),(1.,-3.),[1.6],MIR),((1.,2.8),(4.6,2.8),[1.8],MIR),((4.6,-.2),(7.3,-.2),[1.3],MIR),((1.,-1.6),(4.6,-1.6),[2.6],MIR)]]
def g_deco(B):
    f=FA(-6.02)
    for i in range(6): x=-4.6+1.84*i;A=[(x-.62,.35),(x+.62,.35),(x+.62,2.1)]+[(x+.62*math.cos(a),2.1+.62*math.sin(a)) for a in(.52,1.05,1.57,2.09,2.62)]+[(x-.62,2.1)];B.face(f.a(0,0,.03),A,MIR);[B.barre(f.p(*a,.04),f.p(*b_,.04),(0,1,0),.1,.1,PE,(CIELP,JAUNE)[i%2]) for a,b_ in zip(A,A[1:]+A[:1])] if not B.loin else None
    B.boite(f,-4.2,4.2,3.5,5.1,-.14,0,BT,"xXyYzZ");enseigne(B,f,'glaces',0,4.3,6.1,JAUNE);amp(B,[(-4.2,-6.1,5.15),(4.2,-6.1,5.15)],16);soleil_(B,FA(-6.0),0,5.1,1.9,CIELP,BL_);[ec(B,f,'etoile',s*6.75,3.05,.8) for s in(-1,1)];[enseigne(B,FA(6.02,1),'glaces',0,3.1,4.,JAUNE)]
def g_meub(B):
    comptoir(B,-7.2,-4.2,0,0,CIELP,1.8) if 0 else None;[bx(B,SOL,x-.35,x+.35,y-.35,y+.35,0,2.5,MIR,"xXyYZ",0,True) for x,y in((-3.7,-3.8),(2.8,-4.),(-.6,1.6),(6.8,2.4),(6.9,-3.))];[tab(B,x,y,3.6,a,t) for x,y,a,t in((-2.,-3.,8,JAUNE),(3.,-2.6,-14,ROUGE),(6.4,2.,30,CIELP))];store_libre(B,2.6,2.,3.6,4.4,3.,CIELP);[pots(B,x,y,3.6,i,1.3,0,1.2) for i,(x,y) in enumerate(((-3.8,5.2),(8.,-5.),(-8.,-5.)))]
def store_libre(B,x,y,z,L,l,t,h=2.5):
    "a striped cloth on four posts"
    [bx(B,SOL,x+a*L/2-.05,x+a*L/2+.05,y+b_*l/2-.05,y+b_*l/2+.05,z,z+h,PE,"xXyY",BL_,True) for a in(-1,1) for b_ in(-1,1)];n=8;[quad(B,[(x-L/2-.2+(L+.4)*i/n,y-l/2-.3,z+h),(x-L/2-.2+(L+.4)*(i+1)/n,y-l/2-.3,z+h),(x-L/2-.2+(L+.4)*(i+1)/n,y+l/2+.3,z+h+.35),(x-L/2-.2+(L+.4)*i/n,y+l/2+.3,z+h+.35)][::s],(0,-.1*s,s),'ind_toile',(t,BL_)[i%2]) for i in range(n) for s in(-1,1)]
# ---- la maison hantee pour rire
H_CL=[[((-8,.9),(-1.4,.9),[4.6],EN['ciel']),((-1.4,-7),(-1.4,.9),[4.2],EN['soleil']),((-1.4,.9),(-1.4,7),[3.2],EN['ciel']),((3.0,-7),(3.0,-1.2),[3.],EN['abricot']),((3.0,-1.2),(8,-1.2),[2.2],EN['abricot'])],[((-8,-.8),(1.2,-.8),[3.,7.6],EN['soleil']),((1.2,-7),(1.2,2.),[4.,7.6],EN['ciel']),((-2.4,-.8),(-2.4,7),[5.2],EN['abricot'])]]
def fantome(B,x,y,z,a,k=1.,t=BL_):
    "a cloth ghost that smiles"
    r=sols(x,y,z,a);B.tour((x,y,z),[(.52*k,0),(.40*k,.5*k),(.36*k,1.1*k),(.34*k,1.35*k),(.24*k,1.62*k),(0,1.74*k)],'ind_toile',14 if B.pres else 7,t);B.bloc(r,-.35*k,.35*k,-.35*k,.35*k,0,1.7*k,"xXyYZ")
    if B.pres: [boule(B,*r.p(s*.13*k,-.31*k,1.36*k),.055*k,NOIR,7) for s in(-1,1)];B.tube([r.p(k*.14*math.cos(q),-.355*k,k*(1.18-.09*math.sin(q))) for q in np.linspace(0,3.14,7)],.018*k,PE,5,ROUGE);[boule(B,*r.p(s*.40*k,-.12*k,1.0*k),.1*k,t,6) for s in(-1,1)]
def h_deco(B):
    f=FA(-7.03);n=10          # a false front of boards, all askew
    T=[7.9,8.6,9.6,8.4,10.4,11.2,9.0,10.0,8.5,7.7]
    for i in range(n): x0=-8.3+16.6*i/n;x1=x0+16.6/n;[B.face(g,[(a,6.6),(b_,6.6),(b_,T[i]),(a,T[min(n-1,max(0,i-1))]*.5+T[i]*.5)],(BT,BC)[i%2]) for g,a,b_ in((f,x0,x1),(R((0,-6.95,0),(-1,0,0),(0,0,1)),-x1,-x0))]
    B.bloc(f,-8.3,8.3,6.6,7.9,-.08,0)
    for x,y,a in((-4.,8.0,-9),(3.2,8.5,8)): g=math.radians(a);q=R(tuple(f.p(x,y,.03)),tuple(f.x*math.cos(g)+f.y*math.sin(g)),tuple(f.y*math.cos(g)-f.x*math.sin(g)));B.boite(q,-.75,.75,-.8,.8,0,.05,PE,"xXyYZ",JAUNE);B.boite(q,-.6,.6,-.65,.65,.05,.06,PE,"Z",BLEU);[B.boite(q,*v,.06,.09,PE,"xXyYZ",JAUNE) for v in((-.04,.04,-.65,.65),(-.6,.6,-.04,.04))]
    enseigne(B,f,'hante',0,7.35,6.1,JAUNE);c=(0,3.5)             # the great face round the door
    q=f.a(0,0,.04);A=[(2.5*math.cos(a),3.05+2.55*math.sin(a)) for a in np.linspace(-1.15,math.pi+1.15,22)];B.face(q,[(p[0],max(.0,p[1])) for p in A if p[0]>.82 or p[1]>2.7] if 0 else [(-.95,2.62),(.95,2.62)]+[p for p in A if p[1]>2.62],PE,BL_);[B.face(q,[(s*.97,.02),(s*1.9,.02),(s*2.5,1.4),(s*2.5,2.63),(s*.97,2.63)][::s],PE,BL_) for s in(-1,1)]
    for s in(-1,1): B.tour(tuple(f.p(0,0,0)),[(0,0),(0,0)],PE,4,0) if 0 else None;B.tube([f.p(s*1.0,4.3,.05),f.p(s*1.0,4.3,.12)],.56,PE,18,JPALE,True);B.tube([f.p(s*.86,4.2,.12),f.p(s*.86,4.2,.15)],.24,PE,12,NOIR,True);B.barre(f.p(s*.5,4.95,.1),f.p(s*1.6,5.2,.1),(0,1,0),.12,.12,PE,ORANGE)
    [B.face(f.a(0,0,.06),[(x,2.62),(x+.36,2.62),(x+.18,2.2)][::-1],PE,JPALE) for x in np.arange(-.9,.6,.36)];amp(B,[f.p(-6,6.5,.1),f.p(6,6.5,.1)],18)
def h_meub(B):
    fantome(B,-6.4,5.4,0,-40);fantome(B,-3.2,2.2,0,120,.8,CIELP);[bx(B,SOL,x-.45,x+.45,2.2,4.2,0,.5,W_,"xXyYZ",0,True) for x in(-5.2,)];cuisine(B,-5.4,.35,0,0,VERT);tab(B,-5.6,-3.6,0,14,ORANGE);fantome(B,-7.2,-5.8,0,-60,.7);fantome(B,.9,5.9,0,10,1.1);banc(B,2.4,-6.3,0,90) if 0 else None;etabli(B,5.8,-6.2,0,180,VERT,2.6);[B.tour((x,-6.3,.95),[(.12,0),(.14,.16),(.05,.26),(.06,.34),(0,.34)],PE,9,c) for x,c in((5.,VTENDRE),(5.5,ORANGE),(6.4,CIELP))];fantome(B,7.2,-2.6,0,30,.8,JPALE)
    lit(B,-6.6,-4.6,3.4,90,ORANGE);fantome(B,-6.6,-5.2,3.4+.35,20,.7);canape(B,-1.,-6.2,3.4,180,VERT);meuble(B,-3.6,-1.2,3.4,0,ORANGE,1.6);tapis(B,-1.2,-3.6,3.4,5,ROUGE);fantome(B,4.6,-5.4,3.4,-30,1.,CIELP);[bx(B,sols(x,y,3.4,a),-.6,.6,-.35,.35,0,.6,W_,"xXyYZ",0,True) for x,y,a in((6.6,-2.6,12),(5.2,-2.4,-20),(-6.8,5.8,8))];bureau(B,-5.,3.2,3.4,15,VERT);fantome(B,-.6,5.6,3.4,20,.9)
    fantome(B,-6.6,5.,6.8,-130,1.3);fantome(B,.4,-3.6,6.8,10,1.1,CIELP);[bx(B,sols(x,y,6.8,a),-.8,.8,-.5,.5,0,1.1,BC,"xXyYZ",0,True) for x,y,a in((-3.8,-1.8,20),(5.4,-4.8,-10))];banc(B,-2.4,4.6,6.8,0)
# ---- le cirque
def cirque(B):
    P=PC.BAT['cirque']['P'];n=len(P);dalle_poly(B,P,0.,1.2,(),PIS,BB,3.);h=3.2;tp=lambda p,q:V3((p[0]*1.03)*(1-q)+max(-5.5,min(5.5,p[0]*.45))*q,p[1]*1.03*(1-q),h+(11.6-h)*q-1.25*math.sin(math.pi*q));T=(ROUGE,BL_)
    for i in range(n):
        p,q=np.array(P[i]),np.array(P[(i+1)%n]);m=4 if not B.loin else 2;L=math.dist(p,q);r,_=repere(tuple(p),tuple(q));po=i in(2,5,8,11);a_,b_=(L/2-1.6,L/2+1.6) if po else (L,L);K_=8 if B.pres else 4
        for j in range(K_):
            u,v=L*j/K_,L*(j+1)/K_;c=T[j%2]
            for x0,x1 in(((u,min(v,a_)),(max(u,b_),v)) if po else ((u,v),)): x1-x0>.02 and B.boite(r,x0,x1,-.3,h+.05,-.06,0,'ind_toile',"zZ",c)
            B.boite(r,u,v,h-.45,h+.05,.0,.05,'ind_toile',"Zyz",T[(j+1)%2])
        for x0,x1 in(((0,a_),(b_,L)) if po else ((0,L),)): B.bloc(r,x0,x1,-.3,h,-.08,.02)
        if po: [bx(B,r,x-.09,x+.09,-.3,h+.4,-.12,.12,PE,"xXyYzZ",JAUNE,True) for x in(a_,b_)];B.loin or [quad(B,[r.p(x,0,.03),r.p(x+s*.7,1.2,.25),r.p(x+s*.15,h-.1,.1),r.p(x,h,.05)],r.z*q_,'ind_toile',ROUGE) for x,s in((a_,-1),(b_,1)) for q_ in(-1,1)];enseigne(B,r,'cirque',L/2,h+.55,3.2 if i!=8 else 6.1,JAUNE)
        for j in range(m):
            e0,e1=p+(q-p)*j/m,p+(q-p)*(j+1)/m;k=4 if B.pres else 2;c=T[(i*m+j)%2]
            for w in range(k):
                Q=[tp(e0,w/k),tp(e1,w/k),tp(e1,(w+1)/k),tp(e0,(w+1)/k)];Q=[x for y,x in enumerate(Q) if np.linalg.norm(x-Q[y-1])>.02];N=N3(np.cross(Q[1]-Q[0],Q[2]-Q[0]));N=N if N[2]>0 else -N;quad(B,Q,N,'ind_toile',c,bute=B.pres);quad(B,[x-N*.13 for x in Q],-N,'ind_toile',CREME)
        o=p*1.02;B.tube([(*o,-.3),(*o,h+.1)],.07,PE,6,BL_);s_=p*1.17;B.loin or (B.tube([(*o,h+.05),(*s_,-.15)],.022,PE,4,GRIS),bx(B,SOL,s_[0]-.06,s_[0]+.06,s_[1]-.06,s_[1]+.06,-.3,.3,PE,"xXyYZ",JAUNE))
    for s in(-1,1): B.tube([(s*5.5,0,-.2),(s*5.5,0,12.6)],.17,PE,10,BL_);B.bloc(SOL,s*5.5-.17,s*5.5+.17,-.17,.17,0,11.,"xXyY");fanion(B,s*5.5,0,12.4,JAUNE,1.6);B.loin or [B.tube([(s*5.5,0,z),(s*5.5,0,z+.5)],.18,PE,10,ROUGE) for z in np.arange(.4,10.,1.)]
    B.barre((-5.5,0,11.62),(5.5,0,11.62),(0,0,1),.16,.16,PE,JAUNE);c0=-2.;R0=4.6
    for i in range(28): a,b_=6.2832*i/28,6.2832*(i+1)/28;p,q=(c0+R0*math.cos(a),R0*math.sin(a)),(c0+R0*math.cos(b_),R0*math.sin(b_));i in(0,27,13,14) or (B.barre((*p,.22),(*q,.22),(0,0,1),.34,.46,PE,(ROUGE,CREME)[i%2]),B.bloc(repere(p,q)[0],0,math.dist(p,q),0,.45,-.17,.17,"xXyYzZ"))
    for a0,a1 in((99,171),(189,261),(279,318),(42,81)):          # four banks of seats, their backs closed
        m=8 if a1-a0>50 else 4
        for j in range(4):
            f0,f1,z=.60+.08*j,.68+.08*j,.42*(j+1)
            for i in range(m):
                A,E_=[math.radians(a0+(a1-a0)*(i+w)/m) for w in(0,1)];g=lambda a,f:(17*f*math.cos(a),13*f*math.sin(a));q=[g(A,f0),g(A,f1),g(E_,f1),g(E_,f0)];n_=N3(V3(-math.cos((A+E_)/2),-math.sin((A+E_)/2),0));quad(B,[(*x,z) for x in q][::-1],(0,0,1),W_,0,bute=True);quad(B,[(*q[0],z-.42),(*q[3],z-.42),(*q[3],z),(*q[0],z)],n_,PE,(ROUGE,JAUNE,CIELP,ROUGE)[j],bute=True)
                if j==3: quad(B,[(*q[1],0),(*q[2],0),(*q[2],z+.95),(*q[1],z+.95)],-n_,BC,0,bute=True);quad(B,[(*q[1],0),(*q[2],0),(*q[2],z+.95),(*q[1],z+.95)],n_,BC,0)
            for a in(a0,a1): A=math.radians(a);quad(B,[(17*f0*math.cos(A),13*f0*math.sin(A),0),(17*f1*math.cos(A),13*f1*math.sin(A),0),(17*f1*math.cos(A),13*f1*math.sin(A),z),(17*f0*math.cos(A),13*f0*math.sin(A),z)],N3(V3(-math.sin(A),math.cos(A),0))*(1 if a==a1 else -1),W_,0,bute=True)
    for y0,y1 in((-6.6,-1.3),(1.3,6.6)):          # the curtain of the artists
        k=10;[B.boite(R((8.4+.10*(i%2),0,0),(0,-1,0),(0,0,1)),-(y0+(y1-y0)*(i+1)/k),-(y0+(y1-y0)*i/k),0,4.6,-.03,.03,'ind_toile',"xXYzZ",(ROUGE,BORDEAUX)[i%2] if 0 else ROUGE) for i in range(k)];B.bloc(SOL,8.3,8.6,y0,y1,0,4.6)
    B.barre((8.45,-6.8,4.65),(8.45,6.8,4.65),(0,0,1),.14,.14,PE,JAUNE);[bx(B,SOL,8.35,8.55,s*6.7-.08,s*6.7+.08,0,4.7,PE,"xXyY",JAUNE,True) for s in(-1,1)]
    [bx(B,sols(x,y,0,a),-w/2,w/2,-.5,.5,0,h_,PE,"xXyYZ",c,True) for x,y,a,w,h_,c in((11.,4.6,10,1.6,1.1,ROUGE),(12.6,3.6,-20,1.2,1.5,CIELP),(10.4,-4.8,0,1.8,.9,JAUNE),(12.8,-3.4,30,1.3,1.2,VERT))];gondole(B,10.,2.6,0,80,ROUGE,2.);[boule(B,x,y,.35,.35,c,12) for x,y,c in((-4.2,1.8,ROUGE),(-.4,-2.4,CIELP))]
    [B.tour((x,y,0),[(.75,0),(.6,.55),(0,.55)],PE,14,c) for x,y,c in((-3.6,-1.8,CIELP),(.2,1.6,JAUNE))];[B.bloc(SOL,x-.5,x+.5,y-.5,y+.5,0,.55,"xXyYZ") for x,y in((-3.6,-1.8),(.2,1.6))];[(B.tube([(x,s*.5,10.6),(x,s*.5,6.4)],.02,PE,4,GRIS)) for x in(-3.,1.) for s in(-1,1)];[B.tube([(x,-.6,6.4),(x,.6,6.4)],.04,PE,6,JAUNE) for x in(-3.,1.)];B.dedans.append((-12,-9,12,9,-.1,7.));B.pres and [B.lampes.append((x,y,5.2,(2.4,2.2,1.9),14.,False)) for x in(-7.,0,7.) for y in(-4.,4.)]
# ---- les maneges
def carrousel(B):
    n=16;B.tour((0,0,0),[(7.5,-1.),(7.5,.15),(7.2,.17),(7.2,.32),(6.9,.34),(6.9,.5),(0,.5)],PE,32 if B.pres else 16,ROUGE);[(B.bloc(SOL,-a,a,-b_,b_,-1.,z,"xXyYZ")) for a,b_,z in((7.3,2.6,.17),(2.6,7.3,.17),(5.4,5.4,.17),(7.05,2.5,.34),(2.5,7.05,.34),(5.2,5.2,.34),(6.8,2.4,.5),(2.4,6.8,.5),(5.0,5.0,.5))]
    for i in range(n):
        a,b_=6.2832*i/n,6.2832*(i+1)/n;q=[(1.9*math.cos(a),1.9*math.sin(a),.512),(6.85*math.cos(a),6.85*math.sin(a),.512),(6.85*math.cos(b_),6.85*math.sin(b_),.512),(1.9*math.cos(b_),1.9*math.sin(b_),.512)];quad(B,q,(0,0,1),W_ if i%2 else BC,0);p,u=(7.1*math.cos(a),7.1*math.sin(a)),(7.1*math.cos(b_),7.1*math.sin(b_));r,L=repere(p,u)[0],math.dist(p,u);B.boite(r,0,L,3.75,4.75,-.08,0,(BR_,BC)[i%2],"xXyYzZ");B.loin or (B.boite(r,-.08,.08,3.6,4.95,-.06,.08,PE,"xXyYzZ",JAUNE),ec(B,r,('cheval','etoile','ballons','roue')[i%4],L/2,4.25,.85,dz=.012),amp(B,[r.p(0,3.75,.05),r.p(L,3.75,.05)],6))
    cone(B,(0,0),7.35,.35,4.72,7.6,32,(ROUGE,BL_),val=.5,sag=.35);cone(B,(0,0),1.1,.05,7.5,8.6,16,(JAUNE,BL_),val=.3);boule(B,0,0,8.8,.28,JAUNE);B.tour((0,0,3.76),[(7.0,0),(0,0.02)][::-1],PE,16,CREME)
    for i in range(10):
        a,b_=6.2832*i/10,6.2832*(i+1)/10;p,u=(1.75*math.cos(a),1.75*math.sin(a)),(1.75*math.cos(b_),1.75*math.sin(b_));r,L=repere(p,u)[0],math.dist(p,u);B.boite(r,0,L,.5,3.76,-.1,0,(BT,BC)[i%2],"xXyYZ");B.loin or (B.boite(r,.16,L-.16,1.2,2.7,0,.03,MIR,"xXyYZ"),[B.boite(r,*q,0,.05,PE,"xXyYZ",JAUNE) for q in((.08,.16,1.1,2.8),(L-.16,L-.08,1.1,2.8),(.08,L-.08,2.7,2.8),(.08,L-.08,1.1,1.2))])
    B.bloc(SOL,-1.65,1.65,-1.1,1.1,.5,3.76);B.bloc(SOL,-1.1,1.1,-1.65,1.65,.5,3.76);C4=(CREME,CIELP,JPALE,ROSE,BL_,ORANGE)
    for k,(r_,m) in enumerate(((5.6,10),(3.5,6))):
        for i in range(m): a=6.2832*(i+.5*k)/m;(k==0 and i in(2,7)) or cheval(B,r_*math.cos(a),r_*math.sin(a),.5+.22*((i*2+k)%3),math.degrees(a)-90,C4[(i+k*2)%6],(ROUGE,BLEU,VERT)[i%3],1.05,True,3.2-.22*((i*2+k)%3))
    for i in(2,7): a=6.2832*i/10;r=sols(5.5*math.cos(a),5.5*math.sin(a),.5,math.degrees(a)-90);bx(B,r,-.9,.9,-.55,.55,0,.5,PE,"xXyYZ",ROUGE,True);[bx(B,r,u-.12,u+.12,-.55,.55,.5,1.25,PE,"xXyYZ",JAUNE,True) for u in(-.8,.8)];ec(B,R(tuple(r.p(0,-.56,0)),tuple(r.x),(0,0,1)),'etoile',0,.3,.4)
    [enseigne(B,R((7.2*math.cos(a),7.2*math.sin(a),0),(-math.sin(a),math.cos(a),0),(0,0,1)),'manege',0,5.25,4.,ROUGE) for a in(-1.5708,2.3)]
def esc_droit(B,x,y,z0,z1,d,t,w=1.4): L=(z1-z0)*1.4;B.escalier((x,y,z0),d,L,z1-z0,w,t,SOMBRE,marche=.19);return x+d[0]*L,y+d[1]*L
def tour_z(B,Z,t,x0=0.,y0=0.,W=2.9,L=4.6):
    """an outside stair tower: flights to and fro between decks, on four posts; the last deck looks at -y"""
    for k,(a,c) in enumerate(zip(Z,Z[1:])):
        s=1 if k%2==0 else -1;x=x0+(-.75 if k%2==0 else .75);l=L-.0;y=y0 if s>0 else y0+l;B.escalier((x,y,a),(0,s),l,c-a,1.35,t,SOMBRE,marche=.19);yy=(y0+l,y0+l+1.45) if s>0 else (y0-1.45,y0);last=k==len(Z)-2
        B.tablier(x0-1.5,yy[0],x0+1.5,yy[1],c,LM,.14,SOMBRE);e=yy[1] if s>0 else yy[0];last or garde(B,[(x0-1.45,yy[0 if s>0 else 1],c),(x0-1.45,e,c),(x0+1.45,e,c),(x0+1.45,yy[0 if s>0 else 1],c)],1.05,t,plinthe=False)
    [(B.tube([(x0+u,v,-1.),(x0+u,v,Z[-1] if v<y0 else Z[-1 if len(Z)%2==0 else -2])],.07,PE,7,BL_),B.bloc(SOL,x0+u-.07,x0+u+.07,v-.07,v+.07,0,Z[-1]-.2,"xXyY")) for u in(-1.5,1.5) for v in(y0-1.45,y0+L+1.45)]
def grande_roue(B):
    """the big wheel, 30 m: two rims, sixteen tubs, four legs on concrete feet; a stair tower to a deck at the height of the axle's braces"""
    yw=-3.3;za=16.4;Rr=13.6;n=16;m=32 if B.pres else 16;bx(B,SOL,-4.2,4.2,-4.6,-2.0,-.6,.4,W_,"xXyYZ",0,True);bx(B,SOL,-4.55,4.55,-4.95,-1.65,-.6,.2,W_,"xXyYZ",0,True)
    for s in(-1,1):
        y=yw+s*1.0;[B.tube([(Rr*q*math.cos(6.2832*i/m),y,za+Rr*q*math.sin(6.2832*i/m)) for i in range(m+1)],w,PE,6 if B.pres else 4,t) for q,w,t in((1.,.10,ROUGE),(.8,.06,BL_))];[B.tube([(.5*math.cos(6.2832*i/n),y*1.,za+.5*math.sin(6.2832*i/n)),(Rr*math.cos(6.2832*i/n),y,za+Rr*math.sin(6.2832*i/n))],.055,PE,5,BL_) for i in range(n)]
        if B.pres: [B.tube([(Rr*.8*math.cos(6.2832*(i+w)/n),y,za+Rr*.8*math.sin(6.2832*(i+w)/n)),(Rr*math.cos(6.2832*(i+.5)/n),y,za+Rr*math.sin(6.2832*(i+.5)/n))],.03,PE,4,BL_) for i in range(n) for w in(0,1)];amp(B,[(Rr*math.cos(6.2832*i/n),y+s*.13,za+Rr*math.sin(6.2832*i/n)) for i in range(n+1)],4,e=.09)
        yl=yw+s*1.65;[(B.barre((q*7.4,yl,-.9),(q*.35,yl,za+.2),(0,1,0),.34,.34,PE,BL_),bx(B,SOL,q*7.2-.7,q*7.2+.7,yl-.45,yl+.45,-1.2,.5,BB,"xXyYZ",0,True),B.bute_barre(V3(q*7.4,yl,-.9),V3(q*.35,yl,za),.2)) for q in(-1,1)];B.barre((-3.9,yl,8.2),(3.9,yl,8.2),(0,0,1),.2,.2,PE,BL_);B.tube([(0,yl+s*.05,za),(0,yl+s*.28,za)],1.15,PE,20 if B.pres else 10,JAUNE,True);ec(B,FA(yl+s*.29,s),'etoile',0,za,1.6)
    B.tube([(0,yw-1.8,za),(0,yw+1.8,za)],.34,PE,12,ROUGE,True)
    for i in range(n): a=6.2832*(i+.5)/n;x,z=Rr*math.cos(a),za+Rr*math.sin(a);nacelle(B,x,yw,z-2.72,0,(ROUGE,JAUNE,CIELP,VERT,ORANGE,BLEU,CREME,ROSE)[i%8],False);B.tube([(x,yw-1.05,z),(x,yw+1.05,z)],.06,PE,6,GRIS)
    [B.tube([(Rr*math.cos(6.2832*(i+.5)/n),yw-1.,za+Rr*math.sin(6.2832*(i+.5)/n)),(Rr*math.cos(6.2832*(i+.5)/n),yw+1.,za+Rr*math.sin(6.2832*(i+.5)/n))],.05,PE,5,ROUGE) for i in range(n)]
    Z=[0,2.6,5.2,7.8];tour_z(B,Z,JAUNE,0.,.9,L=3.5);z=7.8;B.tablier(-2.6,-1.35,2.6,.6,z,LM,.14,SOMBRE);B.tablier(-2.6,.6,-1.5,5.85,z,LM,.14,SOMBRE);B.tablier(-1.5,4.4,1.5,5.85,z,LM,.14,SOMBRE);garde(B,[(1.45,4.4,z),(1.45,5.8,z),(-2.55,5.8,z),(-2.55,-1.3,z),(2.55,-1.3,z),(2.55,.55,z),(-1.5,.55,z),(-1.5,4.35,z)],1.05,JAUNE);[(B.tube([(x,y,-1.),(x,y,z-.1)],.07,PE,7,BL_),B.bloc(SOL,x-.07,x+.07,y-.07,y+.07,0,z-.2,"xXyY")) for x,y in((-2.55,-1.3),(2.55,-1.3),(-2.55,5.8))]
    garde(B,[(-4.1,-4.55,.4),(4.1,-4.55,.4)],1.05,ROUGE);bx(B,SOL,4.6,6.6,2.,4.6,0,2.6,BR_,"xXyYZ",0,True);bx(B,SOL,4.4,6.8,1.8,4.8,2.6,2.75,PE,"xXyYzZ",CREME);enseigne(B,FA(1.98),'caisses',5.6,2.2,1.9,JAUNE);B.loin or B.boite(FA(1.99),4.9,6.3,1.0,1.85,0,.03,PE,"xXyYZ",CIELP);barrieres_(B,-6.4,3.2,90)
def barrieres_(B,x,y,a): r=sols(x,y,0,a);[bx(B,r,u-1.,u+1.,-.03,.03,.15,1.,PE,"xXyYzZ",c,True) for u,c in((-1.1,ROUGE),(1.1,CREME))]
def chute(B):
    """the drop tower, 24 m, its ring of seats held at 7 m; a stair tower to the mechanic's deck at 6 m"""
    c=[(-.8,-2.4),(.8,-2.4),(.8,-.8),(-.8,-.8)];[B.tube([(*p,-.6),(*p,24.)],.12,PE,7,BL_) for p in c];B.bloc(SOL,-.9,.9,-2.5,-.7,0,24.,"xXyY");H=np.arange(0,24.1,1.6 if B.pres else 4.8)
    B.loin or [[B.tube([(*c[i],z),(*c[(i+1)%4],w)],.045,PE,4,(ROUGE,BL_)[j%2]) for i in range(4)] for j,(z,w) in enumerate(zip(H,H[1:]))];B.tour((0,-1.6,24.),[(1.6,0),(1.7,.3),(1.5,.5),(.6,1.5),(.1,2.4),(0,2.4)],PE,12,JAUNE);fanion(B,0,-1.6,26.2,ROUGE,1.4);bx(B,SOL,-1.1,1.1,-2.7,-.5,0,2.6,BR_,"xXyYZ",0,True);[enseigne(B,q,'chute',0,2.0,2.05,JAUNE) for q in(R((0,-2.72,0),(1,0,0),(0,0,1)),)]
    for i in range(12): a=6.2832*(i+.5)/12;r=sols(1.75*math.cos(a),-1.6+1.75*math.sin(a),7.3,math.degrees(a)-90);bx(B,r,-.38,.38,-.35,.3,.3,.45,PE,"xXyYzZ",(ROUGE,JAUNE)[i%2]);bx(B,r,-.38,.38,-.42,-.3,.3,1.5,PE,"xXyYzZ",(ROUGE,JAUNE)[i%2])
    B.tour((0,-1.6,7.2),[(1.0,0),(1.7,.0),(1.7,.4),(1.0,.4)],PE,18 if B.pres else 9,CIELP);tour_z(B,[0,3.,6.],CIELP,-2.3,-.6,L=3.1);z=6.;B.tablier(-.8,-2.05,3.2,-.35,z,LM,.14,SOMBRE) if 0 else None;garde(B,[(-3.75,-.6,z),(-3.75,-2.05,z),(-.85,-2.05,z),(-.85,-.6,z)],1.05,JAUNE);bx(B,SOL,1.4,3.6,1.2,3.4,0,2.5,BT,"xXyYZ",0,True);bx(B,SOL,1.2,3.8,1.,3.6,2.5,2.65,PE,"xXyYzZ",CREME)
def phare(B):
    """the giant slide: a striped lighthouse; the slide winds round it and is the way up to the gallery"""
    n=20 if B.pres else 10;N_=8;h=6.6;rr=lambda z:3.0-.6*z/h;B.tour((0,0,0),[(3.05,-1.),(3.05,.02),(0,.02)],PE,n,CREME)
    for k in range(N_): z,w=h*k/N_,h*(k+1)/N_;B.tour((0,0,0),[(rr(z),z),(rr(w),w)],PE,n,(ROUGE,CREME)[k%2])
    for i in range(12): a,b_=6.2832*i/12,6.2832*(i+1)/12;B.bute([(3.0*math.cos(a),3.0*math.sin(a),-.2),(3.0*math.cos(b_),3.0*math.sin(b_),-.2),(2.4*math.cos(b_),2.4*math.sin(b_),h),(2.4*math.cos(a),2.4*math.sin(a),h)])
    K_=48 if B.pres else 24;tt=1.62;a0=-1.2
    for i in range(K_):       # the slide
        q0,q1=i/K_,(i+1)/K_;A,E_=a0+6.2832*tt*q0,a0+6.2832*tt*q1;z,w=.05+h*q0,.05+h*q1;ri=2.75-.35*q0;ro=4.1;p=lambda a,r_,zz:(r_*math.cos(a),r_*math.sin(a),zz);Q=[p(A,ri,z),p(A,ro,z),p(E_,ro,w),p(E_,ri,w)];quad(B,Q,(0,0,1),PE,JAUNE,bute=True);quad(B,[(a,b_,c-.14) for a,b_,c in Q],(0,0,-1),PE,BL_)
        o=N3(V3(math.cos((A+E_)/2),math.sin((A+E_)/2),0));quad(B,[p(A,ro,z-.14),p(E_,ro,w-.14),p(E_,ro,w+.6),p(A,ro,z+.6)],o,PE,(CIELP,CREME)[i//3%2],bute=True);quad(B,[p(A,ro-.05,z),p(E_,ro-.05,w),p(E_,ro-.05,w+.6),p(A,ro-.05,z+.6)],-o,PE,CREME)
        i%6==3 and not B.loin and B.tube([p(A,ro-.1,-.3),p(A,ro-.1,z)],.07,PE,6,BL_)
    ae=a0+6.2832*tt;z=h+.05;G_=[(ae+(6.2832-.62)*i/18) for i in range(19)]                       # the gallery, open where the slide leaves
    for a,b_ in zip(G_,G_[1:]): Q=[(2.*math.cos(a),2.*math.sin(a),z),(4.1*math.cos(a),4.1*math.sin(a),z),(4.1*math.cos(b_),4.1*math.sin(b_),z),(2.*math.cos(b_),2.*math.sin(b_),z)];(b_<=ae+2.95) and (quad(B,Q,(0,0,1),W_,0,bute=True),quad(B,[(q[0],q[1],q[2]-.16) for q in Q],(0,0,-1),PE,BL_))
    ge=[a for a in G_ if a<=ae+2.95];garde(B,[(4.05*math.cos(a),4.05*math.sin(a),z) for a in ge]+[(2.0*math.cos(ge[-1]),2.0*math.sin(ge[-1]),z)],1.05,JAUNE)
    B.tour((0,0,h),[(2.4,0),(2.0,.05),(1.85,.05),(1.85,2.5)],PE,n,CREME);B.bloc(SOL,-1.6,1.6,-1.,1.,h,h+2.6);B.bloc(SOL,-1.,1.,-1.6,1.6,h,h+2.6);cone(B,(0,0),2.7,.1,h+2.45,h+4.4,16,(ROUGE,BL_),val=.35);boule(B,0,0,h+4.6,.22,JAUNE);fanion(B,0,0,h+4.7,CIELP,1.2)
    B.loin or [B.boite(R((1.86*math.cos(a),1.86*math.sin(a),h),(-math.sin(a),math.cos(a),0),(0,0,1)),-.35,.35,.9,1.8,-.05,.03,PE,"xXyYZ",CIELP) for a in np.arange(0,6.2,1.05)];[enseigne(B,R((4.15*math.cos(a),4.15*math.sin(a),0),(-math.sin(a),math.cos(a),0),(0,0,1)),'toboggan',0,h-.1 if 0 else h+.45,2.4,ROUGE) for a in(ae+.8,ae+2.3)]
def gare(B):
    """the station: workshop below, boarding deck at 3 m under a striped roof, stairs at both ends"""
    X,Y,z=9.,3.2,3.;P=rect(-X,X,-Y,Y);dalle_poly(B,P,0.,1.2,(),MS,BB,2.6);murs_n(B,P,0,0,z,BC,ROUGE,['fdvdf',' ','fff',' '],EN['blanc']);dalle_poly(B,rect(-X-.1,X+.1,-Y-.1,Y+.25),z,.24,(),W_,EN['blanc'],2.6);[mur_m(B,(x,-Y),(x,Y),0,z-.24,EN['ciel'],[(2.2,3.5,0,2.25)],.15,1,EN['ciel']) for x in(-2.6,2.6)]
    for s in(-1,1): L=4.3;B.escalier((s*(X+L),0.,0),(-s,0),L,z,1.6,ROUGE,SOMBRE,marche=.19);garde(B,[(s*X,.85,z),(s*X,Y+.2,z)],1.05,ROUGE);garde(B,[(s*X,-.85,z),(s*X,-Y,z)],1.05,ROUGE)
    garde(B,[(-X,-Y,z),(X,-Y,z)],1.05,ROUGE);[(bx(B,SOL,x-.09,x+.09,y-.09,y+.09,z,z+3.1+(.5 if y>0 else 0),PE,"xXyY",BL_,True)) for x in np.linspace(-X+.3,X-.3,5) for y in(-Y+.2,Y-.1)];n=18 if B.pres else 9
    for i in range(n): a,b_=-X-.6+(2*X+1.2)*i/n,-X-.6+(2*X+1.2)*(i+1)/n;Q=[V3(a,-Y-.7,z+3.1),V3(b_,-Y-.7,z+3.1),V3(b_,Y+2.6,z+3.95),V3(a,Y+2.6,z+3.95)];quad(B,Q,(0,-.13,1),PE,(ROUGE,CREME)[i%2]);quad(B,[q-V3(0,0,.1) for q in Q],(0,.13,-1),BC,0)
    B.bute([(-X-.6,-Y-.7,z+3.1),(X+.6,-Y-.7,z+3.1),(X+.6,Y+2.6,z+3.95),(-X-.6,Y+2.6,z+3.95)]);[B.barre((-X-.6,y,h),(X+.6,y,h),(0,0,1),.12,.3,PE,JAUNE) for y,h in((-Y-.7,z+3.02),(Y+2.6,z+3.87))];enseigne(B,FA(-Y-.72),'gare',0,z+3.75,6.1,JAUNE);amp(B,[(-X,-Y-.8,z+3.),(X,-Y-.8,z+3.)],26);[enseigne(B,FA(-Y-.02),'atelier',x,2.62 if 0 else 2.72,1.,JAUNE) for x in()]
    [bx(B,SOL,x-.04,x+.04,1.2,Y+.1,z,z+1.,PE,"xXyYZ",JAUNE,True) for x in(-6.,-3.,0.,3.,6.)];etabli(B,-6.2,2.6,0,0,ROUGE,3.);etabli(B,6.4,2.6,0,0,VERT,3.);wagon(B,0.,1.2,.2,0,JAUNE);[bidon(B,x,-2.6,0,c) for x,c in((8.4,'bleu'),(-8.3,'orange'))];bx(B,SOL,-8.6,-7.2,-1.6,-.4,z,z+2.2,BT,"xXyYZ",0,True);[banc(B,x,-2.6,z,180) for x in(-3.,3.)];B.dedans.append((-X,-Y,X,Y,-.1,z-.2))
def m_autos(B,X0,X1,Y0,Y1):
    quad(B,[(X0+1.4,Y0+1.4,.02),(X1-1.4,Y0+1.4,.02),(X1-1.4,Y1-1.4,.02),(X0+1.4,Y1-1.4,.02)],(0,0,1),PE,GRIS);C_=(ROUGE,BLEU,JAUNE,VERT,ORANGE,CIELP,ROSE)
    for a,b_,c,d in((X0+1.2,X1-1.2,Y0+1.15,Y0+1.4),(X0+1.2,X1-1.2,Y1-1.4,Y1-1.15),(X0+1.15,X0+1.4,Y0+1.4,Y1-1.4),(X1-1.4,X1-1.15,Y0+1.4,Y1-1.4)): bx(B,SOL,a,b_,c,d,0,.28,PE,"xXyYZ",ROUGE,True)
    [auto_t(B,x,y,.02,a,C_[i%7]) for i,(x,y,a) in enumerate(((-8.4,-4.2,30),(-5.,-1.,100),(-7.6,3.6,200),(-1.6,-4.6,-20),(3.8,-3.6,60),(8.,-4.2,140),(8.6,1.,-80),(5.4,4.6,10),(-2.,4.8,170)))];bx(B,SOL,-1.1,1.9,-.9,1.3,0,1.0,BR_,"xXyYZ",0,True);[bx(B,SOL,x-.05,x+.05,y-.05,y+.05,1.,2.5,PE,"xXyY",JAUNE,True) for x in(-1.05,1.85) for y in(-.85,1.25)];bx(B,SOL,-1.2,2.,-1.,1.4,2.5,2.65,PE,"xXyYzZ",CREME);[enseigne(B,FA(y,s),'caisses',.4*-s,2.95 if 0 else 2.2,2.2,JAUNE) for y,s in((-.92,-1),(1.32,1))]
    B.loin or [B.tube([(X0+.4,y,3.42),(X1-.4,y,3.42)],.012,PE,3,GRIS) for y in np.linspace(Y0+1.4,Y1-1.4,9)];[(ec(B,FX(x,s),'fres%d'%(s>0),0*s,1.95,6.1,dz=.02)) for x,s in((X0+.27,1),(X1-.27,-1))] if 0 else None
def borne(B,x,y,z,a,t,t2):
    "an arcade machine: side panels, sloped screen, buttons, a lit head"
    r=sols(x,y,z,a);extr(B,r,[(-.42,0),(.40,0),(.40,1.95),(-.30,1.95),(-.30,1.62),(-.02,1.52),(-.12,1.05),(-.46,.92)],-.36,.36,PE,t,tc=t2);B.bloc(r,-.36,.36,-.42,.4,0,1.95,"xXyYZ");q=R(tuple(r.p(0,-.10,1.06)),tuple(r.x),N3(r.z*.47+r.y*.1));B.boite(q,-.29,.29,.03,.42,.02,.03,PE,"Z",CIELP);ec(B,R(tuple(r.p(0,-.305,0)),tuple(r.x),(0,0,1)),('etoile','cible','ballons','roue')[int(abs(x*3+y))%4],0,1.78,.28);B.pres and [boule(B,*r.p(-.2+.1*i,-.3,1.0),.025,(ROUGE,JAUNE,BL_,VERT)[i%4],5) for i in range(5)]
def billard(B,x,y,z,a): r=sols(x,y,z,a);bx(B,r,-1.35,1.35,-.75,.75,.55,.85,W_,"xXyYZz");bx(B,r,-1.22,1.22,-.62,.62,.85,.865,PE,"Z",VERT);[bx(B,r,u-.09,u+.09,v-.09,v+.09,0,.55,W_,"xXyY") for u in(-1.2,1.2) for v in(-.6,.6)];B.bloc(r,-1.35,1.35,-.75,.75,0,.9,"xXyYZ");B.pres and [boule(B,*r.p(u,v,.9),.035,c,6) for u,v,c in((.5,.1,ROUGE),(.6,-.1,JAUNE),(.2,.3,BLEU),(-.7,0,BL_))]
def m_jeux(B,X0,X1,Y0,Y1):
    """de vraies machines, en trois rangs droits ; deux billards d'equerre"""
    M_=0 if B.pres else 2;N=1 if B.pres else 2;q=lambda n,x,y,a,h=1.75,tex=None,niv=N:B.loin or (VR.met(B,n,x,y,.01,a,niv=niv,tex=tex),(lambda lo,hi:B.bloc(sols(x,y,0,a),lo[0]+.04,hi[0]-.04,lo[1]+.04,hi[1]-.04,0,h,"xXyYZ"))(*VR.boite(n)));A_=('arcade_a','arcade_b')
    for k in range(4): q(A_[k%2],8.25,-4.6+k*.95,-90,tex=(None,None,'arcade_a2','arcade_b2')[k])
    for k in range(5): q('flipper',-2.4+k*1.0,-1.45,0,1.0);q(A_[k%2],-2.4+k*1.0,-.28,180,tex=(None,None,'arcade_a2','arcade_b2',None)[k])
    q('griffe',7.75,4.65,-90,1.9,niv=M_);q('jukebox',3.9,5.2,0,1.55,niv=0 if B.pres else 2);q('billard',4.7,2.4,0,.86,niv=0 if B.pres else 2);q('billard',-5.8,-3.6,90,.86,niv=0 if B.pres else 2)
    comptoir(B,-6.8,.6,0,90,ROUGE,2.4);frigo(B,-7.9,-1.4,0,90,ROUGE);tab(B,-5.4,4.0,0,0,JAUNE);tab(B,-1.6,4.0,0,0,CIELP);canape(B,1.4,5.2,0,0,ROUGE)
def m_hangar(B,X0,X1,Y0,Y1):
    VR.met(B,'wagonnet',-4.4,-1.6,.45,0);B.bloc(sols(-4.4,-1.6,.45,0),-1.2,1.2,-.7,.7,0,1.2,"xXyYZ");[bx(B,SOL,-4.4+u-.12,-4.4+u+.12,-2.4,-.8,0,.45,W_,"xXyYZ",0,True) for u in(-.8,.8)];nacelle(B,3.6,1.2,.35,0,CIELP);nacelle(B,6.4,-1.,.35,0,JAUNE);[cheval(B,x,3.0,.55,a,t,t2,1.,False) for x,a,t,t2 in((-7.6,20,BL_,CIELP),(-1.4,-15,JPALE,ROUGE))];[bx(B,SOL,x-.6,x+.6,2.8,3.2,0,1.36,W_,"xXyYZ",0,True) for x in(-7.6,-1.4)];etabli(B,4.6,3.7,0,0,ROUGE,3.6);auto_t(B,0.,-4.6,.3,15,VERT);bx(B,SOL,-.7,.7,-5.,-4.2,0,.3,W_,"xXyYZ",0,True);[bidon(B,x,y,0,c) for x,y,c in((10.3,-5.8,'bleu'),(10.3,-5.1,'orange'),(9.6,-5.9,'vert'))];bureau(B,-8.6,5.9,2.9,0,VERT);[bx(B,SOL,u,u+1.1,5.4,6.4,2.9,3.7,W_,"xXyYZ",0,True) for u in(-4.4,-3.)];canape(B,.2,6.2,2.9,0,ROUGE)
    B.tube([(8.6,2.6,.9),(8.6,3.4,.9)],.9,PE,20,ROUGE);[B.tube([(8.6,3.,.9),(8.6+.88*math.cos(a),3.,.9+.88*math.sin(a))],.04,PE,5,BL_) for a in np.arange(0,6.2,.785)]
# ---- le grand huit
CT=[(-14,-9.4,2.5),(-4,-9.4,2.5),(8,-9.4,2.5),(18,-9.2,2.7),(27,-6,3.0),(31,0.4,3.2),(28,7.2,3.5),(20,10.2,4.6),(0,10.2,10.6),(-14,10.2,14.4),(-21,9.4,14.9),(-25.4,6.2,14.5),(-21,3.1,13.2),(-14,3,9.2),(-6,3,4.6),(0,3,3.7),(7,3,7.2),(12,3,8.4),(18,2.6,6.8),(23.4,-.9,5.0),(19.6,-4.9,5.4),(13,-5,7.6),(8,-5,8.0),(2,-5,6.0),(-4,-5,3.9),(-10,-5,5.6),(-15,-5,6.2),(-21,-3.6,5.4),(-27,-2.6,4.6),(-31,-5.4,3.8),(-28.6,-9.,3.0),(-21,-9.4,2.5)]
def courbe(ds):
    P=np.array(CT,float);n=len(P);o=[];sg_=[]
    for i in range(n):
        a,b_,c,d=[P[(i+k)%n] for k in(-1,0,1,2)];m=max(2,int(np.linalg.norm(c-b_)/.1))
        for t in np.arange(m)/m: o.append(.5*(2*b_+(c-a)*t+(2*a-5*b_+4*c-d)*t*t+(3*b_-a-3*c+d)*t**3));sg_.append(i+t)
    o=np.array(o);s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(o,axis=0),axis=1))];N=int(s[-1]/ds);u=np.arange(N)*s[-1]/N;return np.stack([np.interp(u,s,o[:,k]) for k in range(3)],1),np.interp(u,s,sg_)
def grand_huit(B):
    """a true circuit of 230 m on wooden bents: station, climb with its walkway, three hills; every post goes 1.6 m into the ground"""
    ds=.5 if B.pres else 1.25 if B.moyen else 2.5;C_,sg_=courbe(ds);n=len(C_);T=np.roll(C_,-1,0)-np.roll(C_,1,0);T/=np.linalg.norm(T,axis=1)[:,None];S_=np.stack([T[:,1],-T[:,0],0*T[:,0]],1);S_/=np.linalg.norm(S_,axis=1)[:,None];up=np.cross(S_,T)       # S_ : to the right of the ride
    at=lambda i,s,z=0.:C_[i%n]+S_[i%n]*s+up[i%n]*z
    for s in(-.55,.55): B.tube([at(i,s,.08) for i in range(n+1)],.06,PE,6 if B.pres else 4,ROUGE);[B.barre(at(i,s*1.05,-.22),at(i+1,s*1.05,-.22),tuple(up[i]),.2,.26,BC,0,bouts=False) for i in range(n)]
    if not B.loin: [B.barre(at(i,-1.05,-.03),at(i,1.05,-.03),tuple(up[i]),.2,.10,BC,0) for i in range(n)]
    for i in range(0,n): j=i+1;q=[at(i,-1.0,.03),at(i,1.0,.03),at(j,1.0,.03),at(j,-1.0,.03)];B.pres and B.bute(q)
    k0,k1=2.6,11.6;W=[i for i in range(n) if k0<=sg_[i]<=k1]                          # the mechanics' way: planks and a rail outside, from the station to the top
    for i in W: q=[at(i,1.0,.04),at(i,2.05,.04),at(i+1,2.05,.04),at(i+1,1.0,.04)];quad(B,q,up[i],W_,0,bute=B.pres);quad(B,[p-up[i]*.08 for p in q],-up[i],W_,0)
    st=max(1,round(1./ds));V_=W[::st]+[W[-1]+1];[B.barre(at(a,2.0,h),at(b_,2.0,h),tuple(up[a]),.05,.06,PE,JAUNE) for a,b_ in zip(V_,V_[1:]) for h in((.55,1.05) if not B.loin else (1.05,))];B.loin or [B.barre(at(a,2.0,-.1),at(a,2.0,1.05),tuple(T[a%n]),.06,.06,PE,JAUNE) for a in V_];B.pres and [B.bute([at(a,2.0,.0),at(b_,2.0,.0),at(b_,2.0,1.05),at(a,2.0,1.05)]) for a,b_ in zip(V_,V_[1:])]
    # the bents
    pas=max(1,round(3.6/ds));G_=PC.BAT['gare'];inv=lambda u,v:(lambda a:((u-PC.GH['u'])*math.cos(a)+(v-PC.GH['v'])*math.sin(a),-(u-PC.GH['u'])*math.sin(a)+(v-PC.GH['v'])*math.cos(a)))(math.radians(PC.GH['a']));gx,gy=inv(G_['u'],G_['v']);BE=[]
    def libre(p,z,i):
        if abs(p[0]-gx)<9.8 and abs(p[1]-gy)<3.75 or abs(abs(p[0]-gx)-11.2)<2.6 and abs(p[1]-gy)<1.3: return False
        d=np.hypot(C_[:,0]-p[0],C_[:,1]-p[1]);return not ((d<1.5)&(C_[:,2]<z-1.2)).any()
    for i in range(0,n-pas//2,pas):
        w_=2.0 if k0<=sg_[i]<=k1 else 1.15;h=C_[i][2]-.36;ev=.10*max(0,h-3);F=[(-1.05,-1.15-ev),(1.05 if w_<1.5 else 2.0,w_+.05+ev)];f=[]
        for a,b_ in F:
            hd=at(i,a,-.36);ft=C_[i]+S_[i]*b_;ft=V3(ft[0],ft[1],-1.6)
            if libre(ft,h,i): B.barre(ft,hd,tuple(T[i]*[1,1,0]),.2,.2,BC,0);B.pres and B.bute_barre(V3(*ft),V3(*hd),.1);f.append((ft,hd));B.loin or bx(B,SOL,ft[0]-.3,ft[0]+.3,ft[1]-.3,ft[1]+.3,-1.6,.12,BB,"xXyYZ")
        B.barre(at(i,-1.15,-.42),at(i,w_+.1,-.42),(0,0,1),.18,.22,BC,0);BE.append((i,f))
        if len(f)==2 and not B.loin:
            m=max(1,int((h-1.8)/2.7));pt=lambda e,z:e[0]+(e[1]-e[0])*((z+1.6)/(e[1][2]+1.6))
            for k in range(m+1):
                z=2.5+k*(h-2.5)/max(1,m)
                if z<h-.3: B.barre(pt(f[0],z),pt(f[1],z),(0,0,1),.12,.2,BC,0)
                if k<m or h<4.5: z2=min(h,z+(h-2.5)/max(1,m));z2>z+.8 and (B.barre(pt(f[0],z),pt(f[1],z2),(0,0,1),.08,.16,BC,0),B.pres and B.barre(pt(f[1],z),pt(f[0],z2),(0,0,1),.08,.16,BC,0))
    if B.pres: json.dump([[round(q,2) for q in PC.tourne([(e[0][0],e[0][1])],PC.GH['u'],PC.GH['v'],PC.GH['a'])[0]] for i,f in BE for e in f],open(D+'donnees/gh_pieds.json','w'))
    for (i,f),(j,g) in zip(BE,BE[1:]+BE[:1]):          # ledgers and braces from bent to bent, painted panels at the foot of the outer side
        if len(f)<2 or len(g)<2 or np.linalg.norm(f[0][0][:2]-g[0][0][:2])>6: continue
        pt=lambda e,z:e[0]+(e[1]-e[0])*((z+1.6)/(e[1][2]+1.6));h=min(f[0][1][2],g[0][1][2])
        for s in(0,1):
            Zs=[z for z in np.arange(2.8,h-.6,2.9)];[B.barre(pt(f[s],z),pt(g[s],z),(0,0,1),.12,.18,BC,0) for z in Zs];B.loin or [B.barre(pt(f[s],z),pt(g[s],min(h-.2,z+2.9)),(0,0,1),.08,.14,BC,0) for z in Zs[::1]]
        o=C_[i];
        if o[1]>9.6:          # one straight painted skirt under the climb, nothing else
            a,b_=pt(f[1],0),pt(g[1],0);r,_=repere((a[0],a[1]),(b_[0],b_[1]));L=math.dist(a[:2],b_[:2]);m=max(2,round(L/.45)) if B.pres else 2;K_=(BT,BC);[B.boite(r,L*q/m,L*(q+1)/m,-.8,2.5,-.03,.03,K_[q%2],"xXyYzZ" if B.pres else "zZY") for q in range(m)];B.bloc(r,0,L,-.8,2.5,-.05,.05);B.loin or (B.boite(r,0,L,2.42,2.56,-.08,.08,PE,"xXyYzZ",JAUNE),(i//pas)%3==0 and [ec(B,q,('af%d'%((i//pas)//3%6)),L/2 if s>0 else -L/2,1.35,1.2,dz=.012) for q,s in((r.a(0,0,.03),1),(R(tuple(r.p(0,0,-.03)),tuple(-r.x),tuple(r.y)),-1))])
    i=int(np.argmin(np.abs(sg_-.55)));[(lambda c,t:wagon(B,c[0],c[1],c[2]+.06,0,t))(C_[(i+round(2.75*k/ds))%n],(JAUNE,ROUGE,ROUGE)[2-k]) for k in range(3)];i=int(np.argmin(np.abs(sg_-1.7)))
    [(lambda c,t:wagon(B,c[0],c[1],c[2]+.06,0,t))(C_[(i+round(2.75*k/ds))%n],BLEU) for k in range(2)];i=int(np.argmin(np.abs(sg_-10)));c=at(i,0,.1);[fanion(B,*at(int(np.argmin(np.abs(sg_-q))),2.0,1.0),t,1.6) for q,t in((8.9,ROUGE),(9.5,JAUNE),(10.3,CIELP),(11.,ROUGE))]
exec(open(D+'donnees/fac_gf.py',encoding='utf8').read())      # les facades, 29 dec.
BA_=PC.BAT
FB={**{n:imm2(n) for n in ST},
 'entree':maison('entree',[0,3.4,6.8],STE,BL_,DL,[None,['mfffffffm','mfm','mfffffffm','mfm']],E_CL,(13.15,-.36),e_deco,e_meub,rdc=e_rdc),
 'glaces':maison('glaces',[0,3.6],STG,0,CA,[['d    d','fdf','ffdff','fff']],G_CL,(-7.1,1.64),g_deco,g_meub),
 'hante':maison('hante',[0,3.4,6.8],STH,0,PQ_,[['fdf','ffff','ffdff','dff'],['ff ff','mfff','fffff','ffff']],H_CL,(5.9,2.64),h_deco,h_meub),
 'cirque':cirque,'manege':carrousel,'roue':grande_roue,'chute':chute,'phare':phare,'gare':gare,'coaster':grand_huit,
 'autos':salle('autos',3.7,[(-1.08,3.6),(-.5,5.2),(0,5.7),(.5,5.2),(1.08,3.6)],CR_E,FK.T_ROUGE,FK.T_VERT,MS,['O','GdG','O','GdG'],m_autos,toit='ind_tole',cadres=5.),
 'jeux':salle('jeux',6.3,[(-1,6.4),(-.3,7.6),(.3,7.6),(1,6.4)],FK.ROUGE_B,FK.T_CREME,FK.T_VERT,PQ_,['VdV','GdV','GdGG','GG'],m_jeux,toit='ind_tole',ens=(0,'jeux',.5,4.6,6.1)),
 'hangar':salle('hangar',5.6,arcp(5.7,8.6),BR_,FK.T_CREME,FK.T_VERT,MS,['DHD','D','HdHH','D'],m_hangar,mezz=(-10.7,2.6,4.6,6.7,2.9,-9.8,1),ens=(0,'atelier',.5,4.2,3.))}
kit31.NEUVES[BB]=FK.PIERRE      # pierre lisse : l'image du beton banche a des trous de coffrage (points noirs sur les bords)
def mur_pal(q):
    """a piece of the painted fence, heights taken from the ground (enceinte.json): upright boards whose heads follow the slope, two rails, posts with a ball; high striped posts at the openings"""
    def poteau(B,o,s,b_,h,c,t):
        B.boite(o,s-c,s+c,b_,h,-c,c,PE,'xXzZY',t);B.bloc(o,s-c,s+c,b_,h,-c,c);k=o.p(s,h+c*1.1,0);B.loin or boule(B,*k,c*1.35,JAUNE if t!=JAUNE else CREME,8)
    def f(B):
        for m in q['murs']:
            e=m['e'];o=R((m['p'][0],m['p'][1],0.),(e[0],e[1],0.),(0,0,1));k0=round((m['p'][0]*e[0]+m['p'][1]*e[1])/.4);sg=1. if o.z[0]*m['n'][0]+o.z[1]*m['n'][1]>0 else -1.;N=m['N'] if not B.loin or not m['N'] else m['N'][::2]+([m['N'][-1]] if len(m['N'])%2==0 else [])
            for j,((a,ga,ta),(b_,gb,tb)) in enumerate(zip(N,N[1:])):
                n=5 if B.pres else 2 if B.moyen else 1;F=lambda u:(a+(b_-a)*u,ga+(gb-ga)*u,ta+(tb-ta)*u)
                for i in range(n):
                    (u,gu,tu),(v,gv,tv)=F(i/n),F((i+1)/n);h=.09*((i+j*n)%2) if B.pres else .04;mt=(BR_,BC)[(j*n+i)//2%2] if B.pres else (BR_,BC)[(j*n+i)%2];g_=.006 if B.pres else 0.
                    for z,rv in((.03,0),(-.03,1)): B.face(o,[(u+g_,gu,z),(v-g_,gv,z),(v-g_,tv+h,z),(u+g_,tu+h,z)][::-1 if rv else 1],mt)
                    if B.pres: FK._tri(B,[o.p(u+g_,tu+h,.03),o.p(v-g_,tv+h,.03),o.p(v-g_,tv+h,-.03),o.p(u+g_,tu+h,-.03)],mt,0,(0,0,1.))
                B.loin or [B.barre(o.p(a,ga+1.+y if y<1 else ta-.3,sg*.07),o.p(b_,gb+1.+y if y<1 else tb-.3,sg*.07),(0,0,1),.1,.08,PE,CREME,False) for y in(.45,2.)];B.loin or B.barre(o.p(a,ta-.16,-sg*.05),o.p(b_,tb-.16,-sg*.05),(0,0,1),.1,.05,PE,JAUNE,False)
                B.bute([o.p(a,ga,0),o.p(b_,gb,0),o.p(b_,tb,0),o.p(a,ta,0)])
            [poteau(B,o,s,b_,h,.09,CREME) for s,b_,h in m['pil']]
            for L,k,g0,g1,g2,g3,g4,g5 in [p_ for p_ in m['por'] if p_[1]=='rue']: h=max(g2,g3)+3.3;[(poteau(B,o,s,g-1.,h,.2,ROUGE),B.loin or [B.boite(o,s-.21,s+.21,h-3.+y,h-2.7+y,-.21,.21,PE,'xXzZ',CREME) for y in(.3,.9,1.5,2.1,2.7)]) for s,g in((-.12,g2),(L+.12,g3))]
    return f
if os.path.exists(D+'donnees/enceinte.json'): FB.update({'mur%d'%k:mur_pal(q) for k,q in enumerate(json.load(open(D+'donnees/enceinte.json')))})
if __name__=='__main__':
    v='vite' in sys.argv;S0=list(PC.BAT);PC.BAT['coaster']=dict(PC.GH,g='M',Z=[2.5],P=PC.GH['P'])
    for n in [a for a in sys.argv[1:] if a!='vite'] or FB:
        nm='entrepot_gf_'+n
        try: BATT.pop(nm,None);P=Paquet();fab(P,nm,FB[n],3 if v else 12);nm in BATT and P.assets[nm].update(battants=BATT[nm][:1]);nm in BATT and fab(P,'tf_porte',KIT['tf_porte'],8);ecrit(P,nm)
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-600:],flush=True)
