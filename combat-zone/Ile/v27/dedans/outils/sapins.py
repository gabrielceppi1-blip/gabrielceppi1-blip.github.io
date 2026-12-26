"""sapins.py : un epicea (sapin_n1, rameaux pendants), un grand sapin (n2), un jeune sapin serre (n3). Rameaux composes avec les brindilles de Poly Haven (fir_sapling_medium, CC0)."""
import sys,math,random;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v27/dedans/outils')
from pack import *
from PIL import Image,ImageFilter
O=S+'v27/dedans/';T=O+'telecharge/fir_sapling_medium/'
src=Image.open(T+'twigs_diff_2k.png').convert('RGB');al=Image.open(T+'twigs_alpha_2k.png').convert('L');src.putalpha(al)
k=2048/600.;SP=[src.crop([int(v*k) for v in q]) for q in((112,25,258,188),(322,55,356,138),(392,22,563,222),(296,154,378,240),(185,240,384,466),(383,270,574,498))]
PIED=[(72/146,162/163),(.42,.98),(93/171,199/200),(28/82,85/86),(105/199,225/226),(90/191,227/228)]
def brindille(im,i,x,y,h,ang,lum,q):
    """i: sprite, pied en x,y (pixels), h: hauteur en pixels, ang: degres (0 = vers le haut)."""
    s=SP[i];f=h/s.height;s=s.resize((max(2,int(s.width*f)),max(2,int(s.height*f))),Image.LANCZOS)
    if q.random()<.5: s=s.transpose(Image.FLIP_LEFT_RIGHT);px=1-PIED[i][0]
    else: px=PIED[i][0]
    a=np.asarray(s).astype(float);a[...,:3]*=np.array(lum);s=Image.fromarray(np.clip(a,0,255).astype(np.uint8),'RGBA')
    R=int(math.hypot(*s.size))+4;c=Image.new('RGBA',(2*R,2*R));c.paste(s,(int(R-px*s.width),int(R-PIED[i][1]*s.height)));c=c.rotate(-ang,Image.BICUBIC,center=(R,R));im.alpha_composite(c,(int(x-R),int(y-R)))
def rameau(W,H,q,larg,pend=0.,n=15,pousse=1.):
    """Un rameau : tige du bas vers le haut, brindilles de chaque cote, longues en bas, courtes au bout ; les plus sombres dessous."""
    M=260;im=Image.new('RGBA',(W+2*M,H+2*M))
    X0=M+W/2;Y0=M+H-4;L=H-10
    for couche in(0,1,2):
        for j in range(n):
            t=(j+.35*couche)/n
            if t>.97: continue
            y=Y0-L*t*.93;x=X0+math.sin(t*5+couche)*3;e=(larg*(1-t)**.80*(.55+.45*min(1,t*6))+30)*q.choice((1.18,.98,.80,1.05,.66))
            for c in(-1,1):
                an=c*(54-22*t+q.uniform(-13,13)+pend*18);h=e*q.uniform(.86,1.1)*(1,.92,.62)[couche];i=q.choice((4,4,2,5,0)) if h>70 else q.choice((2,0,3,4))
                lu=(.52,.80,1.06)[couche]*q.uniform(.88,1.12)*(.80+.30*t*pousse);brindille(im,i,x,y,h*1.02,an,(lu*1.0,lu*1.06,lu*1.02),q)
        if couche==1:
            for j in range(12): brindille(im,1,X0+math.sin(j/12*5+1)*3,Y0-L*j/12.6,L/9,q.uniform(-6,6),(.55,.42,.34),q)
    for j in range(3): brindille(im,(4,2,0)[j],X0,Y0-L*(.80+.035*j),L*.18,(-10,12,0)[j],(1.12,1.2,1.05),q)
    return im.crop((M,M,M+W,M+H))
def fond_plein(im):
    """La couleur s'etend sous le transparent (pas de lisere), et l'alpha garde ses aiguilles fines."""
    a=np.asarray(im).astype(np.float32);A=a[...,3:]/255.;c=a[...,:3]*A;acc,ac=c.copy(),A.copy()
    for r in(2,5,12,30,70):
        f=lambda v:np.asarray(Image.fromarray(np.clip(v,0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r))).astype(np.float32)
        b,ba=f(c),np.stack([f(A[...,0]*255)]*1,-1)/255.;w=(1-np.clip(ac*4,0,1));acc+=w*b*4;ac=ac+w*ba*4
    rgb=acc/np.maximum(ac,1e-3);rgb=np.where(A>.6,a[...,:3],rgb);A2=np.clip((A**.74)*1.14,0,1);return Image.fromarray(np.concatenate([np.clip(rgb,0,255),A2*255],-1).astype(np.uint8),'RGBA')
CELL=dict(a=(0,0,480,600),b=(484,0,964,600),c=(0,604,480,1024),d=(484,604,964,1024))
def atlas(nom,graine,ton,epicea):
    q=random.Random(graine);im=Image.new('RGBA',(1024,1024))
    for c,(x0,y0,x1,y1) in CELL.items():
        w,h=x1-x0,y1-y0;r=rameau(w,h,q,(205 if c in'ab' else 215)*(.92 if epicea else 1),pend=(.7 if epicea and c in'bd' else 0),n=(11 if c in'ab' else 8));im.paste(r,(x0,y0))
    im=fond_plein(im);e=Image.open(S+'plus18n/n_ecorce_sapin.webp').convert('RGB').resize((256,1024));im.paste(e.crop((40,0,100,1024)).convert('RGBA'),(964,0))
    a=np.asarray(im).astype(np.float32);g=a[...,:3].copy();g[:,:962]=np.clip(g[:,:962]*np.array(ton),0,255);a=np.concatenate([g,a[...,3:]],-1).astype(np.uint8);im=Image.fromarray(a,'RGBA');im.save(O+'images/%s_feuilles.webp'%nom.replace('sapin_','sapin27_'),quality=84,exact=True,method=6);print(nom,'atlas',(np.asarray(im)[:,:962,3]>108).mean().round(2))
class Maille:
    def __init__(s): s.V,s.N,s.U,s.I,s.S,s.A=[],[],[],[],[],[]
    def pts(s,V,N,U,I,sw,ao):
        b=len(s.V);s.V+=[tuple(v) for v in V];s.N+=[tuple(v) for v in N];s.U+=[tuple(v) for v in U];s.S+=list(sw);s.A+=list(ao);s.I+=[(b+i,b+j,b+k_) for i,j,k_ in I]
    def tab(s): return np.array(s.V),np.array(s.N),np.array(s.U),np.array(s.I),np.array(s.S),np.array(s.A)
nz=lambda v:v/max(1e-9,np.linalg.norm(v))
def tronc(m,H,r0,nr,nc,z0=-.3,uv=None,haut=1.,plie=(0,0)):
    V,N,U,I,A=[],[],[],[],[]
    for i in range(nr+1):
        t=i/nr;z=z0+(H*haut-z0)*t;r=r0*(1-t*.97)**.9*(1+.55*max(0,1-(z-z0)/.9)**2)
        for j in range(nc+1):
            a=j/nc*2*math.pi;V.append((math.cos(a)*r+plie[0]*t*t,math.sin(a)*r+plie[1]*t*t,z));N.append((math.cos(a),math.sin(a),.05));U.append((j/nc*2 if uv is None else uv[0]+(uv[1]-uv[0])*j/nc,z/1.25 if uv is None else t*1.));A.append(.92-.42*min(1,max(0,(z-1.0)/2.)))
    for i in range(nr):
        for j in range(nc): b=i*(nc+1)+j;I+=[(b,b+1,b+nc+2),(b,b+nc+2,b+nc+1)]
    m.pts(V,N,U,I,[.02+.05*(v[2]/H) for v in V],A)
def carte(m,P,larg,cell,nor,ao0,ao1,sw0,sw1,pli=.18,u01=(0.,1.),cote=None,plat=False):
    """Une bande qui suit la courbe P (points), pliee en V autour de sa tige. larg: largeur pleine. nor(p): normale de la lumiere."""
    x0,y0,x1,y1=[v/1024 for v in CELL[cell]];n=len(P);V,N,U,I,Sw,A=[],[],[],[],[],[];ref=cote
    for i,p in enumerate(P):
        d=nz(P[min(n-1,i+1)]-P[max(0,i-1)]);c=nz(np.cross(d,ref));h=np.cross(c,d);t=i/(n-1);W=(-1,1) if plat else(-1,0,1)
        for u in W:
            v=p+c*u*larg/2-h*abs(u)*larg*pli;V.append(v);N.append(nor(v));U.append((x0+(x1-x0)*(u+1)/2,y1-(y1-y0)*(u01[0]+(u01[1]-u01[0])*t)));Sw.append(sw0+(sw1-sw0)*t);A.append((ao0+(ao1-ao0)*t)*(1 if u else .9))
    k=len(W)
    for i in range(n-1):
        for u in range(k-1): b=i*k+u;I+=[(b,b+1,b+k+1),(b,b+k+1,b+k)]
    m.pts(V,N,U,I,Sw,A)
def tige(m,P,r0,r1,ao=.74,uv=None,cotes=3):
    V,N,U,I,Sw=[],[],[],[],[];n=len(P)
    for i,p in enumerate(P):
        d=nz(P[min(n-1,i+1)]-P[max(0,i-1)]);c=nz(np.cross(d,(0,0,1)));h=np.cross(c,d);t=i/(n-1);r=r0+(r1-r0)*t
        for j in range(cotes+1): a=j/cotes*2*math.pi+.5;e=c*math.cos(a)+h*math.sin(a);V.append(p+e*r);N.append(e);U.append((j/cotes*.5,t*np.linalg.norm(P[-1]-P[0])) if uv is None else (uv[0]+(uv[1]-uv[0])*j/cotes,t));Sw.append(.05+.40*t)
    for i in range(n-1):
        for j in range(cotes): b=i*(cotes+1)+j;I+=[(b,b+1,b+cotes+2),(b,b+cotes+2,b+cotes+1)]
    m.pts(V,N,U,I,Sw,[ao]*len(V))
F=dict(  # hauteur, bas du feuillage, rayon en bas, rang, branches par rang, pente (bas, haut), pendant
 sapin_n1=dict(H=15.0,bas=1.05,R=2.75,rt=.20,rangs=27,nb=6,p0=-.30,p1=.55,rel=.30,epicea=1,g=11,ton=(.86,.98,.84)),
 sapin_n2=dict(H=18.1,bas=1.75,R=2.62,rt=.23,rangs=30,nb=6,p0=-.12,p1=.75,rel=.10,epicea=0,g=23,ton=(.80,.99,.92)),
 sapin_n3=dict(H=10.4,bas=.75,R=2.30,rt=.15,rangs=20,nb=6,p0=.05,p1=.85,rel=.12,epicea=0,g=37,ton=(.92,1.06,.84)))
def arbre(nom,f):
    q=random.Random(f['g']);H,R=f['H'],f['R'];B,L_,M=Maille(),Maille(),Maille();plie=(q.uniform(-.12,.12),q.uniform(-.12,.12));tronc(B,H,f['rt'],7,9,haut=.985,plie=plie);tronc(M,H,f['rt'],2,5,uv=(.957,.985),haut=.96,plie=plie)
    axe=lambda z:np.array([plie[0]*(z/H)**2,plie[1]*(z/H)**2,z]);a0=q.uniform(0,6.28)
    for i in range(f['rangs']):
        t=i/(f['rangs']-1);z=f['bas']+(H*.965-f['bas'])*(t**.90);prof=(1-t)**.80;l0=R*(prof*.97+.035)*(.80+.20*min(1,i/2));nb=f['nb'] if t<.72 else 5 if t<.90 else 4;a0+=2.399*.5
        for j in range(nb):
            a=a0+j/nb*2*math.pi+q.uniform(-.24,.24);l=l0*q.uniform(.80,1.14);zz=z+(j/nb-.5)*(H-f['bas'])/f['rangs']*1.05+q.uniform(-.16,.16)*(1-.8*t);pt=f['p0']+(f['p1']-f['p0'])*t**1.2+q.uniform(-.07,.07);d=np.array([math.cos(a),math.sin(a),0.]);base=axe(zz)
            # la branche : descend puis releve son bout (epicea), ou monte doucement (sapin)
            def pos(u): return base+d*l*u*(1-.06*u)+np.array([0,0,l*(pt*u+(f['rel']-(.18 if f['epicea'] else .16))*u*u+(.16 if f['epicea'] else .10)*u**3)])
            cen=axe(zz-.35*l);nor=lambda v:nz(nz(v-cen)*.75+np.array([0,0,.80]));P=[pos(u) for u in np.linspace(0,1,5)]
            cote=np.cross(d,(0,0,1.));up=np.array([0,0,1.]);ail=(.30,1.0)
            if l>.55: tige(B,[pos(0),pos(.35),pos(.8)],.030*(l/R)**.6+.006,.006)
            # la carte du bout, dans l'axe
            lb=min(1.0,l*.60);u0=1-lb/l;Pb=[pos(u) for u in np.linspace(max(0,u0),1.04,4)];carte(L_,Pb,lb*.86,'ab'[(i+j)%2],nor,.78,1.,.38,.55,.10,cote=up)
            # rameaux de chaque cote, plus longs au milieu
            nk=5 if l>1.9 else 4 if l>1.35 else 3 if l>.8 else 1 if l>.4 else 0
            for r_ in range(nk):
                u=.12+.68*(r_+q.uniform(.15,.75))/nk if nk>1 else .34
                for c in(-1,1):
                    p=pos(u);dd=nz(d*q.uniform(.72,.95)+cote*c*q.uniform(.72,1.0)+up*(pt*.5+(-.30 if f['epicea'] else .04)+q.uniform(-.10,.10)));lg=min(.98,l*(.60-.26*u)+.10)*q.uniform(.80,1.16);tb=-.20 if f['epicea'] else -.04
                    Q=[p+dd*lg*s+up*(lg*tb*s*s*1.3) for s in np.linspace(0,1,3)];carte(L_,Q,lg*.80,'abcd'[(i*3+j+r_*2+(c>0))%4],nor,.52+.22*u,.98,.22+.2*u,.52,.12,cote=nz(up+cote*c*(.18 if f['epicea'] else q.uniform(-.55,.65))+d*(q.uniform(-.22,.22) if f['epicea'] else q.uniform(-.55,.55))),plat=True)
            # sous la branche : rameau qui pend (epicea) ou deuxieme etage (sapin), donne du volume
            if l>.8:
                for u,h_ in((.42,.55),(.74,.42)) if l>1.35 else((.6,.45),):
                    p=pos(u)
                    if f['epicea']: dd=nz(d*.45-up*.95);Q=[p+dd*h_*s*1.0 for s in(0,.5,1)];carte(L_,Q,h_*1.0,'d',nor,.62,.85,.35,.6,.10,cote=nz(d+up*.4+cote*q.uniform(-.5,.5)),plat=True)
                    else: dd=nz(d*.8-up*.55+cote*q.uniform(-.5,.5));Q=[p-up*.02+dd*h_*1.7*s for s in(0,.5,1)];carte(L_,Q,h_*1.5,'c',nor,.52,.84,.35,.5,.14,cote=nz(up*.6+d*.6+cote*q.uniform(-.4,.4)),plat=True)
            # niveau moyen : une large carte par branche, une sur deux rangs
            if j<(5 if t<.6 else 4 if t<.85 else 3):
                e_=f['epicea'];carte(M,[pos(.02),pos(.55),pos(1.06)],l*1.0+.26,'ab'[j%2],nor,.50,.98,.30,.62,.20 if e_ else .10,cote=nz(up+cote*q.uniform(-.35,.35)),plat=True)
                if l>.75 and (i+j)%2: p=pos(.5);dd=nz(d*(.5 if e_ else .8)-up*.8);h_=.75 if l>1.3 else .5;carte(M,[p+dd*h_*s for s in(0,1.)],h_*1.5,'c',nor,.55,.85,.35,.55,0.,cote=nz(d+up*.5),plat=True)
    # la fleche
    for m,n in((L_,3),(M,2)):
        for j in range(n): a=j*math.pi/n;carte(m,[axe(H*.93),axe(H*.97)+0*up,axe(H)+np.array([0,0,.12])],.42,'c',lambda v:nz(np.array([v[0],v[1],.5])),.9,1.,.5,.6,0.,cote=np.array([math.cos(a),math.sin(a),0.]))
    return B,L_,M
if __name__=='__main__':
    d=json.load(open(S+'v17/donnees/plus_nature_a.json'));BB=np.fromfile(S+'v17/donnees/plus_nature_a.bin',np.uint8);K=Paquet()
    for n,f in F.items():
        '-geo' in sys.argv or atlas(n,f['g'],f['ton'],f['epicea']);b,l,m=arbre(n,f);A=d['assets'][n];c=dict(A['col']);c['p']=K.met(BB[c['p']:c['p']+c['n']*36]);h=f['H']+.15
        lo=A['parts']['loin'][0];V,N,U,I,s_,a_=lit(lo,BB);hh=h+.3;V[:,0]=np.sign(V[:,0])*hh/4;V[:,2]=np.where(V[:,2]>1,h,-.3)
        P=dict(near=[K.part('Bois n_'+n,*b.tab()),K.part('Feuilles n_'+n,*l.tab())],far=[K.part('Feuilles n_'+n,*m.tab())],loin=[K.part('Loin n_'+n,V,N,U,I,s_,a_)])
        K.a[n]=dict(parts=P,col=c,lamps=[]);K.m.update({k_:{**v,'couleur':v['couleur'].replace('sapin_n','sapin27_n')} for k_,v in d['mats'].items() if k_.endswith(n)});print(n,{k_:sum(p['i']//3 for p in v) for k_,v in P.items()},[round(v,2) for v in P['near'][1]['mn']+P['near'][1]['sz']])
    json.dump(dict(assets=K.a,mats=K.m),open(O+'modeles/sapins27.json','w'),separators=(',',':'));open(O+'modeles/sapins27.bin','wb').write(K.o);print(len(K.o)//1000,'ko')
