"""pieces.py h|f [names] : the pieces of the wardrobe. Own design."""
from equip import *
s=sys.argv[1];QUI=sys.argv[2:];A=Atelier(s);J,K=A.J,A.k;fem=s=='f'
ch,pa=A.hab['chemise'],A.hab['pantalon'];tr=lambda W,L:W[:,[A.OS.index(b) for b in L]].sum(1)
BR=[f'{b}_{x}' for b in('upperarm','lowerarm','hand') for x in 'lr'];TC=ch['P'][tr(ch['W'],BR)<.35];TP=pa['P'][pa['P'][:,1]>J['thigh_l'][1]-.06]
base=np.array([0,J['pelvis'][1]-.06,J['spine_02'][2]]);hautt=np.array([0,J['neck_01'][1]-.03,J['spine_02'][2]]);TO=Tour(np.vstack([TC,TP]),base,hautt,(0,0,1))
Yt=lambda y:y-base[1]
corpsW=lambda P,r=.0:A.w(P,24)
faire=lambda n:not QUI or n in QUI
AF=np.array([0.]) 
# ---------- plate carrier: front and back plates, side bands, shoulder straps, webbing ----------
def porte_plaque():
    o=Piece();w=.262*K**.5*(.93 if fem else 1.02);h=.335*K;yc=J['spine_03'][1]+(.085 if not fem else .07);dos=yc+.012;D={'spine_03':.72,'spine_02':.28}
    for a0,y,ep in((0,yc,.030),(np.pi,dos,.028)):
        P,F=boite(w,h,ep,.011,3,(10,12,1),bombe=.004,trap=.05,coin=.30);P=TO.pose(P,Yt(y),a0,.002);o.met(P,F,A.rigide(len(P),D),0,0)
        # raised frame of the plate pocket
        P,F=boite(w*.86,h*.80,.005,.0022,2,(8,10,1),trap=.06,coin=.28);P=TO.pose(P,Yt(y-.012),a0,ep+.004);o.met(P,F,A.rigide(len(P),D),0,0)
        for i in range(5 if a0==0 else 6):  # webbing: rows of loops
            yy=y-h*.40+i*.041*K
            if a0==0 and i>3: continue
            ww=w*.80*(1-.04*i);n=7
            for q in range(n): P,F=boite(ww/n*.93,.0245,.0030,.0013,1,(1,1,1));P[:,0]+=(q-(n-1)/2)*ww/n;P=TO.pose(P,Yt(yy),a0,ep+.0088);o.met(P,F,A.rigide(len(P),D),1,1)
    # name panel, own mark place (plain), upper front
    P,F=boite(w*.56,.052*K,.004,.0018,2,(5,2,1));P=TO.pose(P,Yt(yc+h*.285),0,.0385);o.met(P,F,A.rigide(len(P),D),5,0)
    # drag handle at the back
    L=[TO.pose(np.array([[x*.055,h*.5-.012,.032+.020*np.cos(x*np.pi/2)]]),Yt(dos),np.pi)[0] for x in np.linspace(-1,1,9)];Nn=[TO.nor(np.array([Yt(dos+h*.45)]),np.array([np.pi]))[0]]*9;P,F=bande(L,Nn,.024,.004);o.met(P,F,A.rigide(len(P),D),1,1)
    # side bands, three slats each
    for sg in(-1,1):
        for i in range(3):
            y=yc-h*.32+i*.050*K;a=np.linspace(.66,np.pi-.70,16)*sg;t=np.full(16,Yt(y));L=TO.pt(t,a,.004);Nn=n1(L-(base+t[:,None]*np.array([0,1,0])));P,F=bande(L,Nn,.043*K,.0075);W=A.w(P,24);W=W*0+A.rigide(len(P),{'spine_02':.75,'spine_03':.25});o.met(P,F,W,0,0)
            P,F=boite(.030,.030,.006,.002,2,(1,1,1));P=TO.pose(P,Yt(y),sg*.93,.012);o.met(P,F,A.rigide(len(P),{'spine_02':.6,'spine_03':.4}),2,2)
    # shoulder straps, over the trapezius, padded
    Q=np.vstack([TC,A.B[(tr(A.WB,BR)<.2)&(tr(A.WB,['head','neck_01'])<.25)]]);Q=Q[Q[:,1]<J['neck_01'][1]+.02]
    for sg in(-1,1):
        x0=sg*w*.355;k=Q[abs(Q[:,0]-x0)<.022];c=np.array([yc+h*.30,J['spine_03'][2]+.02]);a=np.arctan2(k[:,1]-c[0],k[:,2]-c[1]);r=np.hypot(k[:,1]-c[0],k[:,2]-c[1]);AA=np.linspace(-.05,np.pi+.05,30);R=np.array([r[abs(a-q)<.14].max() if (abs(a-q)<.14).any() else np.nan for q in AA]);ok=~np.isnan(R);R=np.interp(AA,AA[ok],R[ok]);R=gaussian_filter(np.maximum(R,gaussian_filter(R,2)),1.6);L=np.stack([np.full(30,x0)+sg*.010*np.sin(AA),c[0]+(R+.007)*np.sin(AA),c[1]+(R+.007)*np.cos(AA)],1)
        # joined to the plates at both ends
        for e,(yy,a0,ep) in((0,(yc+h*.40,0,.030)),(29,(dos+h*.40,np.pi,.028))):
            tg=TO.pose(np.array([[(x0 if a0==0 else -x0),0,ep*.72]]),Yt(yy),a0)[0]
            for j in range(9): q=(1-j/8)**1.5;i=j if e==0 else 29-j;L[i]=L[i]*(1-q)+tg*q
        L=gaussian_filter(L,(1.1,0),mode='nearest');Nn=np.gradient(L,axis=0);Nn=np.stack([np.zeros(30),-Nn[:,2],Nn[:,1]],1);Nn=n1(Nn)*np.sign((n1(Nn)*(L-np.array([x0,c[0]-.05,c[1]]))).sum(1,keepdims=True));P,F=bande(L,Nn,.054*K,.011);W=A.w(P,24);D1=A.rigide(len(P),D);t=np.clip((P[:,1]-(yc+h*.42))/.06,0,1)[:,None]*.6;o.met(P,F,D1*(1-t)+W*t,0,0)
        P,F=bande(L[4:-4]+Nn[4:-4]*.0105,Nn[4:-4],.024*K,.003);W=A.w(P,24);D1=A.rigide(len(P),D);t=np.clip((P[:,1]-(yc+h*.42))/.06,0,1)[:,None]*.6;o.met(P,F,D1*(1-t)+W*t,1,1)
        i=6;P,F=boite(.036,.024,.007,.002,2,(1,1,1));fr=n1(np.gradient(L,axis=0))[i];b=np.cross(Nn[i],fr);P=L[i]+P[:,:1]*b+P[:,1:2]*fr+(P[:,2:]+.012)*Nn[i];o.met(P,F,A.rigide(len(P),D),2,2)
    o.fin('porte_plaque',s);return yc,h,w,D
yc=J['spine_03'][1]+(.085 if not fem else .07);h=.335*K;w=.262*K**.5*(.93 if fem else 1.02);D={'spine_03':.72,'spine_02':.28}
if faire('porte_plaque'): porte_plaque()
def poche(o,T,t,a,h0,wd,hd,dp,W,zone=5,rabat=.38,bombe=.006,sangle=True,roul=0.):
    """a closed pouch: body, flap, edge, tab and press stud"""
    f=lambda P:T.pose(P,t,a,h0,roul);P,F=boite(wd,hd,dp,.008,3,(4,5,2),bombe=bombe);o.met(f(P),F,W(len(P)),zone,0)
    if rabat: P,F=boite(wd*1.05,hd*rabat,.0055,.0022,2,(4,3,1),bombe=0);P[:,2]+=dp+bombe*.75-.0012;P[:,1]+=hd*(.5-rabat/2)+.004;o.met(f(P),F,W(len(P)),zone,0);P,F=boite(wd*1.05,.0045,dp*.98,.002,1,(3,1,3));P[:,1]+=hd*.5+.0042;P[:,2]+=.002;o.met(f(P),F,W(len(P)),zone,0)
    if sangle: P,F=boite(.022,hd*.52,.0026,.0012,1,(1,4,1));P[:,2]+=dp+bombe+.0045;P[:,1]+=hd*.13;o.met(f(P),F,W(len(P)),1,1);P,F=boite(.013,.013,.004,.0019,2,(1,1,1));P[:,2]+=dp+bombe+.0068;P[:,1]+=-hd*.06;o.met(f(P),F,W(len(P)),4,4)
def chargeur(o,T,t,a,h0,W,roul=0.):
    """an open magazine pouch with our own magazine and its rounds seen from above"""
    f=lambda P:T.pose(P,t,a,h0,roul);wd,hd,dp=.071,.118,.031;P,F=boite(wd,hd,dp,.007,3,(3,4,2),bombe=.003);o.met(f(P),F,W(len(P)),5,0)
    P,F=boite(.060,.075,.022,.004,2,(2,4,1));P[:,1]+=hd*.5+.012;P[:,2]+=.0045;o.met(f(P),F,W(len(P)),2,2)
    for i in range(3): P,F=boite(.052,.0035,.0012,.0005,1,(1,1,1));P[:,1]+=hd*.5+.022+i*.009;P[:,2]+=.0262;o.met(f(P),F,W(len(P)),2,2)
    L=np.array([[-.030,hd*.36,dp+.004],[-.030,hd*.52,dp-.001],[-.029,hd*.5+.052,.018],[0,hd*.5+.056,.015],[.029,hd*.5+.052,.018],[.030,hd*.52,dp-.001],[.030,hd*.36,dp+.004]]);P,F=tube(L,.0021,6);o.met(f(P),F,W(len(P)),3,3)
    for i in range(2): P,F=boite(wd*.96,.017,.0028,.0012,1,(3,1,1));P[:,1]+=-hd*.30+i*.041;P[:,2]+=dp+.0032;o.met(f(P),F,W(len(P)),1,1)
if faire('poches_avant'):
    o=Piece();W=lambda n:A.rigide(n,D)
    for i in(-1,0,1): chargeur(o,TO,Yt(yc-h*.235),i*.0785*K/float(np.ravel(TO.r(np.array([Yt(yc-h*.2)]),AF))[0]),.041,W)
    poche(o,TO,Yt(yc+h*.12),.36,.040,.058,.080,.024,W,rabat=.45)           # small one on the chest
    # radio with its aerial on the left side of the chest
    f=lambda P:TO.pose(P,Yt(yc+h*.10),-.40,.040);P,F=boite(.056,.112,.034,.006,2,(2,3,1));o.met(f(P),F,W(len(P)),2,2);P,F=boite(.050,.052,.036,.007,3,(3,3,2));P[:,1]-=.034;P*=[1.16,1,1.08];o.met(f(P),F,W(len(P)),5,0)
    L=np.array([[-.016,.055,.016],[-.016,.075,.016],[-.017,.13,.014],[-.020,.19,.008]]);P,F=tube(L,[.0052,.0045,.0032,.0028],8);o.met(f(P),F,W(len(P)),3,3);P,F=tube(np.array([[.013,.055,.017],[.013,.069,.017]]),.0068,10);o.met(f(P),F,W(len(P)),2,2)
    o.fin('poches_avant',s)
if faire('sac_dos'):
    o=Piece();W=lambda n:A.rigide(n,D);y=yc-.005;f=lambda P:TO.pose(P,Yt(y),np.pi,.038);P,F=boite(.205*K,.255*K,.072,.024,4,(6,8,2),bombe=.012,trap=.08);o.met(f(P),F,W(len(P)),5,0)
    P,F=boite(.165*K,.115*K,.030,.012,3,(5,4,1),bombe=.006);P[:,1]-=.050*K;P[:,2]+=.078;o.met(f(P),F,W(len(P)),5,0)
    for i in range(3):
        for q in range(4): P,F=boite(.0385,.022,.0028,.0012,1,(1,1,1));P[:,0]+=(q-1.5)*.041;P[:,1]+=-.088*K+i*.034*K;P[:,2]+=.1115;o.met(f(P),F,W(len(P)),1,1)
    for x in(-.062,.062): L=np.array([[x*K,.128*K,.010],[x*K,.131*K,.050],[x*K,.100*K,.0860],[x*K,.03*K,.0875],[x*K,-.02*K,.092]]);L=np.stack([np.interp(np.linspace(0,4,18),range(5),L[:,i]) for i in range(3)],1);L=gaussian_filter(L,(1.2,0),mode='nearest');P,F=bande(L,np.c_[np.zeros(18),np.clip(np.linspace(1.2,0,18),0,1),np.ones(18)],.021,.0028);o.met(f(P),F,W(len(P)),1,1)
    P,F=tube(np.array([[-.06,.085,.088],[0,.082,.0895],[.06,.085,.088]])*[K,K,1],.0022,6);o.met(f(P),F,W(len(P)),3,3)
    o.fin('sac_dos',s)
if faire('ceinture'):
    o=Piece();yb=J['spine_01'][1]-.030*K;W=lambda n:A.rigide(n,{'pelvis':.85,'spine_01':.15});a=np.linspace(-np.pi,np.pi,73);t=np.full(73,Yt(yb));L=TO.pt(t,a,.003);Nn=n1(L-(base+t[:,None]*np.array([0,1,0])))
    P,F=bande(L,Nn,.050*K,.0085);o.met(P,F,W(len(P)),0,0);P,F=bande(L+Nn*.0078,Nn,.030*K,.0035);o.met(P,F,W(len(P)),1,1)
    P,F=boite(.052,.036,.010,.003,2,(2,2,1),bombe=.002);P=TO.pose(P,Yt(yb),0,.013);o.met(P,F,W(len(P)),4,4);P,F=boite(.028,.020,.004,.0015,1,(1,1,1));P=TO.pose(P,Yt(yb),0,.0235);o.met(P,F,W(len(P)),2,2)
    for a0,wd,hd,dp,ra in((1.02,.085,.125,.046,.36),(1.66,.100,.135,.055,.36),(-1.72,.110,.140,.058,.36),(2.55,.078,.095,.040,.45)): poche(o,TO,Yt(yb-.030),a0,.0125,wd*K**.5,hd*K,dp,W,rabat=ra,bombe=.008)
    # small round pouches, right front
    P,F=boite(.060,.082,.034,.014,3,(2,3,1),bombe=.004);P=TO.pose(P,Yt(yb-.012),-1.02,.0125);o.met(P,F,W(len(P)),5,0)
    o.fin('ceinture',s)

from scipy.ndimage import gaussian_filter1d as g1
def coque_corps(m,e,liss=0):
    """the skin of the base under a mask of points, e outside: (P,F quads)"""
    F=A.BF[m[A.BF].all(1)];u,i=np.unique(F,return_inverse=True);F=i.reshape(-1,4);P=A.B[u].copy()
    if liss:
        E=np.vstack([F[:,[k,(k+1)%4]] for k in range(4)]);n=np.bincount(E.ravel(),minlength=len(P))
        ed_=np.sort(E,1);ue_,ct_=np.unique(ed_,axis=0,return_counts=True);bo_=np.unique(ue_[ct_==1]);P0_=P[bo_].copy()
        for _ in range(liss): P=.5*P+.5*np.stack([np.bincount(E[:,0],P[E[:,1],c],len(P))+np.bincount(E[:,1],P[E[:,0],c],len(P)) for c in range(3)],1)/n[:,None];P[bo_]=P0_
    x=np.cross(P[F[:,2]]-P[F[:,0]],P[F[:,3]]-P[F[:,1]]);N=np.zeros_like(P);[np.add.at(N,F[:,k],x) for k in range(4)];return P+n1(N)*e,F,A.WB[u],n1(N)
if faire('dessous'):  # the plain sports layer of the base: high tank top and mid-thigh shorts, matt cloth. The skin under it is listed (cache) and never drawn: nothing can show through
    o=Piece();y=A.B[:,1];doigts=[b for b in A.OS if b[:5] in('index','middl','ring_','pinky','thumb')];br=tr(A.WB,BR+doigts);mi=J['thigh_l'][1]-.56*(J['thigh_l'][1]-J['calf_l'][1]);haut_=(y>J['pelvis'][1]-.03)&(y<J['neck_01'][1]-.030)&(br<.55);bas_=(y>mi)&(y<J['spine_01'][1]+.05)&(br<.3)
    P,F,W,_=coque_corps(haut_,.0110,10);o.met(P,tri(F),W,0,0);P,F,W,_=coque_corps(bas_,.0075,8);o.met(P,tri(F),W,1,0);o.fin('dessous',s,sens=1)
    def dedans_(m,tours=2):  # the zone without its two outer rows: under the hem the skin stays
        for _ in range(tours): x=np.zeros(len(m),bool);x[A.BF[~m[A.BF].all(1)].ravel()]=1;m=m&~x
        return m
    h2,b2=dedans_(haut_),dedans_(bas_);np.save(mh.C+f'garde/cache_dessous_{s}.npy',np.where(h2[A.BF].all(1)|b2[A.BF].all(1)|(haut_|bas_)[A.BF].all(1)&(y[A.BF].max(1)<J['spine_01'][1]+.02)&(y[A.BF].min(1)>mi+.05))[0])
NK=Tour(np.vstack([A.B[tr(A.WB,BR)<.1]]),J['neck_01']-[0,.05,0],J['head']+[0,.02,0],(0,0,1),h=.012,lisse=(1.5,2))
if faire('col'):  # stand collar of the shirt
    o=Piece();a=np.linspace(-np.pi,np.pi,49);
    for h,t0,w,e in((.0085,.040,.046*K,.0032),(.0125,.026,.030*K,.004)):
        t=t0+.012*np.cos(a)*-1;L=NK.pt(t,a,h);Nn=n1(L-(NK.a+t[:,None]*NK.d));P,F=bande(L,Nn,w,e);o.met(P,F,A.w(P,16),0,0)
    o.fin('col',s)
if faire('cache_cou'):  # soft neck tube, folded
    o=Piece();a=np.linspace(-np.pi,np.pi,61);rg=np.random.default_rng(3)
    for i in range(5):
        t=.004+i*.0175+.010*np.sin(a*(1+i%3)+i*2.1)*.5-.012*np.cos(a);L=NK.pt(t,a,.012+.004*np.sin(a*3+i*1.7)+.003*(i%2));Nn=n1(L-(NK.a+t[:,None]*NK.d));P,F=bande(L,Nn,.030,.007);o.met(P,F,A.w(P,16),0,0)
    o.fin('cache_cou',s)
if faire('gants'):
    o=Piece()
    for x,sg in(('l',1),('r',-1)):
        H=[b for b in A.OS if b.endswith('_'+x) and b[:-5] in('index','middle','ring','pinky','thumb')]+[f'hand_{x}'];ha,el=J[f'hand_{x}'],J[f'lowerarm_{x}'];d=n1(ha-el);m=(tr(A.WB,H+[f'lowerarm_{x}'])>.6)&((A.B-ha)@d>-.045);P,F,W,N=coque_corps(m,.0019);o.met(P,tri(F),W,0,0)
        lat=n1(J[f'index_01_{x}']-J[f'pinky_01_{x}']);f=n1(J[f'middle_01_{x}']-ha);dos=n1(np.cross(f,lat))*sg
        if dos@(np.array([sg,0,0]))<0: dos=-dos
        bv=BVHTree.FromPolygons([tuple(p) for p in P],F.tolist());R1={f'hand_{x}':1.}
        def sur(L,h):  # drop points on the back of the hand
            Q=[]
            for p in L: r=bv.ray_cast(Vector(p+dos*.06),Vector(-dos),.12);Q.append(np.array(r[0])+dos*h if r[0] is not None else p+dos*h)
            return np.array(Q)
        c=[J[f'{q}_01_{x}'] for q in('index','middle','ring','pinky')]
        for q in range(4): B,G=boite(.0185,.030,.0075,.0032,3,(2,2,1),bombe=.002);b=sur([c[q]-f*.004],-.001)[0];o.met(b+B[:,:1]*lat*sg+B[:,1:2]*f+B[:,2:]*dos,G,A.rigide(len(B),R1),2,2)
        B,G=boite(.066,.030,.0048,.002,2,(4,2,1),bombe=.002);b=sur([(c[1]+c[2])/2-f*.040],-.0012)[0];o.met(b+B[:,:1]*lat*sg+B[:,1:2]*f+B[:,2:]*dos,G,A.rigide(len(B),R1),2,2)
        for q in range(4): # finger plates
            p0,p1=J[f'{("index","middle","ring","pinky")[q]}_02_{x}'],c[q];fd=n1(p0-p1);B,G=boite(.013,.020,.0040,.0017,2,(1,2,1),bombe=.001);b=sur([(p0*.55+p1*.45)],-.0008)[0];o.met(b+B[:,:1]*lat*sg+B[:,1:2]*fd+B[:,2:]*dos,G,A.rigide(len(B),{f'{("index","middle","ring","pinky")[q]}_01_{x}':1.}),2,2)
        PG=np.vstack([A.B[(tr(A.WB,[f'hand_{x}',f'lowerarm_{x}'])>.8)]]);T=Tour(PG,ha-d*.10,ha+d*.02,dos,h=.008,m=24);a=np.linspace(-np.pi,np.pi,33)
        for t0,w,h,e,z,du in((.066,.052,.0045,.0045,0,0),(.074,.020,.0095,.003,1,1)): L=T.pt(np.full(33,t0),a,h);Nn=n1(L-(T.a+T.d*t0));P,F=bande(L,Nn,w,e);o.met(P,F,A.rigide(len(P),{f'lowerarm_{x}':.55,f'hand_{x}':.45}),z,du)
    o.fin('gants',s)
if faire('bottes'):
    o=Piece();TFq=np.array([mh.BF[i] for i in range(len(mh.BF)) if mh.BG[i]=='helper-tights'])
    for x,sg in(('l',1),('r',-1)):
        an,ba=J[f'foot_{x}'],J[f'ball_{x}'];f=n1((ba-an)*[1,0,1]);la=np.cross([0,1,0],f);c=A.V[TFq].mean(1);k=(c[:,0]*sg>0)&(c[:,1]<an[1]+.150)&(np.linalg.norm(c-an,axis=1)<.35);F=TFq[k];u,i=np.unique(F,return_inverse=True);F=i.reshape(-1,4);P=A.V[u].copy()
        E=np.vstack([F[:,[q,(q+1)%4]] for q in range(4)]);n=np.bincount(E.ravel(),minlength=len(P))
        P0=P.copy()
        for _ in range(4): P=.5*P+.5*np.stack([np.bincount(E[:,0],P[E[:,1],q],len(P))+np.bincount(E[:,1],P[E[:,0],q],len(P)) for q in range(3)],1)/n[:,None]
        P[:,1]=np.where(P0[:,1]>an[1]+.12,P0[:,1],P[:,1]);z=np.cross(P[F[:,2]]-P[F[:,0]],P[F[:,3]]-P[F[:,1]]);N=np.zeros_like(P);[np.add.at(N,F[:,q],z) for q in range(4)];N=n1(N);P=P+N*(.0150+.012*np.clip((P[:,1]-an[1])/.10,0,1))[:,None];av=(P-an)@f;P[:,1]=np.maximum(P[:,1],.004);P[:,1]+=.010*np.clip((av-.13)/.05,0,1)*np.clip(1-P[:,1]/.06,0,1)
        W=A.w(P,10);Pf=P[F].mean(1);hb=an[1]+.030+.020*np.cos(np.clip(((Pf-an)@f)/.09,-1,1)*np.pi/2);tige=Pf[:,1]>hb
        for z,du,kk in((0,5,~tige),(5,0,tige)): uq,iq=np.unique(F[kk],return_inverse=True);o.met(P[uq],tri(iq.reshape(-1,4)),W[uq],z,du)
        # seams: a rib along the border of the leather, one around the toe, one at the heel
        Eb=np.sort(np.vstack([F[~tige][:,[r_,(r_+1)%4]] for r_ in range(4)]),1);ue,ce=np.unique(Eb,axis=0,return_counts=True);bo=np.unique(ue[ce==1]);bo=bo[P[bo][:,1]>an[1]*.6]
        if len(bo)>8: an_=np.arctan2((P[bo]-an)@la,(P[bo]-an)@f);bo=bo[np.argsort(an_)];L=P[bo]+N[bo]*.0010;L=np.vstack([L,L[:1]]);L=np.stack([g1(L[:,c_],1.5,mode='wrap') for c_ in range(3)],1);P7,F7=tube(L,.0026,6);o.met(P7,F7,A.w(P7,8),0,5)
        # sole
        q=P[P[:,1]<.050];X=np.stack([(q-an)@la,(q-an)@f],1);H=ConvexHull(X);cc_=np.array([X[H.vertices,0].mean(),(X[:,1].min()+X[:,1].max())/2]);a=np.linspace(-np.pi,np.pi,56,endpoint=False);D_=np.stack([np.sin(a),np.cos(a)],1);e=H.equations;den=D_@e[:,:2].T;r=np.where(den>1e-6,-(e[:,2]+e[:,:2]@cc_)/np.where(den>1e-6,den,1),9).min(1);r=np.minimum(r,np.linalg.norm(X-cc_,axis=1).max());r=np.r_[g1(np.r_[r[-6:],r,r[:6]],1.4)][6:-6]
        S0=cc_+D_*r[:,None];wa=1-.13*np.exp(-((S0[:,1]-.045)/.040)**2);S0[:,0]=cc_[0]+(S0[:,0]-cc_[0])*wa;R_=[]
        for y,ec in((-.0300,-.0040),(-.0265,.0005),(-.006,.0050),(.007,.0068),(.0150,.0035),(.0170,-.012)): Q=cc_+(S0-cc_)*(1+ec/np.maximum(np.linalg.norm(S0-cc_,axis=1,keepdims=True),.01));Y=np.full(56,y);Y=Y+(y<-.01)*(.0075*np.exp(-((Q[:,1]-.045)/.030)**4)+.013*np.clip((Q[:,1]-.165)/.05,0,1));R_.append(an*[1,0,1]+Q[:,:1]*la+Q[:,1:2]*f+np.c_[np.zeros(56),Y,np.zeros(56)])
        P2=np.concatenate(R_+[R_[0].mean(0)[None],R_[-1].mean(0)[None]]);G=[[i*56+j,i*56+(j+1)%56,(i+1)*56+(j+1)%56,(i+1)*56+j] for i in range(5) for j in range(56)];G=np.vstack([tri(np.array(G)),[[336,(j+1)%56,j] for j in range(56)],[[337,280+j,280+(j+1)%56] for j in range(56)]]);o.met(P2,G,A.w(P2*[1,0,1]+[0,.03,0],10),3,3)
        # toe cap and heel counter, tongue, laces, eyelets, collar
        bv=BVHTree.FromPolygons([tuple(p) for p in P],F.tolist())
        def sur(p,dr,h): r=bv.ray_cast(Vector(p+dr*.14),Vector(-dr),.30);return (np.array(r[0]) if r[0] is not None else p)+dr*h,(np.array(r[1])*np.sign(np.array(r[1])@dr) if r[0] is not None else dr)
        G_=np.linspace(0,1,8);ch_=[]
        for g_ in np.linspace(0,1,8): th=np.interp(g_,[0,.45,1],[1.25,.75,.12]);p=an+f*np.interp(g_,[0,.4,1],[.085,.045,.0])+np.array([0,np.interp(g_,[0,.4,1],[-.03,.02,.125]),0]);dr=n1(f*np.cos(th)+np.array([0,np.sin(th),0]));ch_.append((p,dr))
        L=[sur(p,dr,.0015) for p,dr in ch_];Pp=np.array([l[0] for l in L]);Nn=np.array([l[1] for l in L]);P3,F3=bande(Pp,Nn,.050,.0045);o.met(P3,F3,A.w(P3,8),1,0)
        for i in range(8):
            for c0 in(-1,1):
                p,dr=ch_[i];a0,na=sur(p+la*c0*.0225,dr,.0028);B,G2=boite(.0085,.0085,.0035,.0016,2,(1,1,1));ta=n1(np.cross(na,la));o.met(a0+B[:,:1]*np.cross(ta,na)+B[:,1:2]*ta+B[:,2:]*na,G2,A.w(B*0+a0,8),4,4)
                if i<7: p1,d1=ch_[i+1];L=np.array([sur((p+la*c0*.0225)*(1-t)+(p1-la*c0*.0225)*t,n1(dr*(1-t)+d1*t),.0065)[0] for t in np.linspace(0,1,6)]);P4,F4=tube(L,.0019,5);o.met(P4,F4,A.w(P4,8),1,1)
        T=Tour(P,an+[0,.06,0],an+[0,.17,0],f,h=.012,m=16);a=np.linspace(-np.pi,np.pi,41);L=T.pt(np.full(41,.080),a,.0005);Nn=n1(L-(T.a+T.d*.08));P5,F5=bande(L,Nn,.030,.011);o.met(P5,F5,A.w(P5,8),1,0)
    o.fin('bottes',s)
# ---------- on the head ----------
OY=(A.V[mh.CUBE['joint-l-eye']].mean(0)+A.V[mh.CUBE['joint-r-eye']].mean(0))/2;TET=A.B[(tr(A.WB,['head'])>.6)&(A.B[:,1]>OY[1]-.02)];OR=A.B[(tr(A.WB,['head'])>.6)&(abs(A.B[:,0])>abs(TET[:,0]).max()*.86)&(abs(A.B[:,1]-OY[1]+.02)<.05)]
class Calotte:
    """the round of the skull seen from its centre: az 0 in front, + to the left of the person, el up"""
    def __init__(o):
        k=TET[(TET[:,1]>OY[1]+.015)];k=k[~((abs(k[:,0])>.074)&(k[:,1]<OY[1]+.045))];o.c=np.array([0,OY[1]+.030,(k[:,2].max()+k[:,2].min())/2]);H=ConvexHull(np.vstack([k,k*[-1,1,1]]));o.e=H.equations;AZ=np.linspace(-np.pi,np.pi,97);EL=np.linspace(-.9,np.pi/2,40);a,e=np.meshgrid(AZ,EL,indexing='ij');D=o.dir(a,e).reshape(-1,3);den=D@o.e[:,:3].T;r=np.where(den>1e-6,-(o.e[:,3]+o.e[:,:3]@o.c)/np.where(den>1e-6,den,1),9).min(1).reshape(a.shape);lo=e<-.05;r=np.where(lo,r[:,[int((EL<-.05).sum())]],r);r=gaussian_filter(np.pad(r,((8,8),(0,0)),mode='wrap'),(2.2,1.6),mode='nearest')[8:-8];r[:,-1]=r[:,-1].mean();o.R=RGI((AZ,EL),r,bounds_error=False,fill_value=None)
    def dir(o,a,e): return np.stack([np.sin(a)*np.cos(e),np.sin(e),np.cos(a)*np.cos(e)],-1)
    def pt(o,a,e,h=0): a=(np.asarray(a,float)+np.pi)%(2*np.pi)-np.pi;e=np.asarray(e,float);a,e=np.broadcast_arrays(a,e);return o.c+o.dir(a,e)*(np.reshape(o.R(np.stack([a,e],-1).reshape(-1,2)),a.shape)+h)[...,None]
    def pose(o,L,a0,e0,h0,roul=0):
        c,s=np.cos(roul),np.sin(roul);x=L[:,0]*c-L[:,1]*s;y=L[:,0]*s+L[:,1]*c;r=float(np.ravel(o.R(np.array([[a0,e0]])))[0])+h0;a=a0+x/(r*np.cos(e0));e=e0+y/r;P=o.pt(a,e);d=.02;N=n1(np.cross(o.pt(a+d,e)-o.pt(a-d,e),o.pt(a,e+d)-o.pt(a,e-d)));N*=np.sign((N*(P-o.c)).sum(1,keepdims=True));return P+N*(L[:,2]+h0)[:,None]
CA=Calotte();TT1={'head':1.};WT=lambda n:A.rigide(n,TT1)
sm=lambda x,a,b:(lambda t:t*t*(3-2*t))(np.clip((np.asarray(x,float)-a)/(b-a),0,1))
def bord(kind):
    def f(a):
        a=abs((np.asarray(a)+np.pi)%(2*np.pi)-np.pi)
        if kind=='haute': return .12-.0*a+.20*sm(a,.75,1.15)*(1-sm(a,1.85,2.35))-.46*sm(a,1.95,2.55)   # open above the ears
        return .13-.42*sm(a,.62,1.10)-.10*sm(a,1.9,2.5)                                            # covers the ears
    return f
def coque(o,f,h1,h0,zone,dur,na=88,ne=20):
    a=np.linspace(-np.pi,np.pi,na,endpoint=False);rim=f(a);t=np.linspace(0,1,ne)**1.15;R=[]
    for h,tt in((h1,t[::-1]),(h0,t)):
        R+=[[CA.pt(a,rim+(np.pi/2-.02-rim)*q,h)] for q in tt[:]]
    m=[CA.pt(a,rim-.022,h1*.72+h0*.28)[None]];L=[r[0] for r in R[:ne]]+[CA.pt(a,rim-.012,h1*.96)]+[m[0][0]]+[CA.pt(a,rim-.012,h0*1.02)]+[r[0] for r in R[ne:]]
    P=np.concatenate(L);k=len(L);F=[[i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j] for i in range(k-1) for j in range(na)];P=np.vstack([P,L[0].mean(0),L[-1].mean(0)]);z=k*na;F=np.vstack([tri(np.array(F)),[[z,(j+1)%na,j] for j in range(na)],[[z+1,(k-1)*na+j,(k-1)*na+(j+1)%na] for j in range(na)]]);o.met(P,F,WT(len(P)),zone,dur)
bvC=BVHTree.FromPolygons([tuple(p) for p in A.B],A.BF.tolist())
def peau(p,h): r=bvC.find_nearest(Vector(p));q=np.array(r[0]);nn=np.array(r[1]);return q+nn*h,nn
def jugulaire(o,f,h):
    for sg in(-1,1):
        for a0,haut_ in((.95,.0),(1.95,.0)):
            p0=CA.pt(sg*a0,float(f(np.array([a0]))[0])+.05,h-.003);ch=np.array([sg*.030,OY[1]-.108,OY[2]-.012]);m0=np.array([sg*.074,OY[1]-.060,OY[2]-.062]);C_=[p0,p0*.5+m0*.5,m0,ch,np.array([0,OY[1]-.114,OY[2]-.004])] if a0<1 else [p0,p0*.45+m0*.55,m0]
            X=np.array([[np.interp(t,np.linspace(0,1,len(C_)),[c[i] for c in C_]) for i in range(3)] for t in np.linspace(0,1,22)]);Q=[];N=[]
            for j,p in enumerate(X): q,nn=peau(p,.0035);k=min(1,j/7);q=p*(1-k)+q*k;Q.append(q);N.append(nn)
            Q=g1(np.array(Q),1.,axis=0,mode='nearest');P,F=bande(Q,g1(np.array(N),2.,axis=0,mode='nearest'),.0145,.0026);o.met(P,F,WT(len(P)),1,1)
        q,nn=peau(np.array([sg*.074,OY[1]-.060,OY[2]-.062]),.006);B,G=boite(.018,.022,.004,.0017,2,(1,1,1));u=n1(np.cross([0,1,0],nn));v=np.cross(nn,u);o.met(q+B[:,:1]*u+B[:,1:2]*v+B[:,2:]*nn,G,WT(len(B)),2,2)
    q,nn=peau(np.array([0,OY[1]-.116,OY[2]-.006]),.004);B,G=boite(.046,.030,.007,.003,2,(3,2,1));u=n1(np.cross([0,1,0],nn));v=np.cross(nn,u);o.met(q+B[:,:1]*u+B[:,1:2]*v+B[:,2:]*nn,G,WT(len(B)),1,1)
def casque(nom,kind):
    o=Piece();f=bord(kind);h=.0270;coque(o,f,h,h-.0095,0,2)
    if kind=='haute':
        P,F=boite(.052,.050,.009,.003,2,(2,2,1),trap=.25,coin=.3);o.met(CA.pose(P,0,.42,h),F,WT(len(P)),2,2);P,F=boite(.030,.022,.006,.002,2,(1,1,1));P[:,2]+=.008;o.met(CA.pose(P,0,.42,h),F,WT(len(P)),4,4)
        for sg in(-1,1):
            L=np.array([CA.pt(sg*q,e,h+.0045) for q,e in zip(np.linspace(.72,2.02,18),.50+.05*np.cos(np.linspace(-1.4,1.4,18)))]);N=n1(L-CA.c);P,F=bande(L,N,.0215,.009);o.met(P,F,WT(len(P)),2,2);P,F=bande(L[1:-1]+N[1:-1]*.0085,N[1:-1],.0095,.0035);o.met(P,F,WT(len(P)),2,2)
            for q in(.80,1.92): P,F=boite(.012,.012,.0035,.0016,3,(1,1,1));o.met(CA.pose(P,sg*q,.53,h+.0125),F,WT(len(P)),4,4)
            P,F=boite(.066,.050,.0032,.0014,2,(3,3,1),coin=.25);o.met(CA.pose(P,sg*1.35,.90,h),F,WT(len(P)),5,0)
        P,F=boite(.085,.060,.0032,.0014,2,(4,3,1));o.met(CA.pose(P,np.pi,.55,h),F,WT(len(P)),5,0);P,F=boite(.070,.085,.0032,.0014,2,(4,4,1));o.met(CA.pose(P,0,1.12,h),F,WT(len(P)),5,0)
    else:
        # a small peak, a ridge from front to back, strap of cloth around
        L=np.array([CA.pt(q,.165-.03*abs(q),h) for q in np.linspace(-.78,.78,19)]);D_=n1((L-CA.c)*[1,0,1]);P1=[];na=19
        for k,(out,up) in enumerate(((-.004,.004),(.020,-.002),(.0225,-.0045),(.020,-.0065),(-.004,-.004))): P1.append(L+D_*out*np.cos(np.linspace(-.78,.78,19)*1.3)[:,None]+[0,up,0])
        P=np.concatenate(P1);F=tri(np.array([[i*na+j,i*na+j+1,((i+1)%5)*na+j+1,((i+1)%5)*na+j] for i in range(5) for j in range(na-1)]));o.met(P,F,WT(len(P)),0,2)
        for d in(-.022,.022): L=np.array([CA.pt(np.where(e>0,0,np.pi),np.pi/2-abs(e),h-.0005)+[d,0,0] for e in np.r_[np.linspace(1.02,.03,14),np.linspace(-.03,-1.25,16)]]);P,F=tube(L,.0032,6);o.met(P,F,WT(len(P)),0,2)
        a=np.linspace(-np.pi,np.pi,65);L=CA.pt(a,f(a)+.17,h-.001);P,F=bande(L,n1(L-CA.c),.026,.0032);o.met(P,F,WT(len(P)),1,1)
        for q in(-2.2,-1.2,1.2,2.2): P,F=boite(.018,.034,.004,.0017,2,(1,1,1));o.met(CA.pose(P,q,float(f(np.array([q]))[0])+.17,h+.0015),F,WT(len(P)),2,2)
    jugulaire(o,f,h-.008);o.fin(nom,s)
if faire('casque_a'): casque('casque_a','haute')
if faire('casque_b'): casque('casque_b','pleine')
if faire('radio_tete'):
    o=Piece();ox=abs(OR[:,0]).max();oc=np.array([ox-.012,OR[:,1].mean(),np.median(OR[:,2])])
    for sg in(-1,1):
        n=np.array([sg*.985,-.02,-.10]);n=n1(n);u=n1(np.cross([0,1,0],n));v=np.cross(n,u);f=lambda B:oc*[sg,1,1]+B[:,:1]*u+B[:,1:2]*v+B[:,2:]*n
        for (w,hh,d,r,z0,z,du) in((.062,.080,.018,.008,-.006,3,3),(.058,.076,.020,.009,.010,2,2),(.034,.048,.005,.0022,.0295,5,2)): B,G=boite(w,hh,d,r,4,(3,4,1),bombe=.002);B[:,2]+=z0;o.met(f(B),G,WT(len(B)),z,du)
        top=CA.pt(sg*1.38,.46,.036);L=np.array([oc*[sg,1,1]+n*.022+v*.030,oc*[sg,1,1]+n*.026+v*.058,top]);L=np.stack([np.interp(np.linspace(0,2,9),range(3),L[:,i]) for i in range(3)],1);P,F=bande(g1(L,1.,axis=0,mode='nearest'),np.tile(n,(9,1)),.016,.005);o.met(P,F,WT(len(P)),2,2)
    mo=np.array([.022,OY[1]-.072,OY[2]+.016]);L=np.array([oc+[.012,-.028,.012],oc+[.014,-.052,.045],[.070,OY[1]-.082,OY[2]-.008],mo+[.010,-.004,.018]]);L=np.stack([np.interp(np.linspace(0,3,16),range(4),L[:,i]) for i in range(3)],1);L=g1(L,1.6,axis=0,mode='nearest');P,F=tube(L,.0026,8);o.met(P,F,WT(len(P)),3,3);B,G=boite(.026,.017,.015,.0070,4,(1,1,1));o.met(L[-1]+(B-[0,0,.0075]),G,WT(len(B)),3,3);o.fin('radio_tete',s)
if faire('lunettes'):  # goggles pushed up on the full helmet
    o=Piece();h=.0290;P,F=boite(.158,.066,.030,.011,4,(12,4,2),bombe=.004);X=P[:,0]/.079;P[:,1]-=.020*np.exp(-(P[:,0]/.018)**2)*(P[:,1]<-.01);o.met(CA.pose(P,0,.50,h),F,WT(len(P)),2,2);P,F=boite(.138,.048,.008,.0035,3,(12,3,1),bombe=.004);P[:,2]+=.0275;o.met(CA.pose(P,0,.50,h),F,WT(len(P)),6,6)
    a=np.r_[np.linspace(.62,np.pi,24),np.linspace(np.pi,2*np.pi-.62,24)[1:]];e=.50-.34*sm(abs((a+np.pi)%(2*np.pi)-np.pi),.6,2.6);L=np.array([CA.pt(q,k,h+.0035) for q,k in zip(a,e)]);P,F=bande(L,n1(L-CA.c),.027,.0032);o.met(P,F,WT(len(P)),1,1);o.fin('lunettes',s)
if faire('genouilleres'):
    o=Piece()
    for x,sg in(('l',1),('r',-1)):
        a,b,c=J[f'thigh_{x}'],J[f'calf_{x}'],J[f'foot_{x}'];q=pa['P'][(pa['P'][:,0]*sg>0)&(abs(pa['P'][:,1]-b[1])<.22)];T=Tour(q,b+n1(c-b)*.16,b-n1(b-a)*.0+n1(a-b)*.16,(sg*.12,0,1),h=.012,m=30);tk=np.linalg.norm(b+n1(c-b)*.16-T.a)+.160;W=lambda n:A.rigide(n,{f'calf_{x}':.55,f'thigh_{x}':.45})
        for (w,h,d,r,y,z0,z,du,co) in((.150,.190,.014,.006,-.008,.000,5,0,.25),(.122,.142,.015,.007,-.002,.012,2,2,.35),(.074,.060,.006,.0026,.018,.0275,2,2,.0),(.090,.022,.005,.002,-.045,.0265,2,2,.0)): B,G=boite(w*K,h*K,d,r,3,(7,8,1),bombe=.007,coin=co);o.met(T.pose(B,tk+y,0,z0),G,W(len(B)),z,du)
        an=np.linspace(-np.pi,np.pi,41)
        for y in(-.062,.058): L=T.pt(np.full(41,tk+y),an,.002);P,F=bande(L,n1(L-(T.a+T.d*(tk+y))),.026,.0032);o.met(P,F,W(len(P)),1,1)
    o.fin('genouilleres',s)
if faire('epaules'):  # pocket and plain mark place on each sleeve
    o=Piece()
    for x,sg in(('l',1),('r',-1)):
        a,b=J[f'upperarm_{x}'],J[f'lowerarm_{x}'];q=ch['P'][(tr(ch['W'],[f'upperarm_{x}',f'lowerarm_{x}'])>.75)];T=Tour(q,a,b,(sg*.8,.6,0),h=.012,m=30,lisse=(1.8,3));t0=T.l*.42;W=lambda P:A.w(P,30);B,G=boite(.088*K,.112*K,.0062,.0026,2,(5,5,1),bombe=.003);P=T.pose(B*[1,-1,1],t0,0,.0015);o.met(P,G,W(P),0,0);B,G=boite(.092*K,.034*K,.0045,.002,2,(5,2,1));B[:,1]-=.045*K;B[:,2]+=.0075;P=T.pose(B,t0,0,.0015);o.met(P,G,W(P),0,0);B,G=boite(.066*K,.046*K,.0024,.001,1,(4,3,1));B[:,1]+=.014*K;B[:,2]+=.0088;P=T.pose(B,t0,0,.0015);o.met(P,G,W(P),5,0)
    o.fin('epaules',s)
if faire('chignon'):  # hair tied low: a close shell on the skull and a twisted knot at the nape, our own shape
    o=Piece();f=lambda a:.34-.30*sm(abs((np.asarray(a)+np.pi)%(2*np.pi)-np.pi),.55,1.0)-.42*sm(abs((np.asarray(a)+np.pi)%(2*np.pi)-np.pi),1.75,2.5);na,ne=80,18;a=np.linspace(-np.pi,np.pi,na,endpoint=False);rim=f(a);L=[]
    for q in np.linspace(0,1,ne): e=rim+(np.pi/2-.02-rim)*q;L.append(CA.pt(a,e,.0015+.0075*min(1,q*5)+.0016*np.sin(a*26+e*3)*min(1,q*4)))
    P=np.concatenate(L+[L[-1].mean(0)[None]]);F=np.vstack([tri(np.array([[i*na+j,i*na+(j+1)%na,(i+1)*na+(j+1)%na,(i+1)*na+j] for i in range(ne-1) for j in range(na)])),[[ne*na,(ne-1)*na+j,(ne-1)*na+(j+1)%na] for j in range(na)]]);o.met(P,F,WT(len(P)),0,0)
    c=CA.pt(np.array([np.pi]),np.array([-.36]),.020)[0]
    for k in range(3):
        t=np.linspace(0,2*np.pi,26);r=.030-.003*k;q=np.stack([r*np.cos(t+k*2.1),r*.78*np.sin(t+k*2.1),.012*np.sin(2*t+k*2.1)-.004],1);P,F=tube(c+q*[1,1,-1],.0135-.001*k,9);o.met(P,F,WT(len(P)),0,0)
    P,F=tube(c+np.stack([.020*np.cos(np.linspace(0,2*np.pi,18)),.016*np.sin(np.linspace(0,2*np.pi,18)),np.full(18,.016)],1),.0045,7);o.met(P,F,WT(len(P)),1,1);o.fin('chignon',s)
# ---------- a skin of ours: « Braise », a devil of our own. Fixing points: horns on the skull, tail at the belt, plates on chest, shoulders and shins ----------
def pointe(o,L,r0,W,zone,dur,k=10,strie=0.):
    """a horn or a tail: a tube that gets thinner along the points L, ringed"""
    L=np.asarray(L,float);m=len(L);t=np.linspace(0,1,m);r=r0*(1-t)**.75+.0012;r=r*(1+strie*np.sin(t*np.pi*26)*(1-t));P,F=tube(L,r,k);o.met(P,F,W(P) if callable(W) else W,zone,dur)
def courbe(C_,m):
    C_=np.asarray(C_,float);u=np.linspace(0,len(C_)-1,m);X=np.stack([np.interp(u,range(len(C_)),C_[:,i]) for i in range(3)],1);return g1(X,m/len(C_)*.55,axis=0,mode='nearest')
if faire('cornes'):
    o=Piece()
    for sg in(-1,1):
        b=CA.pt(sg*.62,.86,-.006);n=n1(b-CA.c);L=courbe([b-n*.012,b+n*.045+[sg*.018,.0,-.004],b+n*.075+[sg*.055,.030,-.030],b+n*.080+[sg*.060,.095,-.045],b+n*.070+[sg*.030,.150,-.020]],34);pointe(o,L,.0215,WT(34*12),0,4,k=12,strie=.09);P,F=tube(np.array([b-n*.004,b+n*.010]),[.030,.0245],14);o.met(P,F,WT(len(P)),1,2)
    o.fin('cornes',s)
if faire('queue'):
    o=Piece();y=J['pelvis'][1]+.015;b=TO.pt(np.array([Yt(y)]),np.array([np.pi]),-.004)[0];L=courbe([b+[0,0,.012],b+[0,-.03,-.075],b+[.03,-.22,-.150],b+[.10,-.44,-.155],b+[.16,-.56,-.215],b+[.15,-.52,-.315],b+[.08,-.40,-.345]],64);t=np.linspace(0,1,64)
    P,F=tube(L,.0235*(1-t)**.6+.0055+.0012*np.sin(t*np.pi*40)*(1-t),12);o.met(P,F,A.rigide(len(P),{'pelvis':1.}),0,5);d=n1(L[-1]-L[-4]);u=n1(np.cross(d,[1,.2,0]));v=np.cross(d,u);B,G=boite(.062,.085,.014,.006,3,(4,5,1),bombe=.003,trap=.98);o.met(L[-1]+B[:,:1]*u+(B[:,1:2]+.034)*d+(B[:,2:]-.007)*v,G,A.rigide(len(B),{'pelvis':1.}),1,4);o.fin('queue',s)
if faire('cuirasse'):  # closed armour in overlapping plates, covers chest, belly and back up to the collar
    o=Piece();yh=yc+.335*K*.62;hb=yh-(J['pelvis'][1]+.045)
    for i in range(6):
        y=yh-.055*K-i*hb/6.2;ht_=hb/6.2*1.42;ep=.0100+.0062*(5-i)*(1. if fem else .75)
        for a0,la_ in((0,1.18),(np.pi,1.20)):
            r=float(np.ravel(TO.r(np.array([Yt(y)]),np.array([a0])))[0]);wd=2*la_*r*(1.0 if i>0 else .74);B,G=boite(wd,ht_,.0075,.0032,3,(16,3,1),coin=.22 if i==0 else .0);B[:,1]+=-.020*K*np.cos(np.clip(B[:,0]/(wd/2),-1,1)*np.pi/2)*(1 if a0==0 else .6);P=TO.pose(B,Yt(y),a0,ep);o.met(P,G,A.rigide(len(P),{'spine_03':np.clip(1-i*.30,0,1),'spine_02':np.clip(min(i*.30,1.6-i*.30),0,1),'spine_01':np.clip((i-2)*.3,0,1)}),0 if i%2==0 else 5,2)
    for sg in(-1,1):
        for i in range(5): y=yh-.115*K-i*hb/5.8;a=np.linspace(.95,np.pi-.95,14)*sg;t=np.full(14,Yt(y));L=TO.pt(t,a,.006);P,F=bande(L,n1(L-(base+t[:,None]*np.array([0,1,0]))),hb/5.8*1.12,.006);o.met(P,F,A.rigide(len(P),{'spine_02':.6,'spine_03':.4} if i<3 else {'spine_01':.6,'spine_02':.4}),1,5)
    # our own mark: a split ember, three slanted splinters
    for x,ro,hh in((-.026,.35,.050),(0,0,.072),(.026,-.35,.050)): B,G=boite(.014,hh,.006,.0025,2,(1,4,1),trap=.85,bombe=.002);P=TO.pose(B+[x,0,0],Yt(yh-.095*K),0,.0205+.031*(1. if fem else .75),ro);o.met(P,G,A.rigide(len(P),{'spine_03':1.}),6,6)
    o.fin('cuirasse',s)
if faire('epaulieres'):
    o=Piece()
    for x,sg in(('l',1),('r',-1)):
        a,b=J[f'upperarm_{x}'],J[f'lowerarm_{x}'];q=ch['P'][(tr(ch['W'],[f'upperarm_{x}',f'clavicle_{x}'])>.6)&(abs(ch['P'][:,0])>abs(a[0])*.80)];T=Tour(q,a-n1(b-a)*.03,b,(sg*.8,.6,0),h=.013,m=26,lisse=(2,3))
        for i in range(3): B,G=boite((.205-.022*i)*K,.088*K,.0085,.0036,3,(12,4,1),bombe=.012,coin=.35);P=T.pose(B*[1,-1,1],.045+i*.058*K,0,.016-.0035*i);o.met(P,G,A.rigide(len(P),{f'upperarm_{x}':.72+.12*i,f'clavicle_{x}':.28-.12*i}),0 if i%2==0 else 5,2)
        for k_ in(-.55,0,.55): p=T.pt(np.array([.050]),np.array([k_]),.026)[0];n=n1(p-(T.a+T.d*.05));pointe(o,courbe([p-n*.010,p+n*.022,p+n*.048+[0,.014,0]],10),.0115,A.rigide(10*8,{f'upperarm_{x}':.72,f'clavicle_{x}':.28}),1,4,k=8)
    o.fin('epaulieres',s)
if faire('jambieres'):
    o=Piece()
    for x,sg in(('l',1),('r',-1)):
        b,c=J[f'calf_{x}'],J[f'foot_{x}'];q=pa['P'][(pa['P'][:,0]*sg>0)&(pa['P'][:,1]<b[1]+.10)];T=Tour(q,c+n1(b-c)*.05,b+n1(b-c)*.06,(sg*.12,0,1),h=.013,m=30)
        for i in range(4): B,G=boite((.165-.012*(3-i))*K,.112*K,.009,.0038,3,(10,4,1),bombe=.009,coin=.42);P=T.pose(B,T.l*(.12+.235*i),0,.0075+.003*i);o.met(P,G,A.rigide(len(P),{f'calf_{x}':1.} if i<3 else {f'calf_{x}':.6,f'thigh_{x}':.4}),0 if i%2 else 5,2)
    o.fin('jambieres',s)

if faire('poches_jambes'):  # cargo pockets that stand out, knee patches, back pockets, side seams
    o=Piece()
    for x,sg in(('l',1),('r',-1)):
        a,b,c=J[f'thigh_{x}'],J[f'calf_{x}'],J[f'foot_{x}'];Pp=pa['P'];q=Pp[(Pp[:,0]*sg>.004)&(Pp[:,1]<a[1]-.03)];T=Tour(q,b,a-n1(a-b)*.05,(0,0,1),h=.014,m=34,lisse=(1.2,1.6));side=np.pi/2*sg*1.0
        # which way is outside in the angles of this leg
        if (T.pt(np.array([.2]),np.array([side]),0)[0]-T.a)[0]*sg<0: side=-side
        side*=.93;W=lambda P:A.rigide(len(P),{f'thigh_{x}':1.});t0=T.l*.40
        wd,hd,dp=.158*K,.190*K,.034
        B,G=boite(wd,hd,dp,.010,3,(6,7,2),bombe=.012);o.met(T.pose(B,t0,side,.001),G,W(B),0,0)
        for y in(-.30,.06): B,G=boite(wd*1.012,.0035,.004,.0016,1,(6,1,1));B[:,1]+=hd*y;B[:,2]+=dp*.55;o.met(T.pose(B,t0,side,.001),G,W(B),0,0)
        B,G=boite(wd*1.07,hd*.36,.0075,.003,2,(6,3,1),bombe=.004);B[:,1]+=hd*.345;B[:,2]+=dp+.009;o.met(T.pose(B,t0,side,.001),G,W(B),0,0);B,G=boite(wd*1.07,.0065,dp+.010,.003,1,(6,1,2));B[:,1]+=hd*.52;o.met(T.pose(B,t0,side,.001),G,W(B),0,0)
        for u in(-.27,.27): B,G=boite(.017,.017,.0045,.0021,3,(1,1,1));B[:,0]+=u*wd;B[:,1]+=hd*.245;B[:,2]+=dp+.0195;o.met(T.pose(B,t0,side,.001),G,W(B),2,2)
        # knee: double cloth
        T2=Tour(Pp[(Pp[:,0]*sg>.004)&(abs(Pp[:,1]-b[1])<.26)],b+n1(c-b)*.17,b+n1(a-b)*.17,(0,0,1),h=.014,m=34,lisse=(1.2,1.6));B,G=boite(.150*K,.225*K,.0048,.002,2,(6,9,1),coin=.18);P=T2.pose(B,.165,0,.0035);w_=A.w(P,24);o.met(P,G,w_,0,0)
        # back pocket
        T3=Tour(Pp[(Pp[:,0]*sg>-.02)&(Pp[:,1]>a[1]-.10)],[sg*.07,a[1]-.09,a[2]],[sg*.07,a[1]+.09,a[2]],(0,0,-1),h=.014,m=20,lisse=(1.2,1.8));B,G=boite(.112*K,.120*K,.0055,.0024,2,(5,5,1),bombe=.002);P=T3.pose(B,.105,0,.003);o.met(P,G,A.w(P,24),0,0);B,G=boite(.118*K,.034*K,.005,.002,2,(5,2,1));B[:,1]+=.050*K;B[:,2]+=.0055;P=T3.pose(B,.105,0,.003);o.met(P,G,A.w(P,24),0,0)
        # side seam
        for TT_,l0,l1,an_ in((T,.012,T.l*.16,side),(T,T.l*.64,T.l-.01,side)): t=np.linspace(l0,l1,10);L=TT_.pt(t,np.full(10,an_),.0016);P,F=tube(L,.0022,6);o.met(P,F,A.w(P,16),0,0)
    o.fin('poches_jambes',s)
if faire('manchettes'):  # cuffs of the shirt with their tab
    o=Piece()
    for x,sg in(('l',1),('r',-1)):
        a,b=J[f'lowerarm_{x}'],J[f'hand_{x}'];q=ch['P'][tr(ch['W'],[f'lowerarm_{x}',f'hand_{x}'])>.6];T=Tour(q,a+(b-a)*.62,b,(0,0,1),h=.010,m=24,lisse=(1.3,3));an=np.linspace(-np.pi,np.pi,41);t1=T.l*.80;t=np.full(41,t1);L=T.pt(t,an,.004);r=np.minimum(np.linalg.norm(L-(T.a+T.d*t1),axis=1),.052*K);L=T.a+T.d*t1+n1(L-(T.a+T.d*t1))*r[:,None];P,F=bande(L,n1(L-(T.a+T.d*t1)),.046*K,.0055);o.met(P,F,A.w(P,16),0,0);B,G=boite(.052,.022,.0045,.0018,2,(3,1,1));P=T.pose(B,t1,sg*1.2,.012);o.met(P,G,A.w(P,16),1,1)
    o.fin('manchettes',s)
