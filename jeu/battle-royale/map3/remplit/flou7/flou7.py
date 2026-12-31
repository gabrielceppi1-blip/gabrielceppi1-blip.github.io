"""flou7.py <pret> <data> : les camions en aplats (citerne OSTREVAL, camion bache VELTORN, camion BRUMAL, camions militaires) : vraies matieres, roues, phares, calandre, plaques. Classe par case de leur palette de couleurs. Fonctions de flou6/flou6.py. De loin : un seul morceau sur f7_loin (memes couleurs que de pres). Relancable ; piece absente ou changee : ligne REFUS. --empreintes : note l'etat attendu dans avant.json"""
import sys,os,glob,functools;ICI=os.path.dirname(os.path.realpath(__file__))+'/';sys.path[:0]=[ICI+'../flou6']
import flou6 as F;from flou6 import *
from PIL import Image
from scipy.spatial import ConvexHull;from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
ICI=os.path.dirname(os.path.realpath(__file__))+'/';F.TV=TV='ind_tv_f7_';F.ICI=ICI;assert ICI.endswith('/flou7/');PE=F.PEINT;LA=F.LARMEE;f7=lambda n,**k:dict(PE,couleur='f7_%s_col.webp'%n,**k);bois=dict(PE,couleur='tf_bois_col.webp',relief='tf_bois_nor.webp',rugosite_metal='tf_bois_arm.webp',rugosite=.9);toile=dict(PE,couleur='gu_toile_col.webp',relief='gu_toile_nor.webp',rugosite_metal='gu_toile_arm.webp',rugosite=.85)
F.MA.update(roues=f7('roues',relief='f7_roues_nor.webp',rugosite_metal='f7_roues_arm.webp'),cuve=dict(F.f6('tole'),couleur='f7_cuve_col.webp'),signes=f7('signes'),bois=bois)
pt=lambda c:dict(PE,teinte=teinte(c));SO=(74,76,79)      # dessous, reservoirs, garde-boue
S={'rp_camion_citerne':dict(caisse=(170,46,36),porte=0,plaque=0),'rp_camion_bache':dict(caisse=(52,112,108),toile=(206,190,150),bois=(152,118,84),porte=264,plaque=344),'rp_camion_fret':dict(caisse=(40,92,164),porte=None,plaque=688),'gu_camion':dict(caisse=(112,122,76),toile=(160,158,108),bois=(116,112,74),porte=528,plaque=688)};S['gu_camion_b']=S['gu_camion']
def rep(t,gu): return np.stack([t[...,1],-t[...,0],t[...,2]],-1) if gu else t      # repere commun : l'avant vers -y
Vieux=F.V
class V7(Vieux):
    def __init__(s,B,k,mat,FA):
        super().__init__(B,k,mat,FA);s.l=s.t;s.D={}
    def met(s,nom,q,uv,mat=None):      # une matiere = un seul morceau, meme servie en plusieurs fois
        q=q&s.libre;s.libre&=~q;a=s.D.setdefault(nom,[np.zeros(len(q),bool),np.zeros((len(q),3,2)),mat]);a[1][q]=uv[q];a[0]|=q
    def fin(s):
        l=s.libre;s.libre=np.ones(len(l),bool);[Vieux.met(s,n,q,uv,m) for n,(q,uv,m) in s.D.items()];s.libre=l;return super().fin()
    def case(s,*L): return np.any([(np.abs(s.q-c)<[.011,.013]).all(1) for c in L],0)
F.V=V7
# de loin : un seul morceau sur f7_loin (512) : petites copies des images non repetees, et une case de couleur moyenne par matiere repetee
ATLAS={'f7_signes_col.webp':(0,0,256),'f6_signes_col.webp':(0,256,256),'f6_distrib_col.webp':(256,256,256),'f7_roues_col.webp':(256,0,128),'f6_roues_col.webp':(384,0,128),'f6_camion_col.webp':(256,128,128)};LOIN=dict(couleur='f7_loin_col.webp',rugosite=.7,metal=0.,verre=False);NOTE='--empreintes' in sys.argv;CASES=[] if NOTE else json.load(open(ICI+'cases.json'));F.MA['loin']=LOIN
def zone(m,uv):
    if m['couleur'] in ATLAS: x,y,w=ATLAS[m['couleur']];u=uv-(np.floor(uv.mean(1,keepdims=True)) if uv.ndim==3 else 0);return (np.clip(u,.01,.99)*w+[x,y])/512
    c=[m['couleur'],m.get('teinte')]
    if c not in CASES:
        assert NOTE,'couleur lointaine inconnue';CASES.append(c)
    i=CASES.index(c);assert i<64;return np.broadcast_to(np.array([392+i%8*16,136+i//8*16])/512.,uv.shape)
def loin(B,P_,mats):      # les morceaux de distance moyenne fondus en un seul, image f7_loin ; les plaques s'ecartent encore de 3 cm (la profondeur est moins fine de loin)
    A=[]
    for k in P_:
        I=rangs(B,k).reshape(-1);u=zone(mats[k['m']],lire(B,k,'u')[I].reshape(-1,3,2).astype(float)).reshape(-1,2);r=lire(B,k,'r')[I];A.append(np.concatenate([place(B,k)[I]+r[:,:3]/127.*.03*k['m'].endswith('_signes'),r,lire(B,k,'c')[I],u],1))
    A=np.concatenate(A);mn=A[:,:3].min(0);sz=np.maximum(np.ptp(A[:,:3],axis=0),1e-6);A[:,:3]=np.round((A[:,:3]-mn)/sz*65535);A[:,11:]=np.round(A[:,11:]*8192)/8192;A,inv=np.unique(A,axis=0,return_inverse=True);inv=inv.reshape(-1);o=dict(P_[0],m=TV+'loin',n=len(A),i=len(inv),w=int(len(A)>65535),mn=mn.tolist(),sz=sz.tolist())
    for q,a in(('p',np.c_[A[:,:3],np.zeros(len(A))]),('r',A[:,3:7]),('c',A[:,7:11]),('u',A[:,11:]),('x',inv)): B.extend(b'\0'*(-len(B)%4));o[q]=len(B);B.extend(a.astype(TA[q][0] if q in TA else '<u4' if o['w'] else '<u2').tobytes())
    return [o]
def image_loin():
    s=lambda x:np.where(x<=.0031308,x*12.92,1.055*np.maximum(x,1e-9)**(1/2.4)-.055);G=Image.new('RGB',(512,512),(120,120,120))
    ou=lambda n:Image.open(next(f for f in(ICI+'images/'+n,F.P+n) if os.path.exists(f))).convert('RGB')
    for n,(x,y,w) in ATLAS.items(): G.paste(ou(n).resize((w,w),Image.LANCZOS),(x,y))
    for i,(n,t) in enumerate(CASES): c=lin(np.asarray(ou(n))/255.).reshape(-1,3).mean(0)*np.array(t or [1,1,1]);G.paste(tuple(int(round(float(x)*255)) for x in s(c.clip(0,1))),(384+i%8*16,128+i//8*16,400+i%8*16,144+i//8*16))
    G.save(ICI+'images/f7_loin_col.webp',quality=92,method=6);json.dump(CASES,open(ICI+'cases.json','w'))
def rouelles(v,pn):      # chaque pneu : centre, rayon, axe (0, 1 ou 2)
    if '_r' in v.F: return v.F['_r']
    p=np.round(v.l[pn].reshape(-1,3)*500).astype(int);_,i=np.unique(p,axis=0,return_inverse=True);T=i.reshape(-1,3);m=T.max()+1;_,c=connected_components(coo_matrix((np.ones(2*len(T)),(np.r_[T[:,0],T[:,0]],np.r_[T[:,1],T[:,2]])),(m,m)),False);c=c[T[:,0]];L=[]
    for j in np.unique(c):
        q=v.l[pn][c==j].reshape(-1,3);z=np.ptp(q,axis=0)
        if z.max()>.7: L.append(((q.min(0)+q.max(0))/2,np.sort(z)[1:].mean()/2,int(z.argmin())))
    v.F['_r']=L;return L
def camion(v,nom):
    if v.k['m'].startswith('ind_peint'): return []
    s=S[nom];no='_'+nom.split('_')[-1] if nom[:2]=='rp' else '_gu';gu=nom.startswith('gu');v.l=rep(v.t,gu);n=np.cross(v.l[:,1]-v.l[:,0],v.l[:,2]-v.l[:,0]);n/=np.maximum(np.linalg.norm(n,axis=1),1e-12)[:,None];l,c=v.l,v.l.mean(1);x,y,z=l[...,0],l[...,1],l[...,2];v.q=v.m*2 if nom=='rp_camion_bache' else v.m;ba='bache' in nom or gu;L=[]
    k=lambda *a:v.case(*a);H=lambda x0,x1,y0,y1:(lambda a,b:np.stack([(x0+a*(x1-x0))/1024,(y0+b*(y1-y0))/1024],-1));bo=lambda q,a:(lambda w:((w-w.min())/max(np.ptp(w),1e-6)))(a[q]) if q.any() else 0
    def cale(q,a,b,Z,mat):      # chaque morceau relie de q etire sur la zone Z de l'image
        q=q&v.libre
        if not q.any(): return
        p=np.round(l[q].reshape(-1,3)*50).astype(int);_,i=np.unique(p,axis=0,return_inverse=True);T=i.reshape(-1,3);m=T.max()+1;_,g=connected_components(coo_matrix((np.ones(2*len(T)),(np.r_[T[:,0],T[:,0]],np.r_[T[:,1],T[:,2]])),(m,m)),False);g=g[T[:,0]];uv=np.zeros((len(q),3,2));Q=np.where(q)[0]
        for j in np.unique(g): r=Q[g==j];uv[r]=H(*Z)(bo(r,a),bo(r,b))
        v.met(mat,q,uv)
    # roues
    pn=k((.82,.96));R=rouelles(v,pn);ro=pn|k((.54,.44),(.54,.58),(.55,.43));uv=np.zeros((len(ro),3,2));ok=np.zeros(len(ro),bool)
    for o,r,ax in R:
        a,b=[i for i in(0,1,2) if i!=ax];d=l-o;q=ro&(np.hypot(d[...,a],d[...,b]).max(1)<r*1.12)&(np.abs(d[...,ax]).max(1)<.34)&~ok;fl=q&((np.abs(n[:,ax])>.55)|(np.hypot(d[...,a],d[...,b]).max(1)<r*.72));sg=np.sign(d[...,ax].mean(1))[:,None]
        uv[fl]=np.stack([(640+d[...,a]*sg/r*380)/1024,(384-d[...,b]/r*380)/1024],-1)[fl];ba_=q&~fl;an=np.unwrap(np.arctan2(d[...,b],d[...,a]),axis=1);uv[ba_]=np.stack([(8+(np.clip(d[...,ax]/.32+.5,0,1))*238)/1024,an/(2*math.pi)*3],-1)[ba_];ok|=q
    v.met('roues',ok,uv)
    cale(k((.56,.68)),x,-z,(256,512,768,1024),'roues');av=(n[:,1]<-.5)
    cale(k((.96,.94))&(c[:,1]<-2.5),x,-z,(512,768,768,1024),'roues');cale(k((.92,.94),(.91,.93))&(c[:,1]<-1.6)&(np.abs(n[:,0])>.4),y,-z,(768,1024,768,896),'roues')
    vi=k((.32,.06),(.20,.06),(.30,.06),(.30,.08),(.40,.08),(.32,.04),(.32,.08));v.met('roues',vi,H(770,1022,898,1022)(np.where(np.abs(n[:,:1])>.6,(y%1.)*.98,((x+1.3)/2.6).clip(0,1)),((2.25-z)/.75).clip(0,1)))
    pl=k((.06,.90),(.07,.91));p0=s['plaque'];w=np.where(c[:,1:2]>0,1,-1);v.met('signes',pl,np.where((c[:,1]>0)[:,None,None],H(p0,p0+336,888,956)(((1.15-x)/.6).clip(0,1),((.73-z)/.18).clip(0,1)),H(p0,p0+336,888,956)(((x+.28)/.75).clip(0,1),((.665-z)/.11).clip(0,1))))
    v.met('chrome',k((.78,.80),(.82,.42))&(c[:,1]<-1.4),boite(l,.39),MA['inox'])
    # chargement
    ca=k((.82,.80),(.80,.82));arr=c[:,1]>-.68;b3=boite(l,.588)
    if 'citerne' in nom:
        X,Y=y,np.where(1,1,1);S_=.97*np.abs(np.arctan2(x/1.1,(z-2.1)/.8));tk=k((.92,.80));bout=np.abs(n[:,1])>.72;cy=np.stack([(X+.3)/1.95,S_/1.95],-1);pt_=np.stack([x/1.95+.5,(2.9-z)/1.95+.293],-1);v.met('cuve',tk,np.where(bout[:,None,None],pt_,cy));Q=l[tk].reshape(-1,3)
        for sg in(-1,1):      # les deux bouts de la cuve avaient des triangles manquants : un fond plein
            
            if ('_fond',sg) not in v.F: e=Q[:,1].max() if sg>0 else Q[:,1].min();P2=Q[np.abs(Q[:,1]-e)<.25];P2=P2 if len(np.unique(P2.round(2),axis=0))>7 else Q;v.F['_fond',sg]=P2[ConvexHull(P2[:,[0,2]]).vertices][:,[0,2]],e
            h,e=v.F['_fond',sg]
            T=np.array([(h[0],h[i],h[i+1]) for i in range(1,len(h)-1)]);T=T if sg<0 else T[:,::-1];p=np.zeros((T.size//2,3));p[:,0]=T[...,0].reshape(-1);p[:,2]=T[...,1].reshape(-1);p[:,1]=e-.012*sg;co=lire(v.B,v.k,'c')[v.I[tk].reshape(-1)].mean(0);L.append([p,np.tile([0,sg,0],(len(p),1)).astype(float),np.tile(co.astype(float),(len(p),1)),np.stack([p[:,0]/1.95+.5,(2.9-p[:,2])/1.95+.293],1),'cuve',1])
        lar=ca&arr&(n[:,2]>.8)&(c[:,2]>1.1)&(c[:,2]<1.45);v.met('pont',lar,boite(l,.9),dict(LA,teinte=teinte((138,140,142))))
    if nom=='rp_camion_fret': v.met('caisson',ca&arr&(c[:,2]>1.3),b3,pt((232,230,220)))
    if ba:
        la=k((.96,.80),(.94,.78),(.92,.78));pz=np.abs(n[:,2:])>.7;al=np.stack([np.where(pz,x*.6,(z-1.3)/.175/9+.02),y*.42],-1);al2=np.stack([(z-1.3)/.175/9+.02,x*.42],-1);v.met('bois'+no,la,np.where((np.abs(n[:,1])>.7)[:,None,None],al2,al),dict(bois,teinte=teinte(s['bois'],(141,114,86))))
        to=k((.56,.80)) if gu else (v.m[:,0]>.5)|(v.m[:,1]>.5);v.met('toile'+no,to,boite(l,.5),dict(toile,teinte=teinte(s['toile'],(157,143,102))));v.met('bois2',k((.82,.46),(.80,.48),(.80,.46),(.84,.46))&arr&(c[:,2]>.95),boite(l,.55),dict(bois,teinte=teinte((150,122,92),(141,114,86))))
    b5=boite(l,.5);v.met('bois2',k((.78,.48),(.76,.48)),np.where((np.ptp(z,axis=1)>np.ptp(x+y,axis=1))[:,None,None],b5,b5[...,::-1]),dict(bois,teinte=teinte((166,132,96),(141,114,86))))
    # caisse, siege, dessous
    v.met('caisse'+no,ca,b3,pt(s['caisse']));v.met('siege',k((.52,.54),(.56,.56),(.56,.54)),boite(l,1.),dict(toile,teinte=teinte((120,84,58),(157,143,102))));noir=v.libre&(v.col.max(1)<.17);v.met('dessous',noir,b3,pt(SO));rouge=v.libre&(v.col[:,0]>.5)&(v.col[:,1]<.35);v.met('signes',rouge,H(795,805,628,638)(y%1,z%1));v.met('dessous',v.libre,b3,pt(SO))
    # plaques
    nl=n
    def plaque(q,ab,rect,im):
        try: L.append(v.colle(q,ab,rect,im,.008))
        except ValueError: print('   ',nom,'plaque hors de la piece',rect)
    for g in(-1,1):
        ab=np.stack([g*y,-z],-1);sd=nl[:,0]*g
        if s['porte'] is not None: plaque(ca&(sd>.7)&(c[:,1]<-.75)&(c[:,1]>-1.95),ab,(-g*1.32-.23,-g*1.32+.23,-1.24,-.78),(s['porte'],s['porte']+256,624,880))
        if 'citerne' in nom: plaque(tk&~bout&(c[:,0]*g>0),np.stack([g*y,S_],-1),(g*1.02-1.42,g*1.02+1.42,1.05,1.63),(0,1024,0,208))
        if 'fret' in nom: plaque(ca&arr&(c[:,2]>1.3)&(sd>.6),ab,(g*1.25-1.4,g*1.25+1.4,-2.62,-1.53),(0,1024,216,616))
    return L
F.M={n:functools.partial(camion,nom=n) for n in S}
COUL=('creme','bleu','orange','vert')
F.MA['lettres']=f7('lettres')
def cannele(a0,a1,z0,z1,sg,axe,pro,creux,n):      # panneau de tole pliee : n plis en trapeze entre a0 et a1, face vers sg*axe
    x=np.linspace(a0,a1,4*n+1);d=np.tile([pro,pro,creux,creux],n);d=np.r_[d,pro];P_=[];No=[]
    for i in range(4*n):
        q=np.zeros((4,3));h=1-axe;q[:,h]=x[[i,i+1,i+1,i]];q[:,axe]=np.array(d)[[i,i+1,i+1,i]]*sg;q[:,2]=[z0,z0,z1,z1];no=np.cross(q[1]-q[0],q[3]-q[0]);no/=np.linalg.norm(no)
        if no[axe]*sg<0: q=q[[1,0,3,2]];no=-no
        P_.append(q[[0,1,2,0,2,3]]);No.append(np.tile(no,(6,1)))
    return np.concatenate(P_),np.concatenate(No)
def conteneur(v,c):      # flancs et fond : tole pliee neuve (l'ancienne etait froissee) ; le reste garde sa forme, repeint ; bande peinte et plaque de porte
    i=COUL.index(c);x,y,z=v.t[...,0],v.t[...,1],v.t[...,2];C=v.c;L=[];boi='boite' in v.k['m']
    if not boi:
        m=dict(PE,couleur='f7_cont_%s_col.webp'%c,relief='f7_cont_nor.webp',rugosite_metal='f7_cont_arm.webp',rugosite=.6);nom='cont_'+c;F.MA[nom]=m;pan=(C[:,2]>.17)&(C[:,2]<2.43)&(np.abs(v.n[:,2])<.5)&((np.abs(C[:,0])<2.85)&(np.abs(C[:,1])>1.17)|(C[:,0]<-2.89)&(np.abs(C[:,1])<1.08));v.met('jeter',pan,v.w,m)
        gris_=(np.ptp(v.col,axis=1)<.09)&(C[:,0]>2.8);v.met('barres',gris_,boite(v.t,.588),pt((128,131,136)));w=boite(v.t,1/2.44);w[...,1]=np.where(np.abs(v.n[:,2:])>.7,w[...,1],1-z/2.59);v.met(nom,v.libre,w,m);co=lire(v.B,v.k,'c')[v.I[pan].reshape(-1)].mean(0)
        for p,n in(cannele(-2.87,2.92,.15,2.45,1,1,1.245,1.19,20),cannele(-2.87,2.92,.15,2.45,-1,1,1.245,1.19,20),cannele(-1.1,1.1,.15,2.45,-1,0,2.985,2.93,8)): h=np.where(np.abs(n[:,1])>np.abs(n[:,0]),0,1)[0] if np.ptp(p[:,0])>3 else 1;L.append([p,n,np.tile(co,(len(p),1)),np.stack([p[:,h]/2.44,1-p[:,2]/2.59],1),nom,1])
        X=np.concatenate([l[0] for l in L]).reshape(-1,3,3);Nn=np.concatenate([l[1] for l in L]).reshape(-1,3,3)[:,0]
    for g in(-1,1):
        r_=(-1.9,1.9,-1.72,-.98);im=(0,1024,i*200,i*200+200)
        if boi: L.append(v.colle(np.abs(v.n[:,1]*g-1)<.1,np.stack([-g*x,-z],-1)*[1,1],r_,im,.01,'lettres'))
        else:      # sur les plis neufs : coupee pli par pli
            W=V7.__new__(V7);W.t=X;W.ecart=1;W.I=np.arange(3*len(X)).reshape(-1,3);W.B=np.r_[np.round(np.c_[np.repeat(Nn,3,0),np.zeros(3*len(X))]*127).astype('i1').view('u1').ravel(),np.tile(np.round(co).astype('u1'),3*len(X))].tobytes();W.k=dict(n=3*len(X),r=0,c=12*len(X));l=W.colle((X[:,:,1]*g>1.1).all(1),np.stack([-g*X[...,0],-X[...,2]],-1),r_,im,.006,'lettres');L.append(l)
    if not boi: L.append(v.colle((v.n[:,0]>.6)&(C[:,0]>2.8)&(np.ptp(y,axis=1)>.12),np.stack([y,-z],-1),(.30,.80,-2.0,-1.56),(i*256,i*256+256,800,1024),.012,'lettres'))
    return L
CONT={'tf_conteneur_%s%s'%(c,t):c for c in COUL for t in('','_b')}
VIEUX=('rp_cuve_gaz','nu_distrib','vd_citerne');ancien=F.modele      # objets de flou6 : seulement leur version lointaine
def modele(n,fn,j,B,av):
    a=j['assets'][n];P_=a['parts']
    if any(k['m'].startswith(TV) for k in P_['far']): return print(n,': deja fait')
    e=F.empreinte(B,a)
    if NOTE:      # les couleurs lointaines se lisent sur le resultat, dans une copie
        B=bytearray(B);j=json.loads(json.dumps(j));P_=j['assets'][n]['parts']
    elif av.get(n)!=e: raise ValueError('formes changees depuis')
    if n in CONT and n.endswith('_b') and av and av[n]==av.get(n[:-2]) and any(k['m'].startswith(TV) for k in j['assets'][n[:-2]]['parts']['far']): a['parts']=j['assets'][n[:-2]]['parts'];print(n,': flancs neufs, bandes (memes octets)');return 1
    if fn: ancien(n,fn,j,B,{n:e})
    for co in('near','moyen'): P_[co]=[k for k in P_[co] if k['m']!=TV+'jeter']
    j['mats'].pop(TV+'jeter',None)
    if n in CONT:      # la boite lointaine garde son image : seulement la bande peinte
        k=P_['far'][0];v=V7(B,k,j['mats'][k['m']],{});v.ecart=5;l=fn(v);v.fin();v.plaques(l);P_['far']=v.O;j['mats'].update(v.M);print(n,': flancs neufs, bandes');return e if NOTE else 1
    P_['far']=loin(B,P_['moyen'],j['mats']);j['mats'][TV+'loin']=LOIN;print(n,': de loin 1 morceau,',P_['far'][0]['i']//3,'triangles');return e if NOTE else 1
F.modele=modele;F.M.update(dict.fromkeys(VIEUX));F.M.update({n:functools.partial(conteneur,c=c) for n,c in CONT.items()})
if __name__=='__main__':
    P=F.P
    if '--empreintes' not in sys.argv:
        for f in sorted(glob.glob(ICI+'images/f7_*.webp')):
            b=open(f,'rb').read();g=P+os.path.basename(f)
            if not os.path.exists(g) or open(g,'rb').read()!=b: ecris(g,b)
    F.pose(NOTE)
    if NOTE: image_loin()
