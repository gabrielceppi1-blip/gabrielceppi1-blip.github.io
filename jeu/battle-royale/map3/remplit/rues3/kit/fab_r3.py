"""fab_r3.py : les grands panneaux ou l'on monte -> pret/r3_kit.*, r3_pubs_col.webp, dims_r3.json. Repere : affiche vers -y, long de x, sol z=0 (pieds et escalier descendent plus bas : le terrain les couvre)."""
import sys,os,json,math,glob
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';K=os.path.dirname(os.path.abspath(__file__))+'/';ET=E+'final/etat/pret/';sys.path[:0]=[E+'quetes/donnees']
import bat_qt as QT
from bat_qt import *
from PIL import Image,ImageDraw,ImageFont
ACI,NOI,VER,GRI=FA.T_ACIER,FA.T_NOIR,FA.T_VERT,FA.T_GRIS
BT=QT._m('r3_bet',ARM('tf_beton'),3.);PU='ind_r3_pubs';MATL[PU]=dict(couleur='r3_pubs_col.webp',rugosite=.75,metal=0.,verre=False);COTE[PU]=1.
# (planche, colonne, ligne, haut, bas de l'image gardee sans texte, marque, phrase, fond, encre)
PUB=[('a',0,1,.02,.62,'VELTORN','LIGNES AÉRIENNES',(150,52,44),(244,234,214)),('a',3,1,.03,.60,'BRUMAL',"L'AIR DES CIMES",(24,66,120),(246,242,230)),('a',2,1,.05,.65,'OSTREVAL','LES GROTTES BLEUES',(236,226,200),(34,64,128)),('a',1,1,.12,.66,'KOLMARN','CHANTIERS NAVALS',(22,58,62),(240,232,210)),
 ('a',0,2,.06,.72,'BRUMAL','PARC DE MONTAGNE',(196,120,62),(44,30,40)),('a',3,2,.05,.55,'OSTREVAL','PLAGE ET BASSINS',(232,214,178),(140,40,36)),('a',1,2,.03,.64,'VELTORN','GARDONS NOS FORÊTS',(222,196,120),(38,66,34)),('b',2,1,.04,.62,'KOLMARN','PÊCHE EN HAUTE MER',(58,74,76),(238,232,214))]
def pubs():
    f=glob.glob(E+'batir/polices/Bebas*.ttf')[0];M=Image.new('RGB',(2048,2048));A={k:Image.open(ET+'ca_affiches_%s_col.webp'%k).convert('RGB') for k in 'ab'};rg=np.random.default_rng(5)
    for i,(p,c,l,h,b_,ma,ph,fo,en) in enumerate(PUB):
        o=Image.new('RGB',(1024,512),fo);d=ImageDraw.Draw(o);a=A[p].crop((c*512+14,int((l+h)*768),c*512+498,int((l+b_)*768)));w=470;q=max(w/a.width,512/a.height);a=a.resize((round(a.width*q)+1,round(a.height*q)+1),Image.LANCZOS);a=a.crop(((a.width-w)//2,(a.height-512)//2,(a.width-w)//2+w,(a.height-512)//2+512))
        g=i%2;o.paste(a,(554,0) if g==0 else (0,0));x0=(0,470)[g];d.rectangle(((548,0,556,512) if g==0 else (468,0,476,512)),fill=en);t=230
        while d.textlength(ma,ImageFont.truetype(f,t))>480: t-=4
        d.text((x0+277,215),ma,en,ImageFont.truetype(f,t),anchor='mm');t=90
        while d.textlength(ph,ImageFont.truetype(f,t))>450: t-=2
        d.text((x0+277,352),ph,en,ImageFont.truetype(f,t),anchor='mm');d.rectangle((x0+60,290,x0+494,296),fill=en);M.paste(o,(i%2*1024,i//2*512))
    m=np.asarray(M,float);n=np.asarray(Image.fromarray(rg.random((64,64)).astype('f4')).resize((2048,2048),Image.BICUBIC));s=np.asarray(Image.fromarray(rg.random((8,400)).astype('f4')).resize((2048,2048),Image.BICUBIC))      # soleil, coulures, joints des lais
    m=m*(.90+.10*n[...,None])*(1-.16*np.clip(s-.6,0,1)[...,None])+10;m[:,::256]*=.86;Image.fromarray(m.clip(0,255).astype('u1')).save(K+'pret/r3_pubs_col.webp',quality=86)
def affiche(B,i,x0,x1,z0,z1,y,s):
    """s=-1 : face vers -y ; +1 : vers +y"""
    r=R((0,y,0),(-s,0,0),Z3_);a,b_=sorted((-s*x0,-s*x1));u0,v0=i%2/2+.002,i//2/4+.002;u1,v1=u0+.496,v0+.246;n=1 if B.loin else 4
    for k in range(n): a0,a1=a+(b_-a)*k/n,a+(b_-a)*(k+1)/n;p,q=u0+(u1-u0)*k/n,u0+(u1-u0)*(k+1)/n;B.face(r,[(a0,z0,0),(a1,z0,0),(a1,z1,0),(a0,z1,0)],PU,0,uv=np.array([(p,v1),(q,v1),(q,v0),(p,v0)]))
def garde(B,p,q,z):
    """garde-corps droit de p a q, 1,05 m, solide mince"""
    (x0,y0),(x1,y1)=p,q;L=math.dist(p,q);x=lambda a,b_:(min(a,b_)-.025,max(a,b_)+.025);B.bloc(SOL,*x(x0,x1),*x(y0,y1),z,z+1.08)
    if B.loin: return
    for h in((.55,1.05) if B.pres else (1.05,)): B.tube([(x0,y0,z+h),(x1,y1,z+h)],.026,PE,6 if B.pres else 4,VER)
    if B.pres:
        k=max(1,round(L/1.3))
        for i in range(k+1): a=x0+(x1-x0)*i/k;c=y0+(y1-y0)*i/k;bo(B,a-.022,a+.022,c-.022,c+.022,z,z+1.05,PE,VER,False,'xXyY')
        bo(B,*x(x0,x1),*x(y0,y1),z,z+.1,PE,VER,False,'xXyYZ')
def escalier(B,xh,y0,y1,zh,n,tr,bas=4,sens=1):
    """monte vers -x (sens 1) jusqu'au palier (xh, zh) ; 'bas' marches de plus sous le sol"""
    r=zh/n;X=lambda k:(xh+(n-k-1)*tr*sens,xh+(n-k)*tr*sens)
    for k in range(1-bas,n):
        a,b_=sorted(X(k));z=k*r;B.bloc(SOL,a,b_+.01,y0,y1,z-.2,z)
        if not B.loin: bo(B,a-.015,b_+.015,y0+.03,y1-.03,z-.045,z,PE,ACI,False,'xXyYzZ' if B.pres else 'xXZ')
    p0,p1=(xh+(n-1+bas)*tr*sens,-bas*r),(xh,zh-r*.2)
    for y in(y0,y1):
        B.barre((p0[0],y,p0[1]),(p1[0],y,p1[1]),Z3_,.05,.24,PE,VER)
        if not B.loin: [B.tube([(p0[0],y,p0[1]+h),(p1[0],y,p1[1]+h)],.026,PE,6 if B.pres else 4,VER) for h in((.6,1.1) if B.pres else (1.1,))]
        for k in range(1,n,4):
            m=min(k+3,n-1);a=sorted((X(k)[1] if sens>0 else X(k)[0],X(m)[0] if sens>0 else X(m)[1]));B.bloc(SOL,*a,y-.025,y+.025,k*r-.2,m*r+.75)
            if B.pres: q=X(k)[0]+.5*tr;bo(B,q-.022,q+.022,y-.022,y+.022,k*r-.1,k*r+1.08,PE,VER,False,'xXyY')
def cadre(B,x0,x1,z0,z1,e,m=.14):
    bo(B,x0,x1,-e,e,z0,z1,PE,GRI,True)
    for a,b_,c,d in((x0-m,x1+m,z1,z1+m),(x0-m,x1+m,z0-m,z0),(x0-m,x0,z0,z1),(x1,x1+m,z0,z1)): bo(B,a,b_,-e-.05,e+.05,c,d,PE,NOI,True)
def grand(i,j=None):
    """8 x 4 m sur deux mats, passerelle a 5,2 m ; j = seconde affiche au dos (passerelle des deux cotes)"""
    def f(B):
        Z,H,zb=5.2,1.45,5.55;ys=.34 if j is None else 1.62;yf=ys+1.12;g=-4.25;W=-5.5
        cadre(B,-4,4,zb,zb+4,.14);affiche(B,i,-4,4,zb,zb+4,-.145,-1);j is not None and affiche(B,j,-4,4,zb,zb+4,.145,1)
        for x in(-2.5,2.5):
            bo(B,x-.17,x+.17,-.13,.13,-1.2,zb,PE,VER,True);bo(B,x-.6,x+.6,-.6,.6,-1.2,.22,BT,0,True)
            if j is None and not B.loin: bo(B,x-.1,x+.1,.14,.26,zb,zb+4,PE,VER,False)
            if B.pres:
                bo(B,x-.32,x+.32,-.3,.3,.22,.26,PE,ACI,False)
                for s in(-1,1) if j is not None else (-1,): B.barre((x,s*.12,Z-1.1),(x,s*1.35,Z-.12),(1,0,0),.08,.08,PE,VER)
        so=lambda a,b_,c,d:bo(B,a,b_,c,d,Z-.08,Z,PE,ACI,True)
        so(W,4.3,-H,-.14);so(W,g,-.14,yf);garde(B,(W,-H),(4.3,-H),Z);garde(B,(4.3,-H),(4.3,-.16),Z);garde(B,(W,-H),(W,yf),Z);garde(B,(W,yf),(g,yf),Z)
        if j is None: garde(B,(g,.2),(g,ys),Z)
        else: so(g,4.3,.14,H);garde(B,(g+.0,H),(4.3,H),Z);garde(B,(4.3,.16),(4.3,H),Z)
        for y in(-H+.06,yf-.06): bo(B,W+.08,W+.2,y-.06,y+.06,-1.2,Z-.08,PE,VER,True)      # pieds du palier
        escalier(B,g,ys,yf,Z,29,.262)
        if B.pres:
            for s in(-1,1) if j is not None else (-1,):
                for x in(-2.7,0,2.7): B.tube([(x,s*.14,zb+4.1),(x,s*.8,zb+4.5),(x,s*1.15,zb+4.42)],.025,PE,5,NOI);bo(B,x-.2,x+.2,*sorted((s*1.05,s*1.3)),zb+4.28,zb+4.4,PE,NOI,False)
    return f
def toit(i):
    """6 x 3 m pour un toit plat : affiche vers -y, passerelle a 1,26 m derriere elle, 7 marches"""
    def f(B):
        Z=1.26;cadre(B,-3,3,.9,3.9,.1);affiche(B,i,-3,3,.9,3.9,-.105,-1)
        for x in(-2.6,0,2.6):
            bo(B,x-.07,x+.07,.1,.24,0,3.9,PE,VER,True)
            if not B.loin: B.barre((x,.2,2.9),(x,1.5,.05),(1,0,0),.07,.07,PE,VER) if x==0 and 0 else None;bo(B,x-.3,x+.3,-.35,1.55,-.12,.12,BT,0,True)
        bo(B,-3,3,.24,1.4,Z-.08,Z,PE,ACI,True);garde(B,(-3,1.4),(3,1.4),Z);garde(B,(-3,.26),(-3,1.4),Z);escalier(B,3,.28,1.4,Z,7,.262,0)
        for x in(-2.94,2.94): bo(B,x-.05,x+.05,1.3,1.4,0,Z-.08,PE,VER,True)
    return f
MOD={**{'r3_pub_a%d'%k:grand(i) for k,i in enumerate((0,1,2,4))},**{'r3_pub_b%d'%k:grand(i,j) for k,(i,j) in enumerate(((3,6),(5,0),(7,1),(2,3)))},'r3_pub_t0':toit(6),'r3_pub_t1':toit(5)}
if __name__=='__main__':
    os.makedirs(K+'pret',exist_ok=True);pubs();MT={**b.MATS,**kit31.MATS31,**kit_bf.MATB,**MATV,**FA.MATN,**MATL};P_=Paquet()
    for n,f in MOD.items(): fab(P_,n,f,6)
    [q.pop('vieux',None) for q in P_.assets.values()];P_.ecrit(K+'pret/r3_kit',MT);j=json.load(open(K+'pret/r3_kit.json'));u={p['m'] for a in j['assets'].values() for L in a['parts'].values() for p in L};j['mats']={m:v for m,v in j['mats'].items() if m in u};assert u==set(j['mats']),u-set(j['mats'])
    json.dump(j,open(K+'pret/r3_kit.json','w'),ensure_ascii=False,separators=(',',':'));json.dump({n:[a['taille'][:3],a['taille'][3:],True] for n,a in j['assets'].items()},open(K+'dims_r3.json','w'))
    print('images absentes',[f for m in j['mats'].values() for f in m.values() if isinstance(f,str) and f.endswith('.webp') and not os.path.exists(ET+f) and not os.path.exists(K+'pret/'+f)])
    for n,a in j['assets'].items(): print(n,{c:sum(p['i'] for p in a['parts'][c])//3 for c in a['parts']},'col',a['col']['n'],a['taille'])
