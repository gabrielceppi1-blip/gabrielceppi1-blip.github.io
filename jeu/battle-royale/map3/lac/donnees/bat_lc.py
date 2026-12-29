"""bat_lc.py [chapelle hangar passerelle pontet quai kit herbe] : les constructions du lac et le petit kit (saule, roseaux, barque retournee) -> pret/entrepot_lc_<nom>, pret/lc_kit. Repere local de plan_lc.BAT. bash py.sh bat_lc.py …"""
import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/lac/donnees')
from base_lc import *
import base_lc as BM,plan_lc as PL,json
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/lac/';E_='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
def mat(n,c,k,fil=None,nor='lc_pl_nor.webp',ar='lc_pl_arm.webp'):
    m='ind_im_enduit_lc_'+n;MATL[m]=dict(couleur=c+'_col.webp',relief=nor,rugosite_metal=ar,rugosite=.85,metal=0.,verre=False);COTE[m]=k
    if fil: FIL[m]=fil
    return m
RB,RR,CV,BL=[mat(n,'lc_'+n,2.,'v') for n in('rb','rr','cv','bl')];EN=dict(nor='im_enduit_nor.webp',ar='im_enduit_arm.webp');CB,CG=mat('cb','lc_cb',3.,nor='im_enduit_nor.webp'),mat('cg','lc_cg',3.,**EN);TV=dict(nor='bo_tav_nor.webp',ar='bo_tav_arm.webp');TB,TR=mat('tb','lc_tb',2.4,**TV),mat('tr','lc_tr',2.4,**TV);PON=mat('po','lc_po',2.4,'v','lc_po_nor.webp','lc_pl_arm.webp')
_t=open(E_+'rue/donnees/base27.py',encoding='utf8').read();exec('def colimacon'+_t.split('\ndef colimacon')[1].split('\ndef marches')[0])
rad=math.radians
def garde_w(B,P,h=1.02,t=CREM,pas=2.):
    """a white wooden rail"""
    P=[u3(p) for p in P];up=u3((0,0,h))
    for a,b_ in zip(P,P[1:]):
        L=np.linalg.norm(b_-a)
        if L<.05: continue
        B.bute_barre(a+up,b_+up,.05);B.bute_barre(a+up*.5,b_+up*.5,.05);B.barre(a+up,b_+up,Z3,.15,.06,PE,t,False)
        if B.loin: continue
        k=max(1,round(L/pas));[B.barre(a+(b_-a)*i/k,a+(b_-a)*i/k+up,X3,.10,.10,PE,t,False) for i in range(k+1)];[B.barre(a+up*q,b_+up*q,Z3,.045,.09,PE,t,False) for q in((.2,.42,.64) if B.pres else (.42,))]
def muret(B,x0,x1,y0,y1,h=.62,z=-1.): bx(B,SOL,x0,x1,y0,y1,z,h,PIB,'xXyY',0,True);bx(B,SOL,x0-.05,x1+.05,y0-.05,y1+.05,h,h+.1,PIE,'xXyYzZ' if not B.loin else 'Z')
def pilier_(B,x,y,h=1.5,a=.34): bx(B,SOL,x-a,x+a,y-a,y+a,-1.2,h,PIB,'xXyY',0,True);bx(B,SOL,x-a-.08,x+a+.08,y-a-.08,y+a+.08,h,h+.16,PIE,'xXyYzZ')
def bouee(B,r,x,y,z=.1,ra=.33,w=.075):
    if B.loin: return
    for k in range(8): B.tube([r.p(x+ra*math.cos(rad(45*k+45*i/3)),y+ra*math.sin(rad(45*k+45*i/3)),z) for i in range(4 if B.pres else 2)],w,PE,6 if B.pres else 4,ROU if k%2 else CREM)
def vant(B,r,x0,y0,w,h,m,z=.06):
    if B.loin: return
    FA_(B,r,x0,x0+w,y0,y0+h,z,z+.05,m,'xXyYZ')
    if B.pres: [FA_(B,r,*q,z+.05,z+.08,PE,'xXyYZ',CREM) for q in((x0,x0+w,y0,y0+.12),(x0,x0+w,y0+h-.12,y0+h),(x0,x0+.1,y0+.12,y0+h-.12),(x0+w-.1,x0+w,y0+.12,y0+h-.12),(x0+.1,x0+w-.1,y0+h*.45,y0+h*.45+.1))]
def anneau(B,ri,fo,z0,ep,m,mb,c=(0.,0.),n=24,ph=7.5,bord=None):
    """a floor with a round hole; fo(angle) = its outer edge"""
    G=[ph+360*i/n for i in range(n+1)];P=lambda g,r_,z:(c[0]+r_*math.cos(rad(g)),c[1]+r_*math.sin(rad(g)),z)
    for a,b_ in zip(G,G[1:]):
        o,o2=fo(a),fo(b_);mi_=lambda s:(ri+(o-ri)*s,ri+(o2-ri)*s)
        for s0,s1 in(((0,.5),(.5,1)) if B.pres and o-ri>2.5 else ((0,1),)): (i0,i1),(j0,j1)=mi_(s0),mi_(s1);quad(B,[P(a,i0,z0),P(a,j0,z0),P(b_,j1,z0),P(b_,i1,z0)],Z3,m,bute=True);B.loin or quad(B,[P(a,i0,z0-ep),P(a,j0,z0-ep),P(b_,j1,z0-ep),P(b_,i1,z0-ep)],(0,0,-1),mb,bute=True)
        g=rad((a+b_)/2);B.loin or quad(B,[P(a,ri,z0-ep),P(b_,ri,z0-ep),P(b_,ri,z0),P(a,ri,z0)],(-math.cos(g),-math.sin(g),0),mb)
def lod(f,n,l):
    j=json.load(open(E_+f+'.json'));b_=open(E_+f+'.bin','rb').read();o=[]
    for p in j['assets'][n]['parts'][l]: g=lambda t,k,m:np.frombuffer(b_,t,p['n']*m,p[k]).reshape(-1,m).astype(float);o.append((p['m'],g('<u2','p',4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']),g('i1','r',4)[:,:3]/127.,g('<f4','u',2),np.frombuffer(b_,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int).reshape(-1,3)));MATL[p['m']]=j['mats'][p['m']];COTE[p['m']]=1.
    return o
def coque(t,s):
    """the upturned hull: t from the stern (0) to the stem (1), s from the keel (0) to the gunwale (1); half a section"""
    b=.80*(1-((t-.42)/.58)**2.5) if t>.42 else .80-.24*((.42-t)/.42)**2;b=max(b,.012);q=max(0.,(t-.55)/.45);a=s*math.pi/2;zg=.05*(1-(2*t-1)**2);H=.70-.09*(2*t-.9)**2
    return np.array([-2.2+4.25*t+.32*s*q*q,b*((1-.8*q)*math.sin(a)+.8*q*s),zg+(H-zg)*((1-.7*q)*math.cos(a)**.85+.7*q*(1-s))])
def barque(m):
    def f(B):
        nt,ns=(18,6) if B.pres else (10,6) if B.moyen else (6,3);T=[i/nt for i in range(nt+1)];e=1e-3
        def pn_(t,s,c):
            t0,s0=min(max(t,e),1-e),min(max(s,e),1-e);n=N3(np.cross(coque(t0+e,s0)-coque(t0-e,s0),coque(t0,s0+e)-coque(t0,s0-e)));n=n*(1,-1,1) if n[1]<0 and s>.3 else n;n=-n if n[2]<-.05 or (n[1]<0) else n;return coque(t,s)+n*c,n
        for sg in(1,-1):
            for i in range(ns):
                s0,s1=i/ns,(i+1)/ns;col=.1*(1 if i==ns-1 else 2*(i%5));lap=0. if B.loin else .02
                for a,b_ in zip(T,T[1:]):
                    K=[pn_(a,s0,lap if i else 0.),pn_(b_,s0,lap if i else 0.),pn_(b_,s1,0.),pn_(a,s1,0.)];P=np.array([k[0]*(1,sg,1) for k in K]);N=np.array([k[1]*(1,sg,1) for k in K]);U=np.array([(col+.006,P[0][0]/2),(col+.006,P[1][0]/2),(col+.094,P[2][0]/2),(col+.094,P[3][0]/2)])
                    o=[0,1,2,3] if np.cross(P[1]-P[0],P[2]-P[0])@N[0]>0 else [3,2,1,0];B.tri(m,P[o],N[o],U[o],0)
                    if i and B.pres: q=[pn_(a,s0,0.)[0]*(1,sg,1),pn_(b_,s0,0.)[0]*(1,sg,1),P[1],P[0]];FA._tri(B,q,POU,0,(0,sg*.2,1))
            for a,b_ in zip(T,T[1:]): B.loin or B.barre(coque(a,1.)*(1,sg,1)+(0,sg*.015,.03),coque(b_,1.)*(1,sg,1)+(0,sg*.015,.03),Z3,.05,.06,PE,CREM,True)
            for a,b_ in zip((0,.3,.6,.85),(.3,.6,.85,1.)):
                for s0,s1 in((0,.5),(.5,1)): Q=[coque(*q)*(1,sg,1) for q in((a,s0),(b_,s0),(b_,s1),(a,s1))];B.bute(Q if np.cross(Q[1]-Q[0],Q[2]-Q[0])[2]+sg*np.cross(Q[1]-Q[0],Q[2]-Q[0])[1]>0 else Q[::-1])
        S_=[coque(0.,s/8) for s in range(9)];Q=[p*(1,-1,1) for p in S_[::-1]]+S_[1:];FA._tri(B,Q,PLA,0,(-1,0,0));B.bute([Q[k] for k in(0,4,8,12,16)][::-1])
        for a,b_ in zip(T,T[1:]): B.barre(coque(a,0.)+(0,0,.03),coque(b_,0.)+(0,0,.03),Z3,.06,.11,POU,0,True)
        for a,b_ in((0,.34),(.34,.67),(.67,1.)): B.barre(coque(1.,a)+(.02,0,0),coque(1.,b_)+(.02,0,0),(1,0,0),.06,.09,POU,0,True)
        B.bloc(SOL,-2.1,1.1,-.55,.55,0,.45)
    return f

GR=FA.T_VERT
# ---------------------------------------------------------------- 1. la chapelle : nef, clocher carre, escalier rond, tribune, chambre des cloches
TS=PIB
def lancette(B,r,q,num=0):
    """a tall window in a pale stone frame with a pointed head"""
    a,b_,c,d=q;verr(B,r,q,num,GR,None)
    if B.loin: return
    l=.17
    for k in((a-l,a,c-.02,d),(b_,b_+l,c-.02,d)): FA_(B,r,*k,-.06,.07,PIE,'xXyYzZ')
    FA_(B,r,a-l-.08,b_+l+.08,c-.16,c,-.06,.13,PIE,'xXyYzZ');m=(a+b_)/2;h=.42
    P=[(a-l,d),(b_+l,d),(b_+l,d+.12),(m,d+h),(a-l,d+.12)];B.face(r,[(*p,.07) for p in P],PIE);[B.face(R(r.p(*p,0),N3(u3(r.p(*q_,0))-u3(r.p(*p,0))),r.z),[(0,0,0),(0,.07,0),(math.dist(p,q_),.07,0),(math.dist(p,q_),0,0)][::-1],PIE) for p,q_ in((P[2],P[3]),(P[3],P[4]))]
def contrefort(B,r,x,h=3.6):
    FA_(B,r,x-.3,x+.3,-.65,h,0,.55,TS,'xXyYZ');B.bloc(r,x-.3,x+.3,-.65,h,0,.55)
    if B.loin: return
    B.face(R(r.p(x-.36,h,.62),r.x,N3(u3(r.p(0,.62,-.62))-u3(r.p(0,0,0)))),[(0,0,0),(.72,0,0),(.72,.9,0),(0,.9,0)],PIE);FA_(B,r,x-.36,x+.36,h-.07,h,-.02,.62,PIE,'xXyYZ');FA_(B,r,x-.36,x+.36,-.65,.55,0,.66,TS,'xXyYZ')
def chapelle(B):
    ze,h,Y,X1=5.4,3.5,3.6,9.2;zr=ze+h;zc,zt=6.8,9.9;C=(-2.6,0.)
    N_=dict(S=((0,-Y),(X1,-Y)),E=((X1,-Y),(X1,Y)),N=((X1,Y),(0,Y)),W=((0,Y),(0,-Y)));TT=dict(S=[(1.35,2.85,0,2.5),(4.35,5.25,1.35,4.0),(6.75,7.65,1.35,4.0)],E=[(2.85,4.35,1.9,5.0)],N=[(1.45,2.75,0,2.45),(3.95,4.85,1.35,4.0),(6.35,7.25,1.35,4.0)],W=[(2.85,4.35,0,2.5),(2.95,4.25,3.0,5.38)])
    for k,(p,q) in N_.items():
        if B.loin and k=='W': continue
        r,L=mur_p(B,p,q,-.6,ze,TS,TT[k],.42,CB)
        for i,t in enumerate(TT[k]):
            if k=='W': B.loin or cad(B,r,t,.1,-.46,.05,GR);continue
            if t[2]>1.: lancette(B,r,t,i)
            elif B.loin: FA_(B,r,*t,0,.03,BL,'Z')
            else:
                [FA_(B,r,*z,-.44,.10,PIE,'xXyYzZ') for z in((t[0]-.24,t[0],0,t[3]+.24),(t[1],t[1]+.24,0,t[3]+.24),(t[0],t[1],t[3],t[3]+.24))];vant(B,R(r.p(t[0]-.02,.02,.12),N3(-r.x*.9+r.z*.42),r.y),0,0,(t[1]-t[0])*.92,t[3]-.06,BL,0.);lampion(B,r,t[1]+.62,1.95);FA_(B,r,t[0],t[1],-.05,.02,-.42,.3,PIE,'xXYZ')
        if k in 'SN':
            [contrefort(B,r,x if k=='S' else L-x) for x in((3.55,6.0,8.75) if k=='S' else (3.5,5.95,8.75))]
            B.loin or (FA_(B,r,-.0,L+.05,ze-.22,ze-.02,0,.14,PIE,'xXyYZ'))
        if k in 'EW':
            G_=[(0,ze,0),(L,ze,0),(L/2,zr,0)];B.face(r,G_,TS);B.bute([r.p(*g) for g in G_]);B.loin or B.face(r,[(a,b_,-.42) for a,b_,_ in G_[::-1]],CB)
            if k=='E' and not B.loin:
                for s,(a,b_) in((-1,(0,L/2)),(1,(L,L/2))): B.barre(u3(r.p(a-s*-.12,ze-.05,-.12)),u3(r.p(b_,zr+.16,-.12)),r.z,.44,.2,PIE,0,True)
                FA_(B,r,L/2-.1,L/2+.1,zr+.1,zr+1.1,-.22,-.02,PIE,'xXyYzZ');FA_(B,r,L/2-.34,L/2+.34,zr+.6,zr+.8,-.22,-.02,PIE,'xXyYzZ')
    d=.42;zb=ze-h/Y*d
    for s in(-1,1): a,b_,c,e=(-.02,s*(Y+d),zb),(X1-.12,s*(Y+d),zb),(X1-.12,0,zr),(-.02,0,zr);pan_ard(B,*((a,b_,c,e) if s<0 else (b_,a,e,c)),(),BH,.13)
    ba(B,(.05,0,zr-.2),(X1-.2,0,zr-.2),.22,.28);B.loin or B.barre((0,0,zr+.05),(X1-.1,0,zr+.05),Z3,.2,.1,PE,FA.T_ACIER,True)
    # le clocher
    To=dict(S=((-5.2,-2.6),(0,-2.6)),W=((-5.2,2.6),(-5.2,-2.6)),N=((0,2.6),(-5.2,2.6)),E=((0,-2.6),(0,2.6)));ab=[(1.3,2.35,zc+.95,zt-.35),(2.85,3.9,zc+.95,zt-.35)]
    for k,(p,q) in To.items():
        T=list(ab) if k!='E' else [];T+=dict(W=[(2.3,2.9,3.2,4.7)],S=[(3.3,3.85,4.3,5.6)],N=[(1.3,1.85,1.2,2.5)]).get(k,[]);r,L=mur_p(B,p,q,-.6 if k!='E' else ze,zt,TS,T,.4,CB)
        for i,t in enumerate(T):
            if t[2]<zc: lancette(B,r,t,i);continue
            if B.loin: FA_(B,r,*t,0,.02,'ind_noir','Z');continue
            [FA_(B,r,*z,-.42,.06,PIE,'xXyYzZ') for z in((t[0]-.13,t[0],t[2],t[3]+.16),(t[1],t[1]+.13,t[2],t[3]+.16),(t[0],t[1],t[3],t[3]+.16),(t[0]-.18,t[1]+.18,t[2]-.13,t[2]))]
        if not B.loin: [FA_(B,r,-.07,L+.07,z,z+.17,0,.09,PIE,'xXyYZ') for z in((zc-.35,zt-.12) if k!='E' else (zt-.12,))]
        if k!='E' and not B.loin:
            for x in((.0,.55),(L-.55,L)): FA_(B,r,*x,-.6,5.2,0,.32,TS,'xXyYZ');B.face(R(r.p(x[0],5.2,.32),r.x,N3(u3(r.p(0,.6,-.32))-u3(r.p(0,0,0)))),[(0,0,0),(.55,0,0),(.55,.68,0),(0,.68,0)],PIE)
            B.pres and [FA_(B,r,x-.13,x+.13,zt+.05,zt+.3,.0,.28,PIE,'xXyYZ') for x in np.linspace(.35,L-.35,6)]
        k=='W' and not B.loin and (B.tour(u3(r.p(L/2,5.75,.02)),[(0,0)],PIE,4) if 0 else FA_(B,r,L/2-.55,L/2+.55,-.6,.9,.0,.22,TS,'xXyYZ'))
    pyramide(B,-2.6,0,3.02,zt+.26,5.6,FA.T_ACIER);B.loin or dalle_poly(B,rect(-5.0,-.2,-2.4,2.4),zt+.2,.12,(),m=BH,mb=BH)
    if B.loin: return
    dalle_poly(B,rect(.2,X1-.2,-Y+.2,Y-.2),0,.3,(),m=DL,mb=PIB);dalle_poly(B,rect(-5.,.45,-2.4,2.4),0,.3,(),m=DL,mb=PIB);s=25
    colimacon(B,C,.2,2.14,[(s,0),(s+290,3.),(s+360,3.),(s+650,zc),(s+650+155,zc)],m=PLA,mb=BH,noyau=(0,zc+1.0),marche=.17,tn=GR);bx(B,SOL,-.62,.44,-.95,.95,2.8,3.0,PLA,'xXyYzZ',0,True)
    fo=lambda g:2.24/max(abs(math.cos(rad(g))),abs(math.sin(rad(g))));anneau(B,2.13,fo,zc,.16,PLA,BH,C,n=24,ph=0.);garde_b(B,[(C[0]+q*math.cos(rad(112)),q*math.sin(rad(112)),zc) for q in(.3,2.05)])
    B.tour((C[0],0,8.55),[(.62,0),(.55,.1),(.44,.35),(.36,.7),(.24,.86),(0,.9)],PE,16 if B.pres else 9,JAUNE);ba(B,(-5.,0,9.55),(-.2,0,9.55),.2,.24);B.bloc(SOL,C[0]-.4,C[0]+.4,-.4,.4,8.55,9.4)
    # la tribune, les bancs, l'autel
    dalle_poly(B,rect(.4,3.0,-Y+.35,Y-.35),3.,.2,(),m=PLA,mb=BH);ba(B,(2.9,-Y+.3,2.7),(2.9,Y-.3,2.7),.2,.22);[pot(B,2.9,y,0,2.65,.2) for y in(-1.75,1.75)];garde_b(B,[(2.92,-Y+.45,3.),(2.92,Y-.45,3.)],1.,True,GR)
    for x in(3.9,5.2,6.5):
        for y0,y1 in((-2.75,-.75),(.75,2.75)): bx(B,SOL,x,x+.4,y0,y1,.42,.48,PLA,'xXyYzZ');bx(B,SOL,x-.06,x,y0,y1,.42,.95,PLA,'xXyYzZ');[bx(B,SOL,x-.05,x+.4,y-.03,y+.03,0,.45,PLA,'xXyY') for y in(y0+.1,y1-.1)];B.bloc(SOL,x-.06,x+.4,y0,y1,0,.6)
    bx(B,SOL,7.55,X1-.42,-Y+.42,Y-.42,0,.16,PIE,'xZ',0,True);bx(B,SOL,8.0,8.6,-.9,.9,.16,1.1,TS,'xXyY',0,True);bx(B,SOL,7.92,8.68,-1.,1.,1.1,1.2,PIE,'xXyYzZ')
    [ferme_b(B,x,Y-.35,ze-.05,.25,zr-.35,.17) for x in(3.6,6.3)];B.dedans.append((0,-Y,X1,Y,0,ze+1.5));B.dedans.append((-5.2,-2.6,0,2.6,0,zc));[lampe(B,x,0,ze-.2,1.5,9.) for x in(3.6,6.3)];lampe(B,1.6,0,2.78,.9,5.);[B.lampes.append((C[0]+1.7*math.cos(rad(g)),1.7*math.sin(rad(g)),z,(.95,.82,.62),5.5,False)) for g,z in((60,2.2),(230,3.9),(20,5.2),(200,8.6))]
# ---------------------------------------------------------------- 2. le hangar a bateaux, son ponton, trois vraies barques
_T={};CUR=['']
def fond(n,x,y):
    """height of the real ground under a pile, in the frame of the building"""
    if not _T: z=np.load(D+'essai/terrain.npz');_T.update(h=z['z'])
    b=PL.BAT[n];a=rad(b['a']);u=b['u']+x*math.cos(a)-y*math.sin(a);v=b['v']+x*math.sin(a)+y*math.cos(a);i=min(max((u+111)/1.5,0),147.9);j=min(max((v+105)/1.5,0),139.9);p,q=int(i),int(j);f,g=i-p,j-q;h=_T['h'];return float((h[p,q]*(1-f)+h[p+1,q]*f)*(1-g)+(h[p,q+1]*(1-f)+h[p+1,q+1]*f)*g)-b['z']
def pieu(B,x,y,h=-.1,ra=.13,z=None): z=min(fond(CUR[0],x,y)-.9,h-.3);B.tube([(x,y,z),(x,y,h)],ra,POU,8 if B.pres else 5 if B.moyen else 4);B.bloc(SOL,x-ra,x+ra,y-ra,y+ra,z,h,'xXyY')
def bateau(B,x,y,z,a,k='pr_barque',l='moyen'):
    r=rad(a);c,s=math.cos(r),math.sin(r);M=np.array([[c,-s,0],[s,c,0],[0,0,1.]])
    for m,P,N,U,I_ in lod('transport/pret/tv_kit',k,l if B.pres else 'moyen' if B.moyen else 'far'): B.tri(m,P@M.T+(x,y,z),N@M.T,U,0,I_)
    q=sols(x,y,z,a);B.bloc(q,-2.5,2.3,-.85,.85,.45,.95);B.bloc(q,-2.5,2.3,.62,.85,.45,1.3);B.bloc(q,-2.5,2.3,-.85,-.62,.45,1.3)
def bouee(B,r,x,y,z=.1,ra=.33,w=.075):
    if B.loin: return
    for k in range(8): B.tube([r.p(x+ra*math.cos(rad(45*k+45*i/3)),y+ra*math.sin(rad(45*k+45*i/3)),z) for i in range(4 if B.pres else 2)],w,PE,6 if B.pres else 4,ROU if k%2 else CREM)
def ponton(B,x0,x1,y0,y1,bord=True):
    dalle_poly(B,rect(x0,x1,y0,y1),0,.12,(),pas=3.2,m=PON,mb=BH);n=max(1,round((x1-x0)/3.4))
    for i in range(n+1):
        x=x0+.25+(x1-x0-.5)*i/n;[pieu(B,x,y,.0) for y in(y0+.12,y1-.12)];ba(B,(x,y0-.1,-.24),(x,y1+.1,-.24),.16,.2)
    bord and not B.loin and [B.barre((x0,y,-.07),(x1,y,-.07),Z3,.07,.2,POU,0,True) for y in(y0-.03,y1+.03)]
def hangar(B):
    ze,h,Y=3.2,3.4,5.;zr=ze+h;x0,x1=-7.,6.
    dalle_poly(B,rect(-1.,6.,-5.,5.),0,.3,(),pas=3.2,m=PON,mb=BH);bx(B,SOL,-1.06,6.02,-5.02,5.02,-.9,-.12,PIB,'xXyY',0,True);[ponton(B,-7.,-1.,*q) for q in((-5.,-2.1),(2.1,5.))];ponton(B,-18.,-7.,-5.,-2.8);ponton(B,-22.5,-18.,-6.4,-1.4)
    Q_=dict(S=((x0,-Y),(x1,-Y)),E=((x1,-Y),(x1,Y)),N=((x1,Y),(x0,Y)));TT=dict(S=[(1.3,2.7,1.05,2.25),(5.0,6.4,1.05,2.25),(9.4,10.8,1.05,2.25)],E=[(1.1,3.7,0,2.55),(6.3,7.9,1.05,2.25)],N=[(2.2,3.6,1.05,2.25),(6.6,8.0,1.05,2.25),(10.3,11.7,1.05,2.25)])
    for k,(p,q) in Q_.items():
        r,L=mur_p(B,p,q,-.1,ze,BL,TT[k],.12,BH);T=TT[k]
        for i,t in enumerate(T):
            if t[2]>1.: verr(B,r,t,i,CREM,None);cad(B,r,t,.12,-.05,.06,CREM,True)
            elif B.loin: FA_(B,r,*t,0,.02,CV,'Z')
            else: cad(B,r,t,.16,-.14,.08,CREM);[vant(B,R(r.p(x,.03,.09),N3(r.x*s*.94+r.z*.34),r.y) if s>0 else R(r.p(x,.03,.09)-r.x*1.22,r.x,r.y),0,0,1.25,2.45,CV,0.) for x,s in((t[1]+.14,1),(t[0]-.16,-1))];ens(B,r,'cafe',L/2,ze+.62,4.2,.05);lampion(B,r,4.6,1.9)
        [FA_(B,r,x-.08,x+.08,-.1,ze,0,.05,PE,'xXZ',CREM) for x in(.08,L-.08)];FA_(B,r,0,L,-.12,.22,0,.045,PE,'xXYZ',CREM) if k!='E' else None
        if k=='E': G_=[(0,ze,0),(L,ze,0),(L/2,zr,0)];B.face(r,G_,BL);B.bute([r.p(*g) for g in G_]);B.loin or B.face(r,[(a,b_,-.12) for a,b_,_ in G_[::-1]],BH);t=(4.35,5.65,4.35,5.35);verr(B,r.a(0,0,.17),t,3,CREM,None);cad(B,r,t,.12,0,.07,CREM,True)
    # le pignon ouvert sur l'eau : porte haute du grenier, poutre et palan
    r=R((x0,Y,0),(0,-1,0),Z3);w=1.;zt=5.25;zp=lambda x:ze+h*(1-abs(x-Y)/Y);PP=[[(0,ze),(Y-w,ze),(Y-w,zp(Y-w))],[(Y+w,ze),(2*Y,ze),(Y+w,zp(Y+w))],[(Y-w,zt),(Y+w,zt),(Y+w,zp(Y+w)),(Y,zr),(Y-w,zp(Y-w))]]
    for P in PP: B.face(r,[(*p,0) for p in P],BL);B.bute([r.p(*p,0) for p in P]);B.loin or (B.face(r,[(*p,-.12) for p in P[::-1]],BH),B.bute([r.p(*p,-.12) for p in P[::-1]]))
    FA_(B,r,0,2*Y,ze-.42,ze-.0,-.14,.05,POU,'xXyYzZ')
    if not B.loin: cad(B,r,(Y-w,Y+w,ze-.2,zt),.13,-.14,.07,CREM);ens(B,r,'cafe',Y,2.98,3.6,.06)
    d=.75;zb=ze-h/Y*d;xw,xe=x0-1.5,x1+.7
    for s in(-1,1): a,b_,c,e=(xw,s*(Y+d),zb),(xe,s*(Y+d),zb),(xe,0,zr+.04),(xw,0,zr+.04);pan_ard(B,*((a,b_,c,e) if s<0 else (b_,a,e,c)),(),BH,.12,TB);B.loin or [B.barre((x,s*(Y+d),zb-.05),(x,0,zr-.02),X3,.06,.26,PE,CREM,True) for x in(xw,xe)]
    B.loin or B.barre((xw-.02,0,zr+.09),(xe+.02,0,zr+.09),Z3,.22,.09,PE,GR,True)
    # le lanternon
    bx(B,SOL,-.9,.5,-.7,.7,zr-.62,zr+.75,CV,'xXyYz');ba(B,(xw+.1,0,zr-.2),(xe-.1,0,zr-.2),.24,.3);pyramide(B,-.2,0,.98,zr+.75,1.15,GR)
    for x,y in((x0+.1,-2.1),(x0+.1,2.1),(x0+.1,Y-.1),(x0+.1,-Y+.1)): pot(B,x,y,-.1,ze-.3,.2)
    bateau(B,-4.1,0,-1.30,180,'pr_barque','near');bateau(B,-12.4,-1.25,-1.30,4,'pr_barque2');bateau(B,-14.6,-6.75,-1.30,183,'pr_barque')
    if B.loin: return
    ba(B,(-8.6,0,zr-.75),(-5.,0,zr-.75),.18,.22);B.tube([(-8.35,0,zr-.8),(-8.35,0,3.9)],.025,PE,4,FA.T_ACIER);B.tour((-8.35,0,3.6),[(0,0),(.1,.05),(.12,.18),(.05,.32),(0,.34)],PE,8,FA.T_ACIER)
    lz=2.95;dalle_poly(B,rect(-6.88,.8,-3.7,3.7),lz,.18,(),pas=3.2,m=PLA,mb=BH);[ba(B,(x,-Y+.1,lz-.3),(x,Y-.1,lz-.3),.18,.24) for x in(-5.,-2.9,-.9,.7)];[pot(B,.7,y,0,lz-.4,.18) for y in(-2.1,2.4)];escal(B,(4.7,1.2,0),(-1,0),3.9,lz,1.3,(1,1));garde_b(B,[(.72,-3.6,lz),(.72,.5,lz)]);garde_b(B,[(.72,1.9,lz),(.72,3.6,lz)]);garde_b(B,[(-6.8,-w+.02,lz),(-6.8,w-.02,lz)],.95)
    [garde_b(B,[(-6.8,y,lz),(.7,y,lz)],.8) for y in(-3.65,3.65)];[ferme_b(B,x,2.95,ze+1.35,.25,zr-.25,.17) for x in(3.4,)];r=FA.repere(*Q_['N'])[0];[bouee(B,r.a(0,0,-.32),x,1.7,.1) for x in(1.2,4.6)];r=FA.repere(*Q_['S'])[0];bouee(B,r,7.8,1.6,.09);bouee(B,r,3.8,1.6,.09)
    [B.barre((3.2+.22*i,-4.82,.05),(3.3+.22*i,-4.75,2.5),X3,.05,.05,PLA,0,True) for i in range(4)];B.dedans.append((x0,-Y,x1,Y,0,ze+1.));[lampe(B,x,y,z,1.5,9.) for x,y,z in((3.4,0,ze+1.2),(-3.4,-3.4,lz-.2),(-3.4,3.4,lz-.2),(-3.,0,5.7))]
    for x,y in((-7.4,-4.8),(-18.4,-1.6),(-22.2,-6.1),(-22.2,-1.7)): B.tour((x,y,0),[(.1,0),(.09,.42),(.13,.46),(.12,.56),(0,.58)],PE,8,ROU)
# ---------------------------------------------------------------- 3. la passerelle : 61 m de planches, une moitie manque au milieu
def passerelle(B):
    H_,w=30.6,.8;rg=np.random.default_rng(8);de=lambda x:-.24*max(0.,1-abs(x)/3.6)**1.2;X_=[-H_,-20.,-10.,-3.6,-1.8,0,1.8,3.6,10.,20.,H_]
    for a,b_ in zip(X_,X_[1:]):
        y1=.18 if abs(a+b_)/2<3.5 else w;za,zb=de(a),de(b_);q=[(a,-w,za),(b_,-w,zb),(b_,y1,zb),(a,y1,za)];B.bute(q);B.bute([(x,y,z-.14) for x,y,z in q[::-1]])
        if not B.pres: quad(B,q,Z3,PLA)
        [B.barre((a,y,za-.15),(b_,y,zb-.15),Z3,.13,.2,POU,0,True) for y in((-.6,.6) if y1==w else (-.6,.02))]
    if B.pres:
        x=-H_+.1
        while x<H_-.1:
            l=rg.uniform(.19,.27);m_=abs(x)<3.4;y1=(.18+rg.uniform(-.14,.05)) if m_ else w+rg.uniform(-.04,.06);z=de(x)+rg.uniform(-.008,.012);y0=-w-rg.uniform(-.03,.05);v=rg.uniform(-.02,.02)
            if m_ or rg.random()>.05: B.barre((x+v,y0,z-.03),(x-v,y1,z-.03),Z3,l,.05,PLA if rg.random()>.25 else POU,0,True)
            x+=l+.022
        for x,z1,a in((-2.6,-1.25,.35),(-.6,-1.4,-.25),(1.5,-1.2,.5),(2.7,-1.1,-.4)): B.barre((x,.25,-.28),(x+a,.95,z1),X3,.2,.045,PLA,0,True)
        B.barre((-3.3,.62,-.15),(-1.1,.85,-.95),Z3,.13,.2,POU,0,True)
    P=list(np.arange(-29.4,-3,4.25))+[-3.7,3.7]+list(np.arange(7.9,30,4.3))
    for x in P:
        g=x<0
        for s in(-1,1): ha=1.08 if (s>0)==g and abs(x)>3 else .02;pieu(B,x,s*.88,ha,.085)
        ba(B,(x,-1.02,-.32),(x,1.02,-.32),.13,.18);B.pres and abs(x)<24 and ba(B,(x,-.86,-1.6),(x,.86,-.45),.07,.1)
    for s,A_ in((1,[x for x in P if x<0]),(-1,[x for x in P if x>0])):
        for a,b_ in zip(A_,A_[1:]): B.barre((a,s*.88,1.),(b_,s*.88,1.),Z3,.07,.09,POU,0,True);B.loin or B.barre((a,s*.88,.52),(b_,s*.88,.52),Z3,.05,.08,POU,0,True);B.bute_barre((a,s*.88,1.),(b_,s*.88,1.),.05);B.bute_barre((a,s*.88,.52),(b_,s*.88,.52),.05)
    if not B.loin: B.barre((-3.7,.88,1.),(-1.9,1.02,.1),Z3,.07,.09,POU,0,True)
# ---------------------------------------------------------------- 4. le petit pont de la sortie, le ponton de l'ile
def pontet(B):
    H_=10.2;f=lambda x:.42*(1-(x/H_)**2);X_=np.linspace(-H_,H_,9 if not B.loin else 5)
    for a,b_ in zip(X_,X_[1:]):
        q=[(a,-1.,f(a)),(b_,-1.,f(b_)),(b_,1.,f(b_)),(a,1.,f(a))];quad(B,q,Z3,PLA,bute=True);quad(B,[(x,y,z-.14) for x,y,z in q],(0,0,-1),BH,bute=True)
        for s in(-1,1): B.barre((a,s*.95,f(a)-.16),(b_,s*.95,f(b_)-.16),Z3,.16,.34,POU,0,True)
    for s in(-1,1): garde_b(B,[(x,s*.93,f(x)) for x in X_],1.)
    [(pieu(B,x,s*.8,f(x)-.2,.15),ba(B,(x,-1.1,f(x)-.42),(x,1.1,f(x)-.42),.2,.22)) for x in(-3.8,3.8) for s in(-1,1)]
def quai(B):
    ponton(B,-7.,8.,-1.,1.)
    for x,y in((7.7,.8),(7.7,-.8),(2.,.85)): B.loin or B.tour((x,y,0),[(.1,0),(.09,.42),(.13,.46),(.12,.56),(0,.58)],PE,8,ROU)
TOUS=dict(chapelle=chapelle,hangar=hangar,passerelle=passerelle,pontet=pontet,quai=quai)
# ---------------------------------------------------------------- 5. le petit kit
SAU,ROS='ind_grille_lc_saule','ind_grille_lc_roseau';MATL[SAU]=dict(couleur='lc_saule_col.webp',rugosite=.9,metal=0.,verre=False);COTE[SAU]=1.;MATL[ROS]=dict(couleur='lc_roseau_col.webp',rugosite=.9,metal=0.,verre=False);COTE[ROS]=1.
def rideau(B,m,P,N,V):
    """a hanging strip seen from both sides; P: rows (left, right)"""
    for i in range(len(P)-1):
        q=np.array([P[i][0],P[i+1][0],P[i+1][1],P[i][1]],float);n=np.array([N[i],N[i+1],N[i+1],N[i]],float);u=np.array([(0,V[i]),(0,V[i+1]),(1,V[i+1]),(1,V[i])]);B.tri(m,q,n,u,0);B.tri(m,q[::-1],n[::-1],u[::-1],0)
def saule(B):
    rg=np.random.default_rng(6);B.tube([(0,0,-.15),(.06,.02,1.1),(.25,.08,2.5)],.34,ECO,10 if B.pres else 6);B.bloc(SOL,-.35,.4,-.35,.4,0,2.6)
    if not B.loin:
        for g in range(0,360,60 if B.pres else 90): c,s=math.cos(rad(g+12)),math.sin(rad(g+12));B.tube([(.25,.08,2.35),(.25+c*.8,.08+s*.8,3.9),(.25+c*1.9,.08+s*1.9,4.9)],.13,ECO,6 if B.pres else 4)
    n=(96,44,18)[0 if B.pres else 1 if B.moyen else 2];K=2.399963
    for k in range(n):
        g=k*K+rg.uniform(-.2,.2);q=math.sqrt((k+.5)/n);r0=.15+2.1*q;zt=6.3-1.5*q*q+rg.uniform(-.25,.25);r1=r0+rg.uniform(.55,1.15);zb=(rg.uniform(.7,1.9) if q>.45 else rg.uniform(2.3,3.4));w=rg.uniform(1.,1.35)*(1.75 if B.loin else 1.25 if B.moyen else 1.);c,s=math.cos(g),math.sin(g);t=np.array([-s,c,0])*w/2;o=np.array([.25,.08,0])
        L_=[(max(r0-.7,0),zt-.12),(r0,zt),(r1*.93,zt-.75),(r1+.12,(zt+zb)/2),(r1+.02,zb)] if not B.loin else [(max(r0-.7,0),zt-.1),(r1,zt-.6),(r1+.05,zb)];V=np.linspace(0,1,len(L_));P=[(o+(c*a,s*a,z)-t*(.6 if i==0 else 1),o+(c*a,s*a,z)+t*(.6 if i==0 else 1)) for i,(a,z) in enumerate(L_)];N=[N3(np.array([c*.75,s*.75,1.1-.75*v])) for v in V];rideau(B,SAU,P,N,V)
def roseaux(B):
    rg=np.random.default_rng(9)
    for k in range(9 if B.pres else 6 if B.moyen else 3):
        g=k*1.05+rg.uniform(-.3,.3);c,s=math.cos(g),math.sin(g);x,y=rg.uniform(-.55,.55,2);w,h=rg.uniform(1.3,1.7),rg.uniform(1.6,2.15);t=np.array([c,s,0])*w/2;d=np.array([-s,c,0])*rg.uniform(-.22,.22);p=np.array([x,y,-.05]);rideau(B,ROS,[(p+d+(0,0,h)-t,p+d+(0,0,h)+t),(p-t,p+t)],[(0,-.2,1),(0,-.2,.9)],[0.,1.])
KIT=dict(lc_barque=barque(RR),lc_saule=saule,lc_roseaux=roseaux)
def herbe(B):
    """the real ground, and the water the game itself would draw (eau_lc.cjs), for the viewer only"""
    z=np.load(D+'essai/terrain.npz');u,v,h,s,t,r_=[z[k] for k in 'uvzstr'];W_=np.fromfile(D+'essai/W.f32','<f4').reshape(241,241)-PL.ZL;MATL['ind_lc_sable']=dict(couleur='bf_sable_col.webp',relief='bf_sable_nor.webp',rugosite=.95,metal=0.,verre=False);COTE['ind_lc_sable']=2.4;MATL['ind_lc_eau']=dict(couleur='lc_eau_col.webp',rugosite=.12,metal=0.,verre=False);COTE['ind_lc_eau']=6.;MATL['ind_lc_roche']=dict(couleur='lc_roche_col.webp',rugosite=.95,metal=0.,verre=False);COTE['ind_lc_roche']=5.
    for i in range(u.shape[0]-1):
        for j in range(u.shape[1]-1):
            I_=((i,j),(i+1,j),(i+1,j+1),(i,j+1));m=lambda A:np.mean([A[k] for k in I_]);quad(B,[(u[k],v[k],h[k]) for k in I_],Z3,TER if m(t)>150 else 'ind_lc_roche' if m(r_)>125 else 'ind_lc_sable' if m(s)>115 else 'ind_herbe2')
    for i in range(6,234):
        for j in range(6,234):
            q=W_[i:i+2,j:j+2]
            if (q>-50).all(): quad(B,[(i-120,j-120,q[0,0]),(i-119,j-120,q[1,0]),(i-119,j-119,q[1,1]),(i-120,j-119,q[0,1])],Z3,'ind_lc_eau')
if __name__=='__main__':
    import traceback
    for n in sys.argv[1:] or [*TOUS,'kit','herbe']:
        t0=time.time();CUR[:]=[n]
        try:
            P_=Paquet();f=D+('essai/' if n=='herbe' else 'pret/')+('lc_kit' if n=='kit' else 'entrepot_lc_'+n)
            if n=='kit': [fab(P_,k,rentre(q),8) for k,q in KIT.items()]
            else: fab(P_,'entrepot_lc_'+n,rentre(TOUS.get(n,herbe)),2 if n=='herbe' else 8)
            MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};[q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(f,MT);print('OK',n,round(time.time()-t0),'s',os.path.getsize(f+'.bin')//1024,'Ko',{k:[sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']] for k,a in P_.assets.items()},'col',[a['col']['n'] for a in P_.assets.values()][:4],flush=True)
        except Exception: print('RATE',n,traceback.format_exc()[-900:],flush=True)
