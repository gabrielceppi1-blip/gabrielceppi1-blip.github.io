# neuf_cm.py (29 dec.) : les facades de CENT-MARCHES avec le kit batir/facade.py. Execute dans bat_cm.py (memes noms) : remplace facade, maison, enseigne. Contours, etages, portes et interieurs : inchanges.
import inspect
MATV['ind_signes_ens']=dict(couleur='cm_ens_col.webp',rugosite=.8,metal=0.,verre=False);COTE['ind_signes_ens']=1.;base.SANS=tuple(base.SANS)+('ind_signes_ens',)
NE={k:i for i,k in enumerate(('librairie','boulangerie','cafe','mercerie','bains','banque','biblio','mairie','theatre','poste','funi','garage','pension','luthier','halle','guichets'))}
SY=FA.STYLES;TAILLE_S=dict(SY['pierre'],mur=TA_,bandeau=(1,2,3),carreaux=2,chaine=False);CHAM_S=dict(SY['chamois'],bandeau=(1,),bois=FA.T_VERT);BLANC_S=dict(SY['blanc'],bandeau=(1,),bois=FA.T_BRUN,linteau='plat',carreaux=2);ROUGE_S=dict(SY['rouge'],bandeau=(1,),bois=FA.T_CREME)
STY=dict(banque=TAILLE_S,biblio=TAILLE_S,mairie=TAILLE_S,gare=TAILLE_S,librairie=ROUGE_S,pension=ROUGE_S,atelier=ROUGE_S,cafe=ROUGE_S,corail=CHAM_S,horloger=CHAM_S,poste=CHAM_S,dispensaire=ROUGE_S,boulangerie=BLANC_S,luthier=BLANC_S,jaune=BLANC_S,bains=BLANC_S)
# les 4 boutiques : (batiment, etage, cote) -> premiere travee, derniere, travee de la porte, enseigne, peinture, store
BOUT={('librairie',0,0):(0,2,1,'librairie',FA.T_VERT,None),('boulangerie',0,0):(0,2,1,'boulangerie',FA.T_BRUN,None),('cafe',0,3):(0,2,1,'cafe',FA.T_BORD,(FA.T_ROUGE,FA.T_CREME)),('corail',0,0):(0,2,1,'mercerie',FA.T_BLEU,(FA.T_BLEU,FA.T_CREME))}
LETTRES={'poste':(2,'poste',2.7,3.4+.42),'gare':(0,'funi',2.6,3.16),'mairie':(0,'mairie',3.9,5.26)}      # grands noms sur la pierre : cote, nom, largeur, hauteur
# la boutique du kit, pour nos etages de 3,40 m : bandeau d'enseigne, porte et impostes plus bas
_b=inspect.getsource(FA.boutique)
for a_,c_ in(('p=.34;hs=.86;','p=.26;hs=.56;'),('yv=yt-hs-.55','yv=yt-hs-.32'),('y+2.35)','y+2.2)'),('yd=y+2.35','yd=y+2.2'),('yt-hs+.06,yt-.17,z+.10','yt-hs+.03,yt-.15,z+.10'),('yt-hs+.10,yt-.21,z+.115','yt-hs+.055,yt-.175,z+.115'),('yt-hs+.10,yt-.21,z+.125','yt-hs+.045,yt-.165,z+.125')): assert a_ in _b,a_;_b=_b.replace(a_,c_)
_n=dict(FA.__dict__,SIG='ind_signes_ens');exec(inspect.getsource(FA.enseigne)+_b,_n);boutique_cm=_n['boutique'];lettres_=_n['enseigne'];_bo=FA._bo
def lettres(B,r,k,x,y,w,z=.012): lettres_(B,r,NE[k],x-w/2/.96,x+w/2/.96,y-w/12.8-.1,y+w/12.8+.1,z)
def enseigne(B,r,k,x,y,w,t=BLEU):
    """painted board with cream letters; dark letters go straight on a slab of stone"""
    h=w/6.4+.16;s=k in('banque','biblio','mairie','poste','funi');B.loin or _bo(B,r,x-w/2-.14,x+w/2+.14,y-h/2,y+h/2,.0,.07,PI_ if s else PE,'xXyYZ',0 if s else t);lettres(B,r,k,x,y,w,.075)
def vit(B,r,o,st,g=0,ep=.17):
    """a true window: the frame of the kit, clear pane, the frame seen from the room as well. One shoots through"""
    num=(g%40,1+g%3);FA.fenetre(B,r,o,st,num,ep,fausse=False);a0,a1,b0,b1=o;t=st['bois']
    if not B.pres: return
    FA.vitre(B,r,a0+.055,a1-.055,b0+.05,b1-.055,-ep-.004,num,FA.CLAIR);m=(b0+b1)/2;c=(a0+a1)/2
    for q in((a0,a0+.08,b0,b1),(a1-.08,a1,b0,b1),(a0+.08,a1-.08,b0,b0+.09),(a0+.08,a1-.08,b1-.08,b1),(a0+.08,a1-.08,m-.03,m+.03),(c-.012,c+.012,b0+.09,b1-.08)): B.boite(r,*q,-ep-.035,-ep-.01,PEINT_,'zY' if q[2]==b0 and q[1]-q[0]>.2 else 'z',t)
PEINT_=FA.PEINT
def soub(B,r,L,z,O,st=None,h=.75):
    """the stone foot of a wall, cut at the doors"""
    if B.loin: return
    x=0.;D_=sorted((o[0]-.26,o[1]+.26) for o in O if o[2]<z+.3)
    for a,b_ in D_+[(L,L)]:
        if a-x>.08: _bo(B,r,x-(.05 if x==0 else 0),a+(.05 if a==L else 0),z-.3,z+h,-.02,.05,PI_,'xXYZ');B.pres and _bo(B,r,x-(.08 if x==0 else 0),a+(.08 if a==L else 0),z+h,z+h+.06,-.02,.085,PI_)
        x=max(x,b_)
def encadre(B,r,o,st):
    """stone surround of a street door, small cornice"""
    p=st['pierre'];a0,a1,z,h=o
    if B.loin: return
    for a,b_ in((a0-.24,a0),(a1,a1+.24)): _bo(B,r,a,b_,z,h,-.03,.08,p);B.pres and _bo(B,r,a-.03,b_+.03,z,z+.35,-.03,.115,p)
    _bo(B,r,a0-.28,a1+.28,h,h+.24,-.03,.10,p);_bo(B,r,a0-.38,a1+.38,h+.24,h+.33,-.03,.24,p)
def ouv(c,x,w,z):
    f=min(.55,w*.32);return {'f':(x-f,x+f,z+.85,z+2.55),'b':(x-.58,x+.58,z,z+2.5),'d':(x-.75,x+.75,z,z+2.42),'D':(x-1.15,x+1.15,z,z+2.8),'a':(x-.62,x+.62,z+.85,z+2.8),'o':(x-.34,x+.34,z+1.5,z+2.2)}.get(c)
def facade(B,n,S,i,k,p,q,z,zt,mo,mat,rue):
    """one side of one floor, same openings as before, dressed by the kit"""
    st=STY[n];cave=mat==PI_;mur=TA_ if cave else st['mur'];L=math.dist(p,q);w=L/max(1,len(mo));g0=sum(map(ord,n))+i*3+k*5;X=[];O=[];b_=BOUT.get((n,k,i));t=st['bois']
    for j,c in enumerate(mo):
        x=(j+.5)*w
        if b_ and b_[0]<=j<=b_[1]: continue
        if c in'vG': c='f' if w<2.7 else 'F'
        if c=='F': X+=[('f',x+s*.66,(x+s*.66-.52,x+s*.66+.52,z+.85,z+2.55)) for s in(-1,1)]
        else: X.append((c,x,ouv(c,x,w,z)))
    O=[o for _,_,o in X if o];big=[]
    if b_: x0,x1=b_[0]*w+(.34 if b_[0]==0 else .14),(b_[1]+1)*w-(.34 if b_[1]==len(mo)-1 else .14);big=[(x0,x1,z,z+3.1)]
    r=mur6(B,p,q,z,zt,EP,mur,EN['blanc'] if k%2==0 else EN[S.get('ded','creme')],trous=sorted(O+big))
    if b_:
        h=3.1;xd=(b_[2]+.5)*w;f=(xd-x0-.26-.675)/max(.01,x1-x0-.52-1.35);f=min(1.,max(0.,f));PO=boutique_cm(B,r,x0,x1,z,h,st,NE[b_[3]],b_[4],f,b_[5],B.pres,(g0%40,0));xi0,xi1=x0+.26,x1-.26
        for a,c in((x0,xi0),(xi1,x1)): B.bloc(r,a,c,z,z+h,-.2,.05,'xXzZ')
        B.bloc(r,x0,x1,z+h-.56,z+h,-.2,.05,'yzZ')
        if B.pres:       # the same shop front seen from the room
            for a,c in((x0,xi0),(xi1,x1)): B.boite(r,a,c,z,z+h-.56,-.2,-.05,PE,'zxX',b_[4])
            B.boite(r,x0,x1,z+h-.56,z+h,-.2,-.05,PE,'zy',b_[4]);[B.boite(r,a,c,z,z+.55,-.16,-.12,PE,'zY',b_[4]) for a,c in((xi0,PO[0]),(PO[1],xi1)) if c-a>.35]
        O=O+[PO]
    for j,(c,x,o) in enumerate(X):
        g=g0+j
        if o is None:
            if c=='t' and not B.loin: ec(B,r,'rue%d'%min(3,BAT[n]['k']+(k>0)),x,z+2.5,.62,dz=.02)
            continue
        if c in'aD': arc(B,r,o[0],o[1],o[3]-(o[1]-o[0])/2,o[3],EP,mur,mv=PI_,l=.17,jamb=o[2],n=10)
        if c in'fao': vit(B,r,o,dict(st,linteau='non') if c=='a' else dict(st,carreaux=1) if c=='o' else st,g)
        elif c=='b':
            if B.pres: fen(B,r,o,t,True,EP,g,None);FA.linteau(B,r,o,st)
            else: FA.fenetre(B,r,o,st,(g%40,1),.17)
            (k==1 and S.get('arc') and i==0) or ferronnerie(B,r,x-.95,x+.95,z,.72,SOMBRE,False)
        elif c in'dD':
            c=='d' and encadre(B,r,o,st);B.boite(r,o[0]-.24,o[1]+.24,z-.4,z-.005,-.02,.35,PI_,"xXyYZ")
            if B.pres: B.boite(r.a(o[0]+.03,0,-.13).ry(math.radians(-80)),0,min(1.1,(o[1]-o[0])*.75),z+.02,z+2.38,-.03,.03,W_ if c=='D' else PE,"xXyYzZ",0 if c=='D' else FA.T_VERT if t in(FA.T_CREME,FA.T_BLANC) else t);rue and lanterne_(B,r,o[1]+.42,z+2.2)
            elif not B.loin: B.boite(r,*o,-.24,-.2,PE,"Z",13)
    if rue and not cave:
        soub(B,r,L,z,O+big);C_X=[(j+1)*w for j in range(len(mo)-1) if w>1.9 and not(b_ and b_[0]<=j+1 and j<=b_[1])]      # one group of small true things a front, never more
        if C_X and L>8 and B.pres: x=C_X[g0%len(C_X)];FA.coffret(B,r,x,z+1.15,haut=2.6) if g0%2 else FA.grille(B,r,x,z+1.2)
    return r,O
def maison(n):
    S=ST[n];st=STY[n];b_=BAT[n];Z=b_['Z'];P=[tuple(map(float,p)) for p in b_['P']];nb=len(Z)-1;row=b_['g']=='M';X0,X1,Y0,Y1=min(p[0] for p in P),max(p[0] for p in P),min(p[1] for p in P),max(p[1] for p in P);S['m']=[st['mur']]
    KR=[k if k=='m' or i not in(len(P)-(2 if S.get('esc')!='x' else 9),1 if S.get('esc','e')=='e' else len(P)-1) else 'w' for i,k in enumerate(S['K'])]
    def f(B):
        dz=S.get('dz',round(Z[nb]-Z[nb-1]-HE_,2));dz=0 if dz<.2 else dz;zs=Z[nb]-dz;e=S.get('esc','e');xc={'e':X1-EP-1.78,'o':X0+EP+1.78}.get(e,e);ys=S.get('ys',Y1-EP-4.61);T=(xc-1.6,xc+1.6,ys,ys+4.45);sol=S.get('sol',PQ_)
        dalle_poly(B,P,Z[0],1.2+Z[0],(),S.get('sol0',TM_),PI_,2.6)
        if row: r,L=repere(P[0],P[1]);bx(B,r,0,L,-.9,0,0,4.6 if S.get('arc') else 1.9,DL,"xXYZ",0,True)
        elif not S.get('perron'): trottoir(B,P,1.7,-.01)
        for k in range(1,nb): dalle_poly(B,P,Z[k],EP,[T],sol if k%2 else PQ_,EN['blanc'],2.6)
        dalle_poly(B,P,zs,EP,[T],TM_,EN['blanc'],2.6);B.piece=(P,T)
        for k in range(nb):
            z=Z[k];z1=Z[k+1] if k<nb-1 else zs;zt=z1-EP;pd=[]
            for i,(p,q) in enumerate(zip(P,P[1:]+P[:1])):
                mo=S['mo'][min(k,len(S['mo'])-1)][i];rue=k==0 and (i==0 or not row) or row and k==1 and i==2;cave=row and k==0 and i in(1,2,3);r,O=facade(B,n,S,i,k,p,q,z,zt,mo,PI_ if cave else st['mur'],rue);L=math.dist(p,q);u=((q[0]-p[0])/L,(q[1]-p[1])/L);pd+=[(p[0]+u[0]*(o[0]+o[1])/2-u[1]*.5,p[1]+u[1]*(o[0]+o[1])/2+u[0]*.5) for o in O if o[2]<z+.3]
                B.boite(r,0,L,zt-.004,z1,-.02,.012,TA_ if cave else st['mur'],"Z")
                if S['K'][i]=='m' or cave and i==2: continue
                if k<nb-1: (k+1 in st['bandeau'] or cave) and FA.bandeau(B,r,L,z1-.02,st)
                elif n=='mairie': FA.corniche(B,r,L,z1-.74,PI_,.78)
                elif dz and KR[i]=='s': _bo(B,r,-.06,L+.06,zt+.02,zt+.2,-.02,.07,PI_);_bo(B,r,-.12,L+.12,zt+.2,z1-.02,-.02,.16,PI_)      # moulding under the eaves
                elif not dz: FA.bandeau(B,r,L,z1-.22,st,.2,.12)
                st['chaine'] and not cave and [FA.chaine(B,r,x,s,z+(.81 if rue else 0),z1,PI_) for x,s in((0.,1),(L,-1))]
                if k==nb-1 and i%2==0 and L>6: FA.descente(B,r,.17 if i%4 else L-.17,Z[1] if S.get('arc') and i==0 or row and i==2 else Z[0],z1-.1,FA.T_VERT if st is not BLANC_S else FA.T_BRUN)
            volees(B,xc-.775,xc+.775,ys,ys+3.,T[3],z,Z[k+1]-z,1.45,BB);cage(B,T,z,zt,k,S.get('cote'));salles(B,n,k,P,z,zt,T,pd,sum(map(ord,n))%17+k*2+S.get('gr',0),S)
        if dz: [mur_m(B,p,q,zs-EP,Z[nb]-.02,EN['blanc'],[],.14,0,EN['creme']) for a,b2,c,d in((T[0]-.07,T[1]+.07,T[2]-.02,T[3]+.14),) for p,q in(((a,d),(a,c)),((b2,c),(b2,d)),((b2,d),(a,d)),((a,c),(b2,c)))]
        if n in LETTRES: i,ky,w,y=LETTRES[n];r,L=repere(P[i],P[(i+1)%len(P)]);enseigne(B,r,ky,L/2,y,w)
        S.get('arc') and arcade(B,P[0],P[1],Z[0],Z[1]);S.get('perron') and perron(B,P,Z[0])
        if n in('banque','biblio'): r,L=repere(P[0],P[1]);bx(B,r,L/2-2.4,L/2+2.4,Z[1]+.02,Z[1]+1.12,2.46,2.86,PI_,'xXYZz',0,True);lettres(B,r,n,L/2,Z[1]+.58,3.9,2.87)      # the name, cut in the stone of the balustrade
        if dz: toit_v(B,P,zs,dz,KR,[T])
        else: [balustre(B,*(repere(p,q)[0].p(u,0,-.16)[:2] for u in(0.,math.dist(p,q))),zs) for p,q in zip(P,P[1:]+P[:1])]
        if S.get('tour'): beffroi(B,T,Z[nb])
        else: dessus(B,n,Z[nb],dec(P,[-2.3 if dz and k=='s' else -.4 for k in KR]),T,S)
        B.dedans.append((X0,Y0,X1,Y1,-.1,zs-.3))
    return f
