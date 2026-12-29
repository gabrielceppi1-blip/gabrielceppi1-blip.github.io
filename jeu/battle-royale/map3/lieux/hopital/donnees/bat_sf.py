"""bat_sf.py : les batiments de SANG-FROID, d'apres plan_sf.py.  py.sh bat_sf.py [vite] [noms] -> pret/entrepot_sf_<nom>.json/.bin"""
from lib_sf import *
BAT,RDCF=PV_.BAT,PV_.RDCF;EP=.26;BATT={};rc=PV_.rc
_t=noms.lire('bat_vt.py');exec(_t[_t.index('def batt'):_t.index('ST={')].replace("CR['blanc']","Fb"))
import os
exec(_t[_t.index('def dessus'):_t.index('# ---------- la rangee')].replace("def dessus(B,n,z,P,T,S)","def dessus(B,n,z,P,T,S,OC=(),NM=5)").replace("[(1.8,3.1,z,z+2.36)]","[(b_-a-W14(a,b_)/2+o-.65,b_-a-W14(a,b_)/2+o+.65,z,z+2.36)]").replace("batt(nm,a-o+1.83,","batt(nm,b_-W14(a,b_)/2-.635,").replace("CR['blanc']","Fb").replace("    for p,q,t in(((a-o","    for p,q,t in () if a<-90 else(((a-o").replace("    dalle_poly(B,PV_.rc(a-.35","    if a>-90: dalle_poly(B,PV_.rc(a-.35").replace(",3.2)];X=",",3.2)]+list(OC);X=").replace("len(occ)>13","len(occ)>NM").replace("K=['clim','cheminee','pots','clim','verriere','table','linge','citerne','caisses','clim','cheminee','antenne','pots','caisses']","K=['clim','verriere','clim','antenne','clim','verriere','clim']"))
def batt(n,x,y,z,a): BATT.setdefault(n,[]).append(dict(x=round(x,3),y=round(y,3),z=z,a=a,w=1.27,h=2.34,s=1,o=95,m='sf_porte',t='metal',d=[round(x+.635*math.cos(math.radians(a)),3),round(y+.635*math.sin(math.radians(a)),3)],v='s'))
def sf_porte(B): feuille(B,R((0,0,0),(1,0,0),(0,0,1)),1.27,2.34,ORANGE);sn(B,R((0,0,0),(1,0,0),(0,0,1)),'sortie',.635,2.1,.7,None,.03)
W14=lambda a,b_:(b_-a-.14)/2
def style(m0,m,pan,bande,t,tv,fin=None,cas=True,mot=(),cour=(),ct=None): return dict(m0=m0,m=m,pan=pan,bande=bande,t=t,tv=tv,fin=fin,cas=cas,mot=mot,cour=cour,ct=ct)
def fac(B,p,q,z,zt,z2,mo,S,k,g=0,ext=(),cour=False):
    """one storey of one front: bays g wide window, G glazing, f window, l high window, b door-window, d door, D O openings, v shop window, a tall old window, c round child window, m wall"""
    L=math.dist(p,q);n=len(mo);w=L/n;O=[];X=[];pd=[]
    for j,c in enumerate(mo):
        x=(j+.5)*w;h=min(zt-.22,z+2.5);D_=min(1.6,w*.42);o={'g':(x-w*.39,x+w*.39,z+.95,h),'G':(x-w*.43,x+w*.43,z+.08,zt-.3),'f':(x-.65,x+.65,z+.95,z+2.4),'l':(x-.5,x+.5,z+1.5,z+2.3),'b':(x-.75,x+.75,z,z+2.35),'d':(x-.75,x+.75,z,z+2.45),'D':(x-D_,x+D_,z,z+2.8),'O':(x-w*.42,x+w*.42,z,z+3.5),'v':(x-w*.42,x+w*.42,z+.06,z+3.),'a':(x-.62,x+.62,z+1.,z+3.),'c':(x-.6,x+.6,z+.9,z+2.1)}.get(c)
        if o and any(o[0]<e[1]+.15 and o[1]>e[0]-.15 for e in ext): c,o='x',None
        X.append((x,c,o));o and O.append(o)
    al=sorted(O+list(ext));r=mur6(B,p,q,z,zt,EP,S['m0'] if k==0 else S['m'](k),IN_,trous=al);e=((q[0]-p[0])/L,(q[1]-p[1])/L);pd=[(p[0]+e[0]*(o[0]+o[1])/2-e[1]*.5,p[1]+e[1]*(o[0]+o[1])/2+e[0]*.5) for o in al if o[2]<z+.3];F="xXyYZ"
    B.boite(r,0,L,zt,z2+.02,0,.09,S['bande'],"xXyYZ" if B.pres else "Z");k==0 and B.boite(r,0,L,-1.2,.0,-.05,.05,BB,"YZ")
    if k==0 and not B.loin: 
        x0=0.
        for o in sorted(o for o in al if o[2]<.3)+[(L,L)]: o[0]-x0>.1 and B.boite(r,x0,o[0],.0,.55 if S['m0']!=PIE else .4,0,.03,MOS if S['m0'] in(Fb,Fm,Fc) else BB,F);x0=o[1]
    for j,(x,c,o) in enumerate(X):
        G=int(x*3+k*7+g*5+j);cv=[(x-w/2)<e_[1] and x+w/2>e_[0] for e_ in ext]
        if c=='g':
            B.boite(r,o[0],o[1],z+(.57 if k==0 else .12),z+.86,0,.045,S['pan'] if k else S['pan'],F)
            if G%3==0: m_=(o[0]*.62+o[1]*.38);fen(B,r,(o[0],m_,o[2],o[3]),S['t'],True,EP,G);fen(B,r,(m_,o[1],o[2],o[3]),S['t'],False,EP,G,croise=1)
            else: fen(B,r,o,S['t'],False,EP,G,croise=2)
            if G%4==1 and B.pres: q0=r.p(o[0]+.1,0,-EP-.02);rideau(B,q0[:2],r.p(o[1]-.1,0,-EP-.02)[:2],z+.55,1.98,(CIELP,VTENDRE,JPALE)[G%3],.38)
        elif c=='G': m_=(o[0]+o[1])/2;[fen(B,r,(a,b_,o[2],o[3]),S['t'],False,EP,G,croise=1) for a,b_ in((o[0],m_),(m_,o[1]))];B.pres and B.boite(r.a(0,0,-EP*.55),o[0],o[1],z+2.42,z+2.5,-.05,.05,PE,"yYzZ",S['t'])
        elif c in 'fl': fen(B,r,o,S['t'],G%4==0,EP,G);c=='f' and S['m0']!=PIE and B.boite(r,o[0]-.1,o[1]+.1,o[3]+.02,o[3]+.12,0,.35,PE,"xXyYzZ",S['tv'])
        elif c=='a': fen(B,r,o,BL_,G%3==0,EP,G);B.loin or [B.boite(r,*b_,0,.07,BB,F) for b_ in((o[0]-.2,o[0],o[2]-.12,o[3]),(o[1],o[1]+.2,o[2]-.12,o[3]),(o[0]-.3,o[1]+.3,o[3],o[3]+.26),(x-.13,x+.13,o[3]-.02,o[3]+.38))];B.pres and B.boite(r.a(0,0,-EP*.55),o[0],o[1],z+2.35,z+2.42,-.04,.04,PE,"yYzZ",BL_)
        elif c=='c': fen(B,r,o,S['t'],G%3==0,EP,G);B.loin or [B.boite(r,*b_,0,.10,PE,F,(ORANGE,JAUNE,CIELP,ROUGE)[(j+k+g)%4]) for b_ in((o[0]-.16,o[0],o[2]-.16,o[3]+.16),(o[1],o[1]+.16,o[2]-.16,o[3]+.16),(o[0],o[1],o[3],o[3]+.16),(o[0],o[1],o[2]-.16,o[2]))]
        elif c in 'dDb': 
            B.loin or [B.boite(r,*b_,-.02,.06,PE,F,S['tv']) for b_ in((o[0]-.12,o[0],z,o[3]+.12),(o[1],o[1]+.12,z,o[3]+.12),(o[0],o[1],o[3],o[3]+.12))]
            if c!='b' and k==0: B.boite(r,o[0]-.45,o[1]+.45,o[3]+.24,o[3]+.38,0,1.5,PE,"xXyYzZ",S['tv']);B.pres and B.hublot(r,o[1]+.45,2.3)
            if c in 'db' and B.pres: W_d=(o[1]-o[0])/2-.01;k_a=78 if c=='d' else 84;[feuille_v(B,R(r.p(u,z,-.16),*(lambda c_,s_:(r.x*s*c_-r.z*s_,r.y))(math.cos(math.radians(k_a)),math.sin(math.radians(k_a)))),W_d,o[3]-z-.02,S['tv']) for u,s in((o[0]+.03,1),(o[1]-.03,-1))]
            if c=='D' and B.pres: [(B.face(r.a(0,0,-.16),[(u,z+.05),(u+.62,z+.05),(u+.62,z+2.7),(u,z+2.7)],VE),B.boite(r.a(0,0,-.16),u-.02,u+.64,z+.02,z+.1,-.03,.03,PE,"xXyYzZ",GRIS)) for u in(o[0],o[1]-.62)]
        elif c=='v': vitrine(B,r,o,S['tv'],False,EP,G+1)
        elif c=='O': B.loin or (B.boite(r,o[0],o[1],o[3]-.55,o[3],-.2,.02,PE,"xXyYzZ",S['tv']),[B.boite(r,u-.06,u+.06,z,o[3],-.03,.05,PE,F,JAUNE) for u in o[:2]])
        elif c=='m' and not B.loin:
            if k==0: ens(B,r,'a%d'%(G%6),x,1.75,1.15,GRIS,.05);w>3.4 and descente(B,r,x+1.4,zt)
            elif G%2: clim(B,r.a(0,z),x,1.6)
            else: B.boite(r,x-.8,x+.8,z+.6,z+2.3,0,.04,S['pan'],F)
        if S['cas'] and c in 'gf' and not cour and not B.loin: B.boite(r,x-w/2+.02,x+w/2-.02,zt-.16,zt-.05,.09,.62,BB,"xXyYZ")
    if S['fin'] is not None and k and not cour: [B.boite(r,u-.06,u+.06,z-EP,z2,.05,.36,PE,F,S['fin']) for u in [w*i for i in range(1,n)] if not any(a-.2<u<b_+.2 for a,b_,*_ in ext)]
    if cour:
        B.boite(r,0,L,z-.22,z-.01,0,1.55,BB,"xXyYZ");B.bloc(r,0,L,z-.22,z-.01,0,1.55,"xXyYZ");P_=[r.p(u,0,v) for u,v in((.05,.1),(.05,1.5),(L-.05,1.5),(L-.05,.1))];garde(B,[(*q_[:2],z) for q_ in P_],1.05,S['tv'],plinthe=False)
        if not B.loin: nn=max(2,round(L/1.6));[B.boite(r,u+.05,u+L/nn-.05,z+.12,z+.82,1.46,1.50,S['pan'],F) for i,u in enumerate(np.arange(nn)*L/nn) if i%3!=2]
    sale2(B,r,L,z,zt,k*7+g,al,k==0);return pd
def toit_bords(B,P,z,t,sauf=(),style_='mur'):
    """parapet round the roof; sauf: {side: [(from, to)]} left open, or side alone"""
    sauf=dict(sauf)
    for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
        r,L=repere(p,q);x=0.
        for a,b_ in sorted(sauf.get(i,[]))+[(L,L)]: a-x>.15 and garde_c(B,r.p(x,0,0)[:2],r.p(a,0,0)[:2],z,t,style_);x=max(x,b_)
def tour_sec(B,P,i,sec,Zs,t):
    """outside stairs on side i; gives the gap of the last landing"""
    p,q=P[i],P[(i+1)%len(P)];r,L=repere(p,q);o=r.p(sec,0,0);a=math.degrees(math.atan2(-r.x[0],r.x[1]))-90;pose(B,lambda b_:tour_esc(b_,list(Zs),.03,5.,1.3,t),o[0],o[1],0.,a);return [sec-(1 if k%2==0 else -1)*3.2 for k in range(len(Zs)-1)]
def aile(n,PR,S,span=None,cw=1.35,sol=(LI,LI2),sig=(),trou=(),zt_=-.06,plus=None,OC=(),pig=None):
    """a wing: corridor in the middle, rooms on both sides (one letter per room, '=' : joined to the one before, E stairs, S open lounge)"""
    def f(B):
        b_=BAT[n];P,Z=[tuple(map(float,p)) for p in b_['P']],b_['Z'];nb=len(Z)-1;X0,X1=span or (min(p[0] for p in P),max(p[0] for p in P));Y=max(p[1] for p in P);nbw=len(PR[0][0]);w=(X1-X0)/nbw;T=None
        for k in range(nb):
            for s,pr in((-1,PR[k][0]),(1,PR[k][1])):
                if 'E' in pr: j=pr.index('E');CX=(X0+j*w,X0+(j+1)*w);dp=Y-EP-cw-.14;large=dp-2.<2.6;run=min(3.,dp-1.1 if large else dp-2.);T=(CX[0]+(EP if j==0 else 0),CX[1]-.14,Y-EP-1.1-run,Y-EP)
        trottoir(B,P,2.5,zt_);dalle_poly(B,P,0.,1.2,trou,sol[0],BB,2.6)
        for k in range(1,nb+1): dalle_poly(B,P,Z[k],EP,[T] if T else [],sol[k%2] if k<nb else TO_,PLA,2.6)
        g0=sum(map(ord,n))
        def plein(p,q,mo):     # la cage d'escalier est fermee : pas de fenetre dans son mur du fond ni sur son cote
            if not T or not mo: return mo
            m_=len(mo);o=''
            for j,c in enumerate(mo):
                a_,b__=[(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t) for t in(j/m_,(j+1)/m_)]
                if min(a_[1],b__[1])>Y-.05: d_=min(max(a_[0],b__[0]),CX[1])-max(min(a_[0],b__[0]),CX[0])
                elif CX[0]<X0+.1 and max(a_[0],b__[0])<X0+.1: d_=min(max(a_[1],b__[1]),Y)-max(min(a_[1],b__[1]),cw)
                else: d_=0
                if d_>.5: c in 'dDb' and print('PORTE DANS LA CAGE',n,p,q,mo);c='m'
                o+=c
            return o
        for k in range(nb):
            z,zt=Z[k],Z[k+1]-EP
            for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
                mo=plein(p,q,RDCF[n][i] if k==0 else S['mot'][i])
                if mo and (k==0 or i not in S['cour']): fac(B,p,q,z,zt,Z[k+1],mo,S,k,g0+i)
                elif mo: fac(B,p,q,z,zt,Z[k+1],''.join('b' if (j+k)%2==0 else c for j,c in enumerate(mo)),S,k,g0+i,(),True)
            for s,pr in((-1,PR[k][0]),(1,PR[k][1])):
                R0=[];j=0
                while j<nbw:
                    j1=j+1
                    while j1<nbw and pr[j1]=='=': j1+=1
                    R0.append((pr[j],X0+j*w,X0+j1*w));j=j1
                segs=[];ouv=[]
                for c,x0,x1 in R0:
                    if c in 'SE': continue
                    dx=x0+1.05 if s>0 else x1-1.05;ouv.append((dx-.66,dx+.66,z,z+2.28,1));x1-x0>7 and ouv.append((dx+s*(x1-x0-2.4)-.66,dx+s*(x1-x0-2.4)+.66,z,z+2.28,-1))
                    if segs and abs(segs[-1][1]-x0)<1e-6: segs[-1][1]=x1
                    else: segs.append([x0,x1])
                for a,b__ in segs:
                    o=[t for t in ouv if a<t[0]<b__];p,q,O=((a,cw),(b__,cw),[(t[0]-a,t[1]-a,t[2],t[3]) for t in o]) if s>0 else ((b__,-cw),(a,-cw),[(b__-t[1],b__-t[0],t[2],t[3]) for t in o]);cloison(B,p,q,z,zt,O,S['ct'] or S['tv'],Fb,(Fb,Fm,Fe,Fc)[(k+g0)%4],bat=[t[4] for t in o])
                yi=[y for y in (portee(P,x,EP-.01) for x in [c[1] for c in R0[1:]])]
                for (c,x0,x1),(lo,hi) in zip(R0[1:],yi): cloison(B,*(((x0,cw+.0),(x0,hi)) if s>0 else ((x0,lo),(x0,-cw))),z,zt,(),S['tv'],(Fb,Fm,Fe,Fc)[(k+g0)%4],main=False)
                if span and X1<max(p[0] for p in P)-1: lo,hi=portee(P,X1,EP-.01);cloison(B,*(((X1,cw),(X1,hi)) if s>0 else ((X1,lo),(X1,-cw))),z,zt,(),S['tv'],Fb,main=False)
                for h,(c,x0,x1) in enumerate(R0):
                    d=Y-EP-cw-.12;j=int((x0-X0)/w+.5);dh=k==0 and any(('d' in ch or 'D' in ch) for ch in [RDCF[n][0 if s<0 else (2 if len(P)==4 else 6)][::1 if s<0 else -1][j:j+max(1,round((x1-x0)/w))]]) or k and (0 if s<0 else (2 if len(P)==4 else 6)) in S['cour'] and 0
                    if c!='E': salle(B,c,(x0+x1)/2,s*(cw+.12+d/2),x1-x0-.12,d,0 if s>0 else 180,z,zt,k,g0+j*3+k*5+(s>0)*2,dh,(s if x1>max(p[0] for p in P)-.1 else -s if x0<min(p[0] for p in P)+.1 and not n.startswith('aile_') else 0))
                    elif s>0 or True:
                        wf=(T[1]-T[0]-.14)/2;volees(B,T[0]+wf/2,T[1]-wf/2,T[2],T[2]+run,T[3]+.02,z,Z[k+1]-z,wf,BB,t=S['tv']);u0,u1=(.42,x1-x0-.56) if large else((x1-x0-.14)/2-1.25,(x1-x0-.14)/2+1.25);rc_=cloison(B,(x0,cw),(x1,cw),z,zt,[(u0,u1,z,z+2.45)],S['ct'] or S['tv'],Fb,Fe,bat=(0,));B.pres and (B.lampes.append(((x0+x1)/2,T[2]+1,zt-.3,(1.8,1.8,1.6),7.,False)),sn(B,rc_,'esc',(u0+u1)/2,z+2.45+.10+.105,.9,None,.03))
            [neon(B,x,0,zt,0,1.25,i%2==0) for i,x in enumerate(np.arange(X0+1.6,X1,3.2))]
            if B.pres and k<len(sig) and sig[k]:
                for e in(X0+1.2,X1-1.2): r=mural(e,0,zt-.36,90);B.boite(r,-.95,.95,-.2,.2,-.05,.05,PE,"xXyYzZ",S['tv']);sn(B,r,sig[k],0,0,1.8,None,.062);sn(B,mural(e,0,zt-.36,-90),sig[k],0,0,1.8,None,.062);[B.tube([(e,s*.7,zt-.16),(e,s*.7,zt)],.012,PE,4,GRIS) for s in(-1,1)]
        z=Z[nb];dn=dict(tv=S['tv'])
        if pig: pig(B,z,P)
        else: toit_bords(B,P,z,S['tv'],{3:[(0,99)]} if n.startswith('aile_') else {})
        dessus(B,n,z,P if not pig else rc(-7.6,7.6,-Y,Y),T or (-99,-98,0,1),dn,OC);B.dedans.append((X0+.1,-Y+.1,X1-.1,Y-.1,-.1,Z[nb]-.3));plus and plus(B)
    return f
SA=style(Fb,lambda k:Fb,Fo,Fb,BL_,ORANGE,ORANGE,mot=['ggggg','fbf','ggggg',''])
SB=style(Fb,lambda k:Fb,Fm,Fb,BL_,VERT,VTENDRE,mot=['ggggg','fbf','ggggg',''],cour=(0,))
SC=style(Fb,lambda k:Fb,Fc,Fb,BL_,BLEU,CIELP,mot=['ggggg','fbf','ggggg',''],cour=(0,))
def coeur(B):
    P,Z=PV_.hexa,PV_.ZH;S=style(Fb,lambda k:Fb,Fm,Fb,BL_,VERT,None,mot=0);T=(-7.2,-4.,.5,4.95);V=(-3.4,3.4,-8.4,-2.2);trottoir(B,P,3.,-.045);dalle_poly(B,P,0.,1.2,(),LI2,BB,2.6);nb=5;NIV={1:4,3:5,5:3};CT=(VERT,ORANGE,BLEU,VERT,ORANGE)
    for k in range(1,6): dalle_poly(B,P,Z[k],EP,[T,V] if k==1 else [T],TO_ if k==5 else (LI2,LI)[k%2],PLA,2.6)
    for k in range(5):
        z,zt=Z[k],Z[k+1]-EP
        for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
            if i in NIV and k<NIV[i]: r=mur6(B,p,q,z,zt,EP,IN_,IN_,0,(VTENDRE,BL_,CIELP)[k%3],trous=[(6.5-1.35,6.5+1.35,z,min(zt-.3,z+2.75))]);B.pres and (ens(B,repere(q,p)[0].a(0,0,EP),('sortie','ch1','bloc','ch3','rea')[k] if i==5 else ('consult','ch1','ch2','ch3','rea')[k] if i==3 else ('radio','ch1','ch2','ch3','kine')[k],6.5,z+3.0 if k else z+3.2,2.,GRIS,.05),[B.boite(r,u-.08,u+.08,z,z+2.8,-EP-.03,.0,PE,"xXzZ",{5:ORANGE,3:VERT,1:BLEU}[i]) for u in(5.1,7.9)],B.boite(r,5.02,7.98,min(zt-.3,z+2.75),min(zt-.2,z+2.85),-EP-.03,.0,PE,"xXyYzZ",{5:ORANGE,3:VERT,1:BLEU}[i]))
            else: fac(B,p,q,z,zt,Z[k+1],RDCF['coeur'][i] if k==0 and i not in NIV else 'fdf' if i in NIV and k==NIV[i] else 'GGG' if i==0 else 'gGg',dict(S,pan=(Fm,Fo,Fc)[k%3]),k,i)
        volees(B,T[0]+.825,T[1]-.825,T[2],T[2]+3.,T[3],z,Z[k+1]-z,1.45,BB,droite=k==0,xg=T[0]+.05,t=CT[k]);cloison(B,(T[0]-.02,T[3]),(T[0]-.02,T[2]+.1),z,zt,(),CT[k],Fm,main=False);cloison(B,(T[1]+.14,T[3]),(T[0]-.02,T[3]),z,zt,(),CT[k],Fm,main=False);k and (cloison(B,(T[1]+.05,T[2]-.02),(T[1]+.05,T[3]),z,zt,(),CT[k],Fm,main=False),sn(B,cloison(B,(T[0]-.02,T[2]-.16),(T[1]+.14,T[2]-.16),z,zt,[(.2,T[1]-T[0]-.04,z,z+2.45)],CT[k],Fb,bat=(0,)),'esc',1.7,z+2.655,.9,None,.03))
        bx(B,SOL,4.,7.,.8,4.4,z,zt,IN_,"xXyY",(VTENDRE,21,CIELP,VTENDRE,JPALE)[k],True)      # les ascenseurs
        if not B.pres: continue
        w=mural(4.,2.6,z,90);w=R((4.,2.6,z),(0,-1,0),(0,0,1))
        for u in(-.85,.85): B.boite(w,u-.62,u+.62,0,2.3,0,.05,PE,"xXyYZ",SOMBRE);[B.boite(w,u+e-.27,u+e+.27,.02,2.18,.05,.065,PE,"xXyYZ",GRIS) for e in(-.28,.28)];B.boite(w,u-.2,u+.2,2.36,2.5,0,.05,PE,"xXyYZ",ORANGE)
        ens(B,mural(5.5,.8,z+1.75,0),'plan',0,0,2.1,GRIS,.05);[neon(B,x,y,zt,30*i,1.25,i<2) for i,(x,y) in enumerate(((0,1.),(0,-7.2 if k!=0 else 6.),(7.8,-2.5),(-8.4,-2.5),(2.,7.5)))];sn(B,mural(-5.6,T[3]+.0,z+1.9,180) if 0 else w,'horloge',0,2.85,.55,None,.03)
        if k==0:
            [vrai(B,n_,x_,y_,z,0) for n_,x_,y_ in(('roulant',4.62,.2),('roulant',5.5,.2),('fontaine_eau',6.5,.56))]      # contre le bloc des ascenseurs
            comptoir_h(B,6.2,-3.6,z,-70,VERT,3.4,'accueil');comptoir_h(B,-6.,-3.9,z,75,ORANGE,2.6);[sieges(B,x,y,z,a,c,5) for x,y,a,c in((3.6,7.6,-30,CIELP),(-3.6,7.8,30,VTENDRE),(8.6,2.4,-90,ORANGE))];[pots(B,x,y,z,i,1.7,a,1.2) for i,(x,y,a) in enumerate(((-3.4,-9.3,0),(3.4,-9.3,0),(9.9,-1.6,60),(-9.6,2.,60)))];B.lampes.append((0,-5,6.9,(2.6,2.6,2.3),11.,False));tapis(B,0,-6.2,z+.004,0,VERT);panier(B,2.6,4.6,z,20,CIELP);brancard(B,-2.7,3.2,z,85,VTENDRE)
            for j in range(3): r=mural(-1.5+1.5*j,-5.2,6.6-.35*j,0);B.tube([(-1.5+1.5*j,-5.2,Z[2]-EP),(-1.5+1.5*j,-5.2,6.9-.35*j)],.01,PE,4,GRIS);B.tour((-1.5+1.5*j,-5.2,6.4-.35*j),[(0,0),(.42,0),(.5,.12),(.42,.45),(.08,.5),(0,.5)],PE,14,(ORANGE,BL_,VTENDRE)[j])      # grandes suspensions
        else:
            if k==1: garde(B,[(V[0],V[2],z),(V[1],V[2],z),(V[1],V[3],z),(V[0],V[3],z),(V[0],V[2],z)],1.05,VERT)
            comptoir_h(B,1.4,3.2,z,0,CT[k],3.,('accueil','accueil','bloc','silence','heli')[k]);y=-9.7 if k==1 else -7.5;[sieges(B,x,y,z,180,c,4) for x,c in((-1.6,CT[k]),(1.6,CIELP))] if k>1 else sieges(B,7.6,-6.,z,-120,VTENDRE,4);pots(B,3.4,8.8,z,k,1.5,30,1.1);meuble(B,-2.6,8.,z,30,ORANGE,1.8,1.3,3);k>1 and (tapis(B,0,-5.6,z+.004,8,(CIELP,JPALE,VTENDRE,ORANGE)[k-1]),tab(B,0,-5.4,z,10,CT[k],1.2,4),canape(B,-3.4,-9.9,z,180,CT[k]),canape(B,3.4,-9.9,z,180,CIELP),tab(B,-3.4,-8.3,z,0,ORANGE,1.,0),[fauteuil(B,x,y,z,a,c) for x,y,a,c in((-5.6,-8.6,120,JPALE),(5.6,-8.4,-120,VTENDRE),(9.6,-3.2,-90,ORANGE))],meuble(B,-9.9,-2.2,z,75,ORANGE,1.8,1.3,3),lit_h(B,8.2,3.4,z,60,CIELP),chariot(B,6.6,6.6,z,35,VTENDRE),panier(B,3.4,5.6,z,20,CIELP),moniteur(B,9.4,1.6,z,-100),[pots(B,x,y,z,i,1.6,a,1.) for i,(x,y,a) in enumerate(((-9.6,2.2,60),(10.6,-1.4,60),(0.,-10.6,0)))]);brancard(B,8.9,.8,z,95,CIELP)
        B.dedans.append((-6.4,-11.1,6.4,11.1,z-.1,zt));B.dedans.append((-9.7,-5.6,9.7,5.6,z-.1,zt))
    z=Z[5];cx,cy=2.5,-2.3;toit_bords(B,P,z,VERT,{3:[(0,99)]});H_=PV_.pol(6.5,16,11.25);H_=[(cx+a,cy+b_) for a,b_ in H_];dalle_poly(B,H_,z+.6,.62,(),MS,BB,2.6)
    dessus(B,'coeur',z,P,T,dict(tv=VERT),[(cx,cy,7.3)],5);AN=lambda r0,r1,c,n=32:[quad(B,[(cx+r0*math.cos(a),cy+r0*math.sin(a),z+.625),(cx+r1*math.cos(a),cy+r1*math.sin(a),z+.625),(cx+r1*math.cos(b_),cy+r1*math.sin(b_),z+.625),(cx+r0*math.cos(b_),cy+r0*math.sin(b_),z+.625)],(0,0,1),PE,c) for a,b_ in zip(np.linspace(0,2*math.pi,n+1)[:-1],np.linspace(0,2*math.pi,n+1)[1:])];AN(0.01,5.2,BLEU);AN(5.2,5.75,BL_);AN(6.0,6.25,ORANGE);[bx(B,sols(cx,cy,z,8),*q,z*0+.6,.65,PE,"xXyYZ",BL_) for q in((-1.7,-.95,-2.4,2.4),(.95,1.7,-2.4,2.4),(-.95,.95,-.38,.38))]
    for a in(150,-20,65): r=sols(cx,cy,z,a);bx(B,r,6.3,6.9,-.8,.8,0,.32,BB,"xXyYZ",0,True)
    B.loin or [B.tour((cx+6.2*math.cos(a),cy+6.2*math.sin(a),z+.6),[(.09,0),(.07,.12),(0,.14)],PE,7,JPALE) for a in np.arange(.2,6.4,.785)];B.tube([(-1.6,8.6,z),(-1.6,8.6,z+4.6)],.05,PE,6,BL_);r=R((-1.6,8.6,z+4.4),(.94,.34,-.12),(0,0,1));[B.tube([r.p(.1+.42*i,0,0),r.p(.1+.42*(i+1),0,0)],.24-.035*i,'ind_toile' if 0 else PE,8,(ORANGE,BL_)[i%2]) for i in range(5)]
    # l'enseigne sur l'avancee d'entree
    r,L=repere(P[0],P[1]);bx_=lambda *q,**k:B.boite(r,*q,**k);B.boite(r,.6,L-.6,3.35,3.65,.0,4.6,PE,"xXyYzZ",BL_);B.bloc(r,.6,L-.6,3.35,3.65,0,4.6,"xXyYzZ");B.boite(r,.55,L-.55,3.3,3.7,4.6,4.68,PE,"xXyYzZ",VERT);[(B.tour((*r.p(u,0,4.1)[:2],0),[(.17,0),(.17,3.35)],PE,10,BL_),B.bloc(r,u-.15,u+.15,0,3.35,3.95,4.25,"xXzZ")) for u in(1.3,L-1.3)];o=r.a(L/2,4.45,4.3);ens(B,o,'hopital',0,0,8.1,VERT,.14,-.07);[B.tube([o.p(u,-.8,0),o.p(u,.0,0)],.05,PE,5,GRIS) for u in(-3.6,0,3.6)]
    o=repere(P[0],P[1])[0].a(L/2,15.9,.1);ens(B,o,'i_croix',0,0,2.2,BL_,.12)
def boite_simple(n,S,int_,sec=None,Zs=None,sol=LI,trou=(),NM=4,OC=(),moi=PLA,toitm=TO_,plus=None,zt_=-.06):
    """a one-storey building with a free inside"""
    def f(B):
        P,Z=[tuple(map(float,p)) for p in BAT[n]['P']],BAT[n]['Z'];trottoir(B,P,2.4,zt_);dalle_poly(B,P,0.,1.2,trou,sol,BB,2.6);dalle_poly(B,P,Z[1],EP,[],toitm,moi,2.6);g=sum(map(ord,n));Zs_=Zs or Z;gap={};ext=[]
        if sec: c=tour_sec(B,P,sec[0],sec[1],Zs_,S['tv']);gap={sec[0]:[(c[-1]-.66,c[-1]+.66)]};ext=[(u-.62,u+.62,Zs_[k+1],Zs_[k+1]+2.25) for k,u in enumerate(c[:-1])]
        for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])): fac(B,p,q,0.,Z[1]-EP,Z[1],RDCF[n][i],S if not S.get('ms') else dict(S,m0=S['ms'][i%len(S['ms'])]),0,g+i,ext if sec and i==sec[0] else ())
        toit_bords(B,P,Z[1],S['tv'],gap);dessus(B,n,Z[1],P,(-99,-98,0,1),dict(tv=S['tv']),list(OC)+([(*tuple(repere(P[sec[0]],P[(sec[0]+1)%len(P)])[0].p(gap[sec[0]][0][0]+.6,0,-1.)[:2]),1.6)] if sec else []),NM);xs,ys=[p[0] for p in P],[p[1] for p in P];B.dedans.append((min(xs)+.2,min(ys)+.2,max(xs)-.2,max(ys)-.2,-.1,Z[1]-.3));int_(B,0.,Z[1]-EP);plus and plus(B)
    return f
def int_urg(B,z,zt):
    for i in range(6):      # les boxes de soins
        x=-10.74+1.8+i*3.0
        if i<5: cloison(B,(x+1.5,2.2),(x+1.5,6.75),z,z+2.4,(),ORANGE,(Fm,Fc)[i%2],main=False)
        if not B.pres: continue
        brancard(B,x,5.0,z,0,(CIELP,VTENDRE)[i%2]) if i!=2 else None;i!=2 and (moniteur(B,x+.9,6.2,z,-20),potence(B,x-.75,6.,z));rideau(B,(x-1.35,2.3),(x+1.35,2.3),z,2.2,(ORANGE,CIELP,VTENDRE)[i%3],.3+.12*(i%3));neon(B,x,4.4,zt,90)
    cloison(B,(3.4,-6.7),(3.4,-.6),z,zt,[(1.6,3.0,z,z+2.3)],ORANGE);cloison(B,(3.4,-.6),(10.7,-.6),z,zt,[(4.6,6.,z,z+2.3)],ORANGE)
    if B.pres: salle(B,'B',7.1,-3.7,6.9,5.8,180,z,zt,0,7,False,-1);comptoir_h(B,-1.2,-1.2,z,0,ORANGE,3.4,'accueil');[sieges(B,x,y,z,a,c,5) for x,y,a,c in((-8.6,-1.2,0,ORANGE),(-8.6,-2.9,180,VTENDRE),(1.,-6.2,180,CIELP))];pots(B,-10.2,.9,z,1,1.5,0,.7);chariot(B,2.4,1.2,z,90,ORANGE);bouteilles(B,10.2,1.6,z,-90);sn(B,mural(-10.72,3.6,1.7,90),'a4',0,0,.7);[neon(B,x,.6,zt,0,1.25,i%2==0) for i,x in enumerate((-8,-4.5,-1,2.5,6,9))]
def plus_urg(B):       # l'auvent des ambulances
    bx(B,SOL,-9.6,9.6,-13.4,-7.,3.72,4.06,PE,"xXyYzZ",BL_,True);bx(B,SOL,-9.7,9.7,-13.5,-13.4,3.62,4.36,PE,"xXyYzZ",ORANGE);[bx(B,SOL,x,x+.1,-13.4,-7.,3.62,4.36,PE,"xXyYzZ",ORANGE) for x in(-9.7,9.6)]
    for x in(-8.6,-2.9,2.9,8.6): B.tour((x,-12.7,-.5),[(.17,0),(.17,4.25)],PE,10,BL_);B.loin or bx(B,SOL,x-.24,x+.24,-12.94,-12.46,-.5,.75,PE,"xXyYZ",JAUNE);B.bloc(SOL,x-.17,x+.17,-12.87,-12.53,-.5,3.7,"xXyY")
    r=mural(0,-13.35,4.95,0);ens(B,r,'urgences',0,0,7.4,ORANGE,.16);[B.tube([r.p(u,-.9,.05),r.p(u,-.4,.05)],.05,PE,5,GRIS) for u in(-3,0,3)];ens(B,mural(0,7.06,3.4,180),'urgences',0,0,3.6,BL_,.08);B.pres and [bx(B,SOL,x-.6,x+.6,-10.9,-10.6,3.66,3.72,PE,"xXyYz",BL_) for x in(-6,0,6)]
def int_enf(B): pass
def enfants(B):
    P,Z=[tuple(p) for p in BAT['enfants']['P']],BAT['enfants']['Z'];MS_=(Fb,Fj,Fc,Fb,Fo,Fm);T=(-1.6,1.6,-2.2,2.25);trottoir(B,P,2.4);dalle_poly(B,P,0.,1.2,(),LI2,BB,2.4);[dalle_poly(B,P,Z[k],EP,[T],LI if k==1 else TO_,PLA,2.4) for k in(1,2)]
    for k in(0,1):
        z,zt=Z[k],Z[k+1]-EP
        for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])): c=RDCF['enfants'][i] if k==0 else ('d' if i==10 else 'cGc' if i%3==0 else 'c');fac(B,p,q,z,zt,Z[k+1],c if c!='c' else 'cc',style(MS_[(i+k)%6],lambda k_,i=i:MS_[(i+3)%6],Fb,Fb,BL_,(ORANGE,BLEU,JAUNE,VERT)[i%4],None,cas=False),k,i)
        volees(B,-.775,.775,T[2],T[2]+3.,T[3],z,Z[k+1]-z,1.45,BB,xg=T[0]+.05,t=(ORANGE,BLEU)[k]);cloison(B,(T[0]-.02,T[3]),(T[0]-.02,T[2]-.02),z,zt,(),ORANGE,Fj,Fb,main=False);cloison(B,(T[1]+.02,T[2]-.02),(T[1]+.02,T[3]),z,zt,(),ORANGE,Fj,Fb,main=False);cloison(B,(T[1]+.16,T[3]),(T[0]-.16,T[3]),z,zt,(),ORANGE,Fj,Fb,main=False);sn(B,cloison(B,(T[0]-.16,T[2]-.16),(T[1]+.16,T[2]-.16),z,zt,[(.3,T[1]-T[0]+.02,z,z+2.45)],ORANGE,Fj,Fb,bat=(0,)),'esc',1.76,z+2.655,.9,None,.03)
        for j,(d,c) in enumerate(((15,'n'),(105,'a'),(195,'n'),(285,'c'))):
            e=math.radians(d);salle(B,c if k==0 else 'cnca'[j],7.*math.cos(e),7.*math.sin(e),5.3,4.8,d-90,z,zt,k,j*3+k)
            for s in(-1,1):
                a=math.radians(d+s*30);p,q=(4.9*math.cos(a),4.9*math.sin(a)),(9.6*math.cos(a),9.6*math.sin(a))
                if (j+k+(s>0))%2==0: cloison(B,p,q,z,zt,[(1.4,2.75,z,z+2.25)],(ORANGE,BLEU,JAUNE,VERT)[j],(Fj,Fc,Fo,Fm)[(j+k)%4],Fb)
        [neon(B,3.6*math.cos(a),3.6*math.sin(a),zt,math.degrees(a),1.25,i%2==0) for i,a in enumerate(np.arange(0,6.2,1.57))];B.pres and (sieges(B,2.1,.2,z,90,ORANGE,4),sieges(B,-2.1,.4,z,-90,CIELP,4),tapis_s(B,3.9,3.1,z,45,ROUGE),tapis_s(B,-3.7,-3.2,z,40,VERT),ballon(B,3.7,2.9,z+.07,JAUNE,.3),ballon(B,-3.2,-3.5,z+.07,ORANGE,.26),pots(B,0,2.9,z,k,1.4,0,1.2),[sn(B,mural(-1.9+i*.0-.0,-1.2+i*.9,z+1.62,-90),'k%d'%i,0,0,.6) for i in range(0)])
    z=Z[2];toit_bords(B,P,z,ORANGE);dessus(B,'enfants',z,P,T,dict(tv=ORANGE),[(6.2,2.8,1.8),(-6.,-3.,1.8)],6);B.dedans+=[(-8.8,-5.2,8.8,5.2,-.1,Z[2]-.3),(-5.2,-8.8,5.2,8.8,-.1,Z[2]-.3)]
    for x,y,c in((6.2,2.8,ROUGE),(-6.,-3.,BLEU)): bx(B,sols(x,y,z,25),-1.2,1.2,-1.,1.,0,1.35,Fj,"xXyY",0,True);r=sols(x,y,z,25);[quad(B,[r.p(-1.35,s*1.15,1.3),r.p(1.35,s*1.15,1.3),r.p(1.35,0,2.1),r.p(-1.35,0,2.1)][::s],r.y*s*.55+r.z,PE,c) for s in(1,-1)];[quad(B,[r.p(s*1.2,-1.,1.35),r.p(s*1.2,1.,1.35),r.p(s*1.2,0,2.05)],r.x*s,Fj) for s in(-1,1)];bx(B,r,-.35,.35,-1.02,-1.,0,1.05,PE,"xXyYZ",c)
    def tob(b_):     # le toboggan, de l'etage au jardin
        h=Z[1]-.25;l=6.6;bx(b_,SOL,-.2,1.3,-.85,.85,Z[1]-.2,Z[1]-.01,PE,"xXyYzZ",JAUNE,True);d=N3(V3(l,0,-h));r=R((1.3,-.6,Z[1]-.02),d,(0,1,0));H_=math.hypot(l,h);n=6 if b_.pres else 2;[b_.boite(r,H_*i/n,H_*(i+1)/n,0,1.2,-.07,0,PE,"yYzZ",JAUNE) for i in range(n)];b_.bloc(r,0,H_,0,1.2,-.07,0,"xXyYzZ");[(b_.boite(r,0,H_,*w,-.07,.42,PE,"xXyYzZ",ROUGE),b_.bloc(r,0,H_,*w,-.07,.42,"yYZ")) for w in((-.09,0),(1.2,1.29))];bx(b_,SOL,1.3+l,2.9+l,-.6,.6,-.3,.23,PE,"xXyYZ",JAUNE,True);[b_.tube([(x,y,-.4),(x,y,Z[1]-.02-(x-1.3)*h/l-.06)],.05,PE,6,BLEU) for x in(1.,3.6,5.8) for y in(-.62,.62)];garde(b_,[(-.1,-.8,Z[1]),(1.3,-.8,Z[1])],1.05,ROUGE,plinthe=False);garde(b_,[(-.1,.8,Z[1]),(1.3,.8,Z[1])],1.05,ROUGE,plinthe=False)
    a=PV_.pol(10.4*math.cos(math.radians(15)),12,30)[10];pose(B,tob,a[0],a[1],0.,330);r=mural(0,0,0,0)
    for i in(1,7): p,q=P[i],P[(i+1)%12];r,L=repere(p,q);ens(B,r,'enfants',L/2,3.32,3.9,BL_,.1)
def pig_anc(B,z,P):
    Y=5.5
    for x0,x1 in((-17,-8.2),(8.2,17)):
        toit2(B,x0,x1,-Y,Y,z+.0,z+3.6,'x',.35,.35,TUI,PIE,faite=False,rives=False);bx(B,SOL,x0-.35,x1+.35,-.16,.16,z+3.52,z+3.72,TUI,'xXyYzZ');[pignon(B,*(((x,-Y),(x,Y)) if s>0 else ((x,Y),(x,-Y))),z,3.6,.3,PIE,PIE) for s,x in((-1,x0),(1,x1))];x=(x0+x1)/2;bx(B,SOL,x-.5,x+.5,1.6,2.4,z+1.6,z+4.7,BRQ,"xXyYZ",0,True)
    for y,p,q in((-Y,(-8.2,-Y),(8.2,-Y)),(Y,(8.2,Y),(-8.2,Y))): garde_c(B,p,q,z,VERT,'mur')
    r=repere((-4,-Y),(4,-Y))[0];bx(B,SOL,-1.5,1.5,-5.5,-4.7,z,z+3.1,PIE,"xXyY",0,True);bx(B,SOL,-1.75,1.75,-5.7,-4.5,z+3.1,z+3.35,BB,"xXyYzZ");ens(B,mural(0,-5.5,z+1.95,0),'horloge',0,0,1.5,OCRE,.05);B.tube([(0,-5.1,z+3.35),(0,-5.1,z+5.6)],.05,PE,6,GRIS);B.boite(R((0,-5.1,z+5.),(1,0,0),(0,0,1)),0,1.3,-.35,.35,-.012,.012,PE,"xXyYzZ",VERT)
def int_cent(B,z,zt):
    for x in(-6.4,-2.6):
        r=sols(x,-1.2,z,90);[bx(B,r,u-.15,u+.15,-1.1,1.1,0,.6,BB,"xXyYZ") for u in(-1.7,1.7)];B.tube([r.p(-2.3,0,1.65),r.p(2.3,0,1.65)],1.2,PE,18 if B.pres else 10,ORANGE if x<-5 else CIELP,True);B.pres and ([B.tube([r.p(u,0,1.65),r.p(u+.08,0,1.65)],1.23,PE,18,GRIS) for u in(-1.6,0,1.5)],B.tube([r.p(-2.42,0,1.5),r.p(-2.3,0,1.5)],.5,PE,12,SOMBRE,True));B.bloc(r,-2.3,2.3,-1.1,1.1,0,2.7,"xXyYZ");B.tube([(x,-1.2,2.8),(x,-1.2,5.6),(x,5.4,5.6)],.17,PE,9,BL_)
    if B.pres: [B.tube([(-8.4,y,h),(3.6,y,h),(3.6,y,.3)],.09,PE,8,c) for y,h,c in((5.9,1.2,VERT),(5.9,1.6,BLEU),(5.9,2.,ORANGE),(5.6,5.6,GRIS))];[B.tour((x,5.9,1.2),[(0,-.02),(.2,-.02),(.2,.02),(0,.02)],PE,10,ROUGE) for x in(-7,-3)];armoire(B,1.6,5.9,z,0,CIELP,2.2,2.);[neon(B,x,y,zt,0,1.6,True) for x in(-5,1.5) for y in(-3.4,2.4)];ens(B,mural(8.72,-4.2,2.1,-90),'soussol',0,0,1.4,JAUNE,.04);bouteilles(B,1.4,-6.,z,180);lavabo(B,-8.4,3.4,z,90,GRIS)
    B.tablier(-8.7,3.3,8.7,4.9,3.5,LM,.14,SOMBRE);garde(B,[(-8.7,3.35,3.5),(8.7,3.35,3.5)],1.05,JAUNE);[bx(B,SOL,x-.08,x+.08,3.4,3.56,0,3.36,PE,"xXyY",JAUNE,True) for x in(-8.4,0,4.2)];garde(B,[(4.55,1.1,z),(4.55,-5.2,z)],1.05,JAUNE);garde(B,[(6.45,-5.2,z),(6.45,1.1,z)],1.05,JAUNE);garde(B,[(4.55,-5.25,z),(6.45,-5.25,z)],1.05,JAUNE)
def plus_cent(B):      # la cheminee de l'hopital, rayee, et ses citernes
    x,y=-11.6,3.2;bx(B,SOL,x-1.5,x+1.5,y-1.5,y+1.5,-1.,1.2,BRQ,"xXyYZ",0,True);n=16 if not B.loin else 9;H=[(1.15,1.2),(1.02,7),(.92,13),(.84,17.5),(.8,19.5),(.76,21.5),(.74,23.2)];[B.tour((x,y,0),[H[i],H[i+1]],(Fb if i<3 else PE),n,(0,0,0,ORANGE,BL_,ORANGE)[i]) for i in range(6)];B.tour((x,y,0),[(.74,23.2),(.9,23.2),(.9,23.6),(.6,23.6),(.6,22.)],PE,n,SOMBRE);B.bloc(sols(x,y,0),-.9,.9,-.9,.9,1.2,23,"xXyY");B.tube([(-9,3.2,5.2),(x+.8,3.2,5.2)],.35,PE,10,GRIS);B.loin or [B.boite(R((x-.0,y-1.12+h*.016,h),(1,0,0),(0,0,1)),-.25,.25,0,.03,0,.12,PE,"xXyYzZ",SOMBRE) for h in np.arange(2.6,21,.45)]
    ens(B,mural(-2.4,-6.56,5.6,0),'centrale',0,0,5.2,BL_,.1);ens(B,mural(9.06,-1.2,4.9,90),'i_H',0,0,1.5,BL_,.08)
def int_caf(B,z,zt):
    cloison(B,(-3.4,3.2),(3.4,3.2),z,zt,[(2.8,4.1,z,z+2.3)],JAUNE,Fj,Fb)
    if B.pres: cuisine(B,-1.2,6.3,z,0,ORANGE,2.6);frigo(B,2.4,6.,z,-20,0);comptoir_h(B,0,1.7,z,0,ORANGE,4.2);[tab(B,x,y,z,a,c,1.1,4) for x,y,a,c in((-4.4,.2,20,ORANGE),(4.5,.4,-15,CIELP),(-3.,-3.4,50,VTENDRE),(1.4,-3.2,10,ORANGE),(3.9,-3.4,60,JAUNE))];[neon(B,x,y,zt,0,1.25,i<2) for i,(x,y) in enumerate(((-3,-1),(3,-1),(0,-4.5),(0,4.8)))];sn(B,mural(-2.6,3.19,1.8,0),'a3',0,0,.7);sn(B,mural(2.4,3.19,1.8,0),'a1',0,0,.7);pots(B,-6.1,-1.6,z,1,1.6,70,.8)
def int_pha(B,z,zt):
    if B.pres: [gondole(B,x,y,z,a,c,2.4) for x,y,a,c in((-3.6,-.9,90,VERT),(-1.3,-.7,90,CIELP),(4.2,-1.4,90,VTENDRE))];comptoir_h(B,1.2,1.5,z,0,VERT,3.,'pharmacie');[meuble(B,x,4.0,z,0,VERT,2.2,2.2,6,quoi='pharma') for x in(-3.8,-1.2,1.4)];meuble(B,-6.,1.6,z,90,CIELP,2.,2.,6,quoi='pharma');[neon(B,x,y,zt,0,1.25,i<2) for i,(x,y) in enumerate(((-3,-1.5),(2.5,-1.5),(-3,2.6),(2,2.6)))]
def plus_pha(B):
    ens(B,mural(-.2,-4.56,3.5,0),'pharmacie',0,0,4.6,BL_,.14);r=mural(7.7,-5.6,0,20);B.tube([(7.7,-5.6,-.4),(7.7,-5.6,4.)],.08,PE,8,GRIS);B.bloc(SOL,7.6,7.8,-5.7,-5.5,-.4,4,"xXyY");[(B.boite(r,-.3,.3,3.9,5.7,-.1,.1,PE,"xXyYzZ",VERT),B.boite(r,-.9,-.3,4.5,5.1,-.1,.1,PE,"xXyYzZ",VERT),B.boite(r,.3,.9,4.5,5.1,-.1,.1,PE,"xXyYzZ",VERT))]
def int_lin(B,z,zt):
    if B.pres: machine_l(B,-4.6,4.2,z,0,CIELP,4);machine_l(B,3.2,4.2,z,0,ORANGE,3);[panier(B,x,y,z,a,c) for x,y,a,c in((-5.5,1.6,20,VTENDRE),(-3.4,1.9,-30,CIELP),(1.6,1.7,70,BL_),(5.8,-3.6,0,JPALE))];tab(B,-1.2,-1.,z,0,CIELP,2.6,0);tab(B,3.2,-1.4,z,90,VTENDRE,2.2,0);meuble(B,-7.45,-1.8,z,90,CIELP,2.4,2.,5,quoi='linge');meuble(B,7.45,1.2,z,-90,CIELP,2.4,2.,5,quoi='linge');[neon(B,x,y,zt,0,1.25,i%2==0) for i,(x,y) in enumerate(((-5,0),(0,0),(5,0),(-2.5,3),(2.5,-3)))];sn(B,mural(7.72,-1.6,1.9,-90),'propre',0,0,1.5)
def int_gar(B,z,zt):
    if B.pres: paillasse(B,-5.6,4.4,z,0,ORANGE,2.8);armoire(B,.0,4.45,z,0,ORANGE,2.2);bouteilles(B,6.9,3.6,z,-90);meuble(B,7.5,-.4,z,-90,ORANGE,2.2,2.,5,quoi='pharma');brancard(B,-7.2,1.,z,0,ORANGE);[neon(B,x,0,zt,90,1.6,True) for x in(-5.3,0,5.3)]
def tunnel(B):
    """the technical basement, in the frame of the boiler house: stairs down at one end, up at the other, a store room half way"""
    x0,x1=4.,7.;z0=-4.0;L=PV_.TUN[3];ya,yb=-5.2,-L+4.2;m=Fb;zt=-.32;W=lambda p,q,a,b_,T=():mur6(B,p,q,a,b_,.2,BB,MOS,trous=list(T))
    dalle_poly(B,rc(x0,x1,yb-6.6,ya+6.6),z0,.3,(),LI2,BB,2.4);dalle_poly(B,rc(x1,x1+2.6,-17.,-12.6),z0,.3,(),LI2,BB,2.4)
    W((x0-.0,ya+6.4),(x0,yb-6.4),z0,-.05);W((x1,yb-6.4),(x1,ya+6.4),z0,-.05,[(-12.6-(yb-6.4)-3.6,-12.6-(yb-6.4)-1.,z0,z0+2.4)]);W((x1,ya+6.4),(x0,ya+6.4),z0,-.05);W((x0,yb-6.4),(x1,yb-6.4),z0,-.05)
    W((x1+.0,-17.),(x1+2.6,-17.),z0,-.3);W((x1+2.6,-17.),(x1+2.6,-12.6),z0,-.3);W((x1+2.6,-12.6),(x1,-12.6),z0,-.3)
    # plafond du couloir : dalle posee dans l'allee ; sous les batiments leur propre dalle couvre (elle a un trou au droit des marches)
    xm=(x0+x1)/2;yS,yN=-L+6.-.05,-6.5+.05;dalle_poly(B,rc(x0-3.,x1+5.7,-20.,-9.6),-.09,.23,(),DL,PLA,2.4);[dalle_poly(B,rc(x0-3.,x1+3.,a,b_),-.09,.23,(),DL,PLA,2.4) for a,b_ in((yS,-20.),(-9.6,yN))];B.loin or [(bx(B,SOL,xm-.9,xm+.9,y-.6,y+.6,-.09,.32,BB,'xXyYZ',0,True),B.pres and [bx(B,SOL,xm-.8+i*.2,xm-.7+i*.2,y-.5,y+.5,.32,.345,PE,'xXyYZ',SOMBRE) for i in range(8)]) for y in(-10.6,-21.)]
    marches(B,((x0+x1)/2,1.0,0.),(0,-1),6.1,-z0*-1. if 0 else z0,1.7,BB,BB,plein=False,ep=.2) if 0 else None
    n=22
    for y0,s in((1.0,-1),(-L-2.,1)):       # deux volees droites : 22 marches de 18 cm
        for i in range(n): a,b_=sorted((y0+s*6.1*i/n,y0+s*6.1*(i+1)/n));h=z0*(i+1)/(n);bx(B,SOL,xm-.9,xm+.9,a,b_,h-.3 if h-.3>z0 else z0,h if i<n-1 else z0+.01,BB,"xXyYZ" if B.pres else "yYZ")
        Q=[(xm-.9,y0,0.),(xm+.9,y0,0.),(xm+.9,y0+s*6.1,z0),(xm-.9,y0+s*6.1,z0)];B.bute(Q if s<0 else Q[::-1]) if 0 else None;d=N3(V3(0,s*6.1,z0));r=R((xm-.9*(1 if s<0 else -1),y0,0.),d,(1 if s<0 else -1,0,0));B.bloc(r,0,math.hypot(6.1,z0),0,1.8,-.25,0,"xXyYzZ");[(bx(B,SOL,*sorted((xm+e*.9,x1 if e>0 else x0)),*sorted((y0,y0+s*6.1)),z0,-.04,IN_,'xXyY',BL_,True),B.tube([(xm+e*.82,y0-s*.02,.95),(xm+e*.82,y0+s*6.1,z0+.95),(xm+e*.82,y0+s*6.5,z0+.95)],.024,PE,6,JAUNE),[B.tube([(xm+e*.82,y0+s*6.1*g/6,z0*g/6+.95),(xm+e*.82,y0+s*6.1*g/6,z0*g/6+.86),(xm+e*.91,y0+s*6.1*g/6,z0*g/6+.86)],.014,PE,5,GRIS) for g in np.arange(1.5,6.1,.9)]) for e in(-1,1)]
        for x in(xm-.9,xm+.9): a,b_=sorted((y0,y0+s*6.1));bx(B,SOL,*sorted((x,x0 if x<xm else x1)),a,b_,-.75,-.02,BB,"xXyYzZ") if 0 else None
    if B.pres:
        for y in np.arange(yb+1.5,ya-1,3.4): bx(B,SOL,xm-.14,xm+.14,y-.6,y+.6,zt-.12,zt-.04,PE,"xXyYz",BL_);B.lampes.append((xm,y,zt-.4,(1.9,1.8,1.5),6.,False))
        [B.tube([(x,yb-1.,h),(x,ya+1.,h)],q,PE,8,c) for x,h,q,c in((x0+.2,-.95,.1,ORANGE),(x0+.2,-1.25,.08,VERT),(x0+.17,-1.5,.06,BLEU),(x1-.2,-.9,.12,BL_))];[bx(B,SOL,x0,x0+.34,y-.03,y+.03,-1.62,-.82,PE,"xXyYzZ",GRIS) for y in np.arange(yb,ya,2.6)]
        meuble(B,x1+2.3,-15.,z0,-90,CIELP,2.8,1.9,5,quoi='linge');panier(B,x1+1.4,-16.2,z0,10,VTENDRE);bouteilles(B,x1+1.8,-13.,z0,0);panier(B,x0+.65,-20.5,z0,88,CIELP);chariot(B,x1-.5,-9.,z0,-90,ORANGE);B.lampes.append((x1+1.8,-14.8,-.9,(1.9,1.8,1.5),6.,False));ens(B,mural(x1-.2,-19.6,-1.6,-90),'labo',0,0,1.8,GRIS,.04);ens(B,mural(x1-.2,-7.6,-1.6,-90),'centrale',0,0,1.8,GRIS,.04)
    B.dedans+=[(x0,yb-6.4,x1,ya+6.4,z0-.2,-.32),(x1,-17.,x1+2.6,-12.6,z0-.2,-.32)]
def pont(B):
    a,b_=PV_.tourne([(24.,0.)],*[BAT['aile_c'][q] for q in 'uva'])[0],PV_.tourne([(-12.,0.)],*[BAT['maternite'][q] for q in 'uva'])[0];L=math.dist(a,b_);h=L/2+.12;w=1.5
    bx(B,SOL,-h,h,-w,w,-.42,0,BB,"xXyYz",0,False);bx(B,SOL,-h,h,-w+.1,w-.1,0,.012,LI,"Z");bx(B,SOL,-h,h,-w-.06,w+.06,2.55,2.75,PE,"xXyYzZ",BL_,True);B.bloc(SOL,-h,h,-w,w,-.42,0.01,"xXyYzZ")
    for s in(-1,1):
        r=R((0,s*w,0),(-s,0,0),(0,0,1));B.boite(r,-h,h,-.45,.18,-.05,.06,PE,"xXyYzZ",ORANGE);B.face(r,[(-h,.18,0),(h,.18,0),(h,2.55,0),(-h,2.55,0)],VE);n=max(3,round(2*h/1.7));[B.boite(r,-h+2*h*i/n-.05,-h+2*h*i/n+.05,.1,2.6,-.06,.06,PE,"xXzZ",BL_) for i in range(n+1)];B.boite(r,-h,h,1.0,1.06,-.05,.05,PE,"yYzZ",ORANGE);B.bloc(r,-h,h,0,1.06,-.04,.04,"zZY")
    neon(B,0,0,2.55,0,1.4,True);B.dedans.append((-h,-w,h,w,-.1,2.5))
_p=noms.lire('bat2_vt.py');_p=_p[_p.index('def parking'):];_p=_p[:_p.index('\ndef ',5)] if '\ndef ' in _p[5:] else _p
_p='\n'.join(l for l in _p.split('\n') if l.startswith((' ','def')))
_p=_p.replace("COL=(JPALE,ORANGE,BLEU,BL_,CIELP,BL_)","COL=(VTENDRE,BL_,CIELP,BL_,ORANGE,BL_)").replace("for k in(1,2,3)","for k in(1,2)").replace("range(3)","range(2)").replace("Z[3]","Z[2]").replace("range(4)","range(3)").replace("k==3","k==2").replace("k<3","k<2").replace("en(B,r,'parking'","sn(B,r,'parking'").replace('ORANGE,BLEU,BL_','ORANGE,CIELP,BL_')
_l=next(l for l in _p.split('\n') if 'mur_m(B,(b_+.1,c),(b_+.1,d-.0)' in l)      # la cage du parking : quatre murs pleins, une ouverture encadree par etage
_p=_p.replace(_l,_l+"\n    for k in range(2):\n        z=Z[k];zt=Z[k+1]-ep;[mur_m(B,p,q,z,zt,CR['jaune'],[],.14,k,lint=False) for p,q in(((a-.1,d+.14),(a-.1,c)),((a-.1,c),(b_+.1,c)))];rc_=cloison(B,(b_+.1,d+.14),(a-.1,d+.14),z,zt,[(.35,3.05,z,z+2.4)],BLEU,Fb,Fj,bat=(0,));sn(B,rc_,'esc',1.7,z+2.58,.8,None,.03)")
_p=_p.replace('(),MS,BB,3.2)','(),SOLB,BB,3.6)').replace('[RA,T],MS,BB,3.2)','[RA,T],SOLB,IN_,3.6)').replace('MS,"yYzZ"','SOLB,"yYzZ"').replace("k and B.lampes.append((0.,-3.,zt-.3,(1.5,1.5,1.4),10.,False))","B.lampes+=[(x_,y_,zt-.35,(1.7,1.7,1.6),9.,False) for x_,y_ in((-9.,-6.),(4.,-6.),(14.,-2.),(-3.,2.))]")
exec(_p)
SBR=style(BRQ,lambda k:BRQ,Fo,BB,BL_,ORANGE,None,cas=True)
F_={'coeur':coeur,
 'aile_a':aile('aile_a',[('xx==h','rEoos'),('ccscS','cEccS'),('B=B=S','iElrS')],SA,sig=('radio','ch1','bloc')),
 'aile_b':aile('aile_b',[('ookKS','aEook'),('ccccS','cEcsS'),('ccicS','cEccS'),('ccscS','cEccS'),('r=bbS','bEb=S')],SB,sig=('consult','ch1','ch2','ch3','rea')),
 'aile_c':aile('aile_c',[('KlolS','sEKah'),('ccccS','cEcsS'),('cciclS'[:5],'cEccS'),('ccscS','cEkcS')],SC,sig=('kine','ch1','ch2','ch3')),
 'urgences':boite_simple('urgences',style(Fb,lambda k:Fb,Fo,PE and Fb,BL_,ORANGE,None),int_urg,(2,14.),NM=4,plus=plus_urg),
 'maternite':aile('maternite',[('msmim','aEmsm'),('mmsm'+'m','iEmmm'),('mmimm','mElmm')],style(Fe,lambda k:Fb,Fo,Fb,BL_,ROSE,ROSE,mot=['ggggg','g','G','G','G','g','ggggg','fbf']),span=(-12.,8.),sig=('attente','ch1','ch2'),plus=lambda B:[ens(B,mural(-6.,-6.62,3.55,0),'maternite',0,0,4.4,BL_,.1)]+[(canape(B,10.2,y,z,-90,c),pots(B,9.2,-4.4,z,1,1.4,0,.7)) for z,y,c in((0.,1.4,ROSE),(4.2,-1.2,CIELP),(7.5,1.2,JPALE)) if B.pres]),
 'parking':parking,'enfants':enfants,
 'ancienne':aile('ancienne',[('cc=EbSl'.replace('E','S'),'cc=E=Sb'.replace('E=','El')),('ql=c=cb','c=qEbll')],style(PIE,lambda k:PIE,Fe,BB,BL_,VERT,None,cas=False,mot=['afaaafa','fdf'.replace('d','a'),'aafafaa','faf']),cw=1.15,sol=(LI2,PQ_),sig=('silence','ch1'),pig=pig_anc,plus=lambda B:ens(B,mural(-10.5,-5.56,3.75,0),'ancienne',0,0,4.2,OCRE,.08)),
 'centrale':boite_simple('centrale',dict(SBR,pan=Fe),int_cent,(2,9.5),[0,3.5,7.],SOLB,[(4.6,6.4,-5.2,1.0)],6,plus=plus_cent,moi=IN_),
 'labo':aile('labo',[('LoL=','lELs'),('LL=r','iELL')],style(BRQ,lambda k:Fb,Fc,BB,BL_,BLEU,None,mot=['gggg','fbf','gggg','fbf']),cw=1.2,sig=('radio','consult'),trou=[(4.6,6.4,-2.,4.2)],plus=lambda B:(ens(B,mural(-3.,-6.1,3.45,0),'labo',0,0,4.2,BL_,.1),[garde(B,q,1.05,JAUNE) for q in([(4.55,4.25,0),(4.55,-2.,0)],[(6.45,4.25,0),(6.45,-2.,0)],[(4.55,4.25,0),(6.45,4.25,0)])])),
 'cafeteria':boite_simple('cafeteria',style(Fe,lambda k:Fe,Fj,Fb,BL_,JAUNE,None),int_caf,(2,5.2),NM=4,sol=PQ_,plus=lambda B:[ens(B,repere(P_[i],P_[(i+1)%8])[0],'cafet',2.98,3.55,3.9,BL_,.1) for P_ in [[tuple(p) for p in BAT['cafeteria']['P']]] for i in(5,1)]),
 'pharmacie':boite_simple('pharmacie',style(Fm,lambda k:Fm,Fb,Fb,BL_,VERT,None),int_pha,(4,4.5),NM=5,plus=plus_pha),
 'admin':aile('admin',[('bEa'.replace('E','l'),'Ebl'),('bK'+'b','Eib')],dict(SBR,mot=['fff','fff','fff','fff']),cw=.95,sig=('attente','consult'),plus=lambda B:ens(B,mural(0,-5.06,3.5,0),'admin',0,0,4.,BL_,.08)),
 'ecole':aile('ecole',[('q=KlS','bEq=S'),('q=q=S','oEq=S'),('b=q=S','lEq=S')],style(BRQ,lambda k:(Fb,Fb,Fe)[k],Fm,BB,BL_,ORANGE,ORANGE,mot=['ggggg','fgf','ggggg','fgf']),cw=1.1,sig=('consult','silence','attente'),plus=lambda B:(ens(B,mural(0,-5.3,3.5,0),'ecole',0,0,4.6,BL_,.1),ens(B,mural(11.1,0,9.2,90),'i_coeur',0,0,1.7,BL_,.08))),
 'lingerie':boite_simple('lingerie',style(Fc,lambda k:Fc,Fb,Fb,BL_,BLEU,None),int_lin,(1,5.2),NM=4,plus=lambda B:ens(B,mural(0,-5.06,4.05,0),'linge',0,0,4.6,BL_,.1)),
 'garage':boite_simple('garage',dict(SBR,m0=BRQ,tv=ORANGE),int_gar,(1,5.2),NM=4,sol=SOLB,moi=IN_,plus=lambda B:ens(B,mural(0,-5.06,4.05,0),'garage',0,0,5.6,BL_,.1)),
 'tunnel':tunnel,'pont':pont}
if __name__=='__main__':
    vite='vite' in sys.argv;N=[a for a in sys.argv[1:] if a!='vite'] or list(F_)
    for n in N:
        e='entrepot_sf_'+n
        try: BATT.pop(e,None);P=Paquet();LARG.clear();MEUB.clear();prend_garde(e);fab(P,e,F_[n],5 if vite else 14);e in BATT and P.assets[e].update(battants=BATT[e][:1]);e in BATT and fab(P,'sf_porte',sf_porte,8);[q.pop('vieux',None) for q in P.assets.values()];ecrit(P,e);ecrit_meubles(e);_j=D+'donnees/larg.json';_l=json.load(open(_j)) if os.path.exists(_j) else {};_l[e]=dict(LARG);json.dump(_l,open(_j,'w'))
        except Exception: import traceback;print('RATE',n,traceback.format_exc()[-900:],flush=True)
