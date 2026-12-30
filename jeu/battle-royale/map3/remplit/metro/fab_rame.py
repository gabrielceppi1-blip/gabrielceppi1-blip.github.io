"""fab_rame.py : « Old Metrowagon » (Yni Viar, CC BY) -> rame.npz (n0 pres, n1 milieu, n2 loin : [n,3,8]), rame_fen.json (vitres), kit/pret/mt_rame*_col.webp. Repere : u le long des rails, cabine vers +u, quai vers +v, rails z=0.
flock calcul.lock blender/env/bin/python fab_rame.py"""
import sys,os,json,math,glob,numpy as np;I=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,I)
import bpy,lit_gltf as G;from ana_v import iles;from PIL import Image,ImageDraw,ImageFont,ImageFilter
SK=I+'essai/sk/vieux';E_=.66;Y0,X0,Z0=2.94,.025,-2.53;j,O=G.lit(SK);PZ=dict(train=(0,0,1024),Doors=(1024,0,512),PassengerFloor=(1536,0,512),door=(1024,512,256),**{'Seat.001':(1280,512,256),'Seat':(1536,512,256),'Wheel':(1792,512,256),'Bogey':(1024,768,256)});UNI=(1280,768,256)
def place(T):
    T=T.copy();x,y=T[...,0].copy(),T[...,1].copy();T[...,0]=(y-Y0)*E_;T[...,1]=-(x-X0)*E_;T[...,2]=(T[...,2]-Z0)*E_+.12;x,y=T[...,3].copy(),T[...,4].copy();T[...,3]=y;T[...,4]=-x;return T
def uv(T,c):
    x,y,s=PZ[c];u=T[...,6:8];a,b=u.reshape(-1,2).min(0),u.reshape(-1,2).max(0)
    if (b-a).max()>1.02: u=(u-a)/(b-a)
    T[...,6:8]=(np.array([x,y])+np.clip(u,.004,.996)*s)/np.array([2048,1024]);return T
def uni(T,k): T[...,6:8]=[(UNI[0]+(k%4+.5)*64)/2048,(UNI[1]+(k//4+.5)*64)/1024];return T
def maigre(T,r):
    """collapse d'un morceau soude, images gardees"""
    if r>=1 or len(T)<24: return T
    q=np.round(T[...,:3].reshape(-1,3),4);V,i=np.unique(q,axis=0,return_inverse=True);i=i.reshape(-1,3);ok=(i[:,0]!=i[:,1])&(i[:,1]!=i[:,2])&(i[:,0]!=i[:,2]);T,i=T[ok],i[ok]
    m=bpy.data.meshes.new('m');m.from_pydata(V.tolist(),[],i.tolist());L=m.uv_layers.new();n={tuple(sorted(p.vertices)):0 for p in m.polygons};L.data.foreach_set('uv',T[...,6:8].reshape(-1));o=bpy.data.objects.new('m',m);bpy.context.collection.objects.link(o);d=o.modifiers.new('d','DECIMATE');d.ratio=r
    e=o.evaluated_get(bpy.context.evaluated_depsgraph_get());w=e.to_mesh();w.calc_loop_triangles();P=np.array([v.co for v in w.vertices]);R=[]
    for t in w.loop_triangles:
        A=np.zeros((3,8));A[:,:3]=P[list(t.vertices)];A[:,6:8]=[w.uv_layers.active.data[l].uv for l in t.loops];N=np.cross(A[1,:3]-A[0,:3],A[2,:3]-A[0,:3]);A[:,3:6]=N/(np.linalg.norm(N)+1e-12);R.append(A)
    e.to_mesh_clear();bpy.data.objects.remove(o);R=np.array(R)
    # normales adoucies entre faces proches (moins de 40 degres)
    k=np.unique(np.round(R[...,:3].reshape(-1,3),4),axis=0,return_inverse=True)[1].ravel();n=R[...,3:6].reshape(-1,3).copy();o_=np.argsort(k);c=np.split(o_,np.where(np.diff(k[o_]))[0]+1)
    for g in c: d=n[g]@n[g].T>.766;s=d.astype(float)@n[g];R[...,3:6].reshape(-1,3)[g]=s/(np.linalg.norm(s,axis=1)[:,None]+1e-9)
    return R
def boite(x0,x1,y0,y1,z0,z1,k,f='xXyYzZ'):
    C=dict(x=((x0,y1,z0),(x0,y0,z0),(x0,y0,z1),(x0,y1,z1),(-1,0,0)),X=((x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1),(1,0,0)),y=((x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1),(0,-1,0)),Y=((x1,y1,z0),(x0,y1,z0),(x0,y1,z1),(x1,y1,z1),(0,1,0)),z=((x0,y1,z0),(x1,y1,z0),(x1,y0,z0),(x0,y0,z0),(0,0,-1)),Z=((x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1),(0,0,1)))
    return uni(np.array([[[*C[c][a],*C[c][4],0,0] for a in t] for c in f for t in((0,1,2),(0,2,3))],float),k)
def tube(p,q,r,k,n=6):
    p,q=np.array(p,float),np.array(q,float);d=(q-p)/np.linalg.norm(q-p);a=np.cross(d,[0,0,1.] if abs(d[2])<.9 else [1.,0,0]);a/=np.linalg.norm(a);b=np.cross(d,a);A=[]
    for i in range(n):
        g=[math.cos(2*math.pi*(i+e)/n)*a+math.sin(2*math.pi*(i+e)/n)*b for e in(0,1)];Q=[(p+g[0]*r,g[0]),(p+g[1]*r,g[1]),(q+g[1]*r,g[1]),(q+g[0]*r,g[0])];A+=[[[*Q[c][0],*Q[c][1],0,0] for c in t] for t in((0,1,2),(0,2,3))]
    return uni(np.array(A),k)
D={}
for _,m,t in O: D.setdefault(m,[]).append(place(t))
D={m:np.concatenate(t) for m,t in D.items()};S=lambda pre:np.concatenate([t for m,t in D.items() if m.startswith(pre)])
def pieces(T): k=iles(T);return [T[k==i] for i in range(k.max()+1)]
PORTES=[]
def portes(ouvre,r):
    """ouvre(centre,cote) -> part d'ouverture ; les battants coulissent entre les deux peaux"""
    R=[]
    for p in pieces(uv(D['Doors'].copy(),'Doors')):
        q=p[...,:3].reshape(-1,3);a,b=q.min(0),q.max(0);c=(a+b)/2
        if b[0]-a[0]>.3 and abs(c[1])>1.:
            s=1 if c[1]>0 else -1;m=min(CE,key=lambda e:abs(e-c[0]))
            if abs(m-c[0])<.6: f=ouvre(CE.index(m),s);p=p.copy();p[...,0]+=(1 if c[0]>m else -1)*.55*f;p[...,1]-=s*(.028 if f else 0);PORTES.append((CE.index(m),s,round(float(a[0]),2),round(float(b[0]),2),f))
        R.append(maigre(p,r))
    return np.concatenate(R)
q=[(p[...,0].min()+p[...,0].max())/2 for p in pieces(D['Doors']) if p[...,1].min()>1.];q=sorted(q);CE=[(a+b)/2 for a,b in zip(q[::2],q[1::2])][:4];print('centres des portes',np.round(CE,2))
def train(r):
    T=uv(D['train'].copy(),'train');return T if r>=1 else maigre(T,r)
def reste(lv):
    R=[uv(D['Seat'].copy(),'Seat'),uv(D['Seat.001'].copy(),'Seat.001'),uv(D['door'].copy(),'door')]
    if lv: R=[maigre(np.concatenate(R),.35)]
    # essieux, bogies, attelages
    for p in pieces(uv(D['Wheel'].copy(),'Wheel')): R.append(maigre(p,.27 if not lv else .07))
    for m in D:
        if m.startswith('Bogey'): R.append(maigre(uv(D[m].copy(),'Bogey'),.6 if not lv else .2))
    f=D['PassengerFloor'][...,:3].reshape(-1,3);a,b=f.min(0),f.max(0);n=8;X=np.linspace(a[0],b[0],n+1);x,y,s=PZ['PassengerFloor']
    for i in range(n):
        for v0,v1 in((a[1],0),(0,b[1])):
            P=[(X[i],v0),(X[i+1],v0),(X[i+1],v1),(X[i],v1)];U=[(.02,.02),(.98,.02),(.98,.62),(.02,.62)] if i%2 else [(.98,.98),(.02,.98),(.02,.38),(.98,.38)];R.append(np.array([[[*P[c],b[2],0,0,1,(x+U[c][0]*s)/2048,(y+U[c][1]*s)/1024] for c in t] for t in((0,1,2),(0,2,3))]))
    if lv: return np.concatenate(R)
    for m,t in D.items():
        if m.startswith('Hold'):
            for p in pieces(t):
                w=p[...,:3].reshape(-1,3);lo,hi=w.min(0),w.max(0);d=hi-lo;c=(lo+hi)/2;e=int(d.argmax())
                if d[e]>.4 and np.sort(d)[1]<.2: P,Q=c.copy(),c.copy();P[e],Q[e]=lo[e],hi[e];R.append(tube(P,Q,.018,0))
                elif np.sort(d)[1]>.1: R.append(maigre(uni(p.copy(),0),.12))
        if m.startswith('Lamp'): R.append(maigre(uni(t.copy(),2 if '001' in m else 1),.18))
        if m.startswith('Material.') or m=='Material': c=t[...,:3].reshape(-1,3);lo,hi=c.min(0),c.max(0);R+=[boite(lo[0],hi[0],lo[1],hi[1],hi[2]-.05,hi[2],0,'xXyYz'),boite(lo[0]+.03,hi[0]-.03,lo[1]+.03,hi[1]-.03,lo[2]+.03,hi[2]-.05,1,'xXyYz')]
    return np.concatenate(R)
# a : toutes les portes du quai ouvertes, une cote voie ; b : une porte du quai bloquee a moitie
OA=lambda k,s:1. if s>0 else (1. if k==1 else 0.);OB=lambda k,s:({2:.25}.get(k,1.) if s>0 else (1. if k==2 else 0.))
Z={}
for v,o in(('a',OA),('b',OB)): PORTES=[];Z['n0'+v]=np.concatenate([train(1.),portes(o,.42),reste(0)]);json.dump(PORTES,open(I+'rame_portes_%s.json'%v,'w'));Z['n1'+v]=np.concatenate([train(.26),portes(o,.08),reste(1)])
T=train(.05);T=T if T[...,2].min()<.9 else T;Z['n2']=np.concatenate([T,boite(-7.2,7.2,-.8,.8,.25,.85,3,'xXyY')])
print({k:len(t) for k,t in Z.items()});b=Z['n0a'][...,:3].reshape(-1,3);print('taille',b.min(0).round(2),b.max(0).round(2));np.savez_compressed(I+'rame.npz',**{k:t.astype('f4') for k,t in Z.items()})
# fenetres : trous du flanc vus de cote (grille de 2 cm)
T=np.concatenate([D['train'],D['Doors']])[...,:3];F=[]
for s in(1,-1):
    im=Image.new('1',(800,130));d=ImageDraw.Draw(im);w=(T[...,1]*s).min(1)>1.12;[d.polygon([((x+8)*50,(z-1.0)*50) for x,_,z in t],fill=1) for t in T[w]];from scipy import ndimage as nd
    L,n=nd.label(~np.asarray(im)[8:118]);
    for a,b in nd.find_objects(L): x0,x1,z0,z1=b.start/50-8,b.stop/50-8,(a.start+8)/50+1.,(a.stop+8)/50+1.;(.15<x1-x0<1.7 and .15<z1-z0<1.6) and F.append((s,round(x0,2),round(x1,2),round(z0,2),round(z1,2)))
json.dump(F,open(I+'rame_fen.json','w'));print(len(F),'fenetres',F[:9])
# images
tx=lambda n,s:np.asarray(Image.open(SK+'/textures/'+n+'_baseColor.png').convert('RGB').resize((s,s),Image.LANCZOS),float)/255
rng=np.random.default_rng(4)
def bruit(t,f):
    o=np.zeros((t,t));k=1.
    for i in range(5): o+=np.asarray(Image.fromarray(rng.random((f*2**i,)*2).astype('f4')).resize((t,t),Image.BICUBIC))*k;k*=.6
    return (o-o.min())/np.ptp(o)
gr=np.asarray(Image.open(glob.glob(I+'../../final/etat/pret/vt_ru_graf_col.webp')[0]).convert('RGB').transpose(Image.FLIP_TOP_BOTTOM),float)/255
def tag(z,c):
    """un bout de mur tague -> (masque, couleur)"""
    r=gr[z[1]:z[3],z[0]:z[2]];f=np.asarray(Image.fromarray((r*255).astype('u1')).filter(ImageFilter.MedianFilter(41)),float)/255;m=np.clip((abs(r-f).max(2)-.12)/.18,0,1);return m,np.ones(r.shape)*np.array(c)
def pose(A,m,c,x,y,w,h,tour):
    M=Image.fromarray((m*255).astype('u1')).rotate(tour,expand=True).resize((w,h),Image.LANCZOS);k=np.asarray(M,float)[...,None]/255*.9;C=np.array(c[0,0]);A[y:y+h,x:x+w]=A[y:y+h,x:x+w]*(1-k)+C*k
def atlas(v):
    W=np.full((1024,2048,3),.2);t=tx('train',1024);R,G_,B=t[...,0],t[...,1],t[...,2];ver=((G_>R*1.05)&(G_>B*1.1))[...,None];bois=((R>G_*1.6)&(R>.08))[...,None];ro=tx('Bogey.006',1024);n=bruit(1024,7)[...,None];n2=bruit(1024,30)[...,None]
    t=np.where(ver,np.clip(t*[1.7,1.8,1.6]+.035,0,1),t);t=np.where(bois,np.clip(t*.83+(t@np.array([.3,.59,.11]))[...,None]*np.array([1.24,1.08,.86])+.05,0,1),t)
    k=np.zeros((1024,1024,1))                                                      # bas des flancs : rouille et boue ; colonnes 278-384 et 396-500, le haut est au milieu (390)
    X=np.abs(np.arange(1024)-390)/112.;k[256:,:]=np.where((np.arange(1024)>274)&(np.arange(1024)<504),np.clip(X-.45,0,1)*1.1,0)[None,:,None]
    cr=(np.abs(X-.56)<.025)&(np.arange(1024)>274)&(np.arange(1024)<504);t[256:][:,cr]=np.where(ver[256:][:,cr],np.array([.78,.72,.56])*(.8+.3*n2[256:][:,cr]),t[256:][:,cr])   # filet creme
    s=np.clip((n+k*.55-(.62 if v=='a' else .55))/.1,0,1)*ver;t=t*(1-s)+(np.array([.36,.19,.10])*(.55+.9*n2)+ro*.12)*s;t*=1-.35*ver*np.clip(k*n2*1.6,0,1);t*=.86+.22*n2
    F=glob.glob(I+'../../batir/polices/Bebas*.ttf')[0]
    if v=='a': L=[((440,415,860,560),(.86,.86,.82),318,520,56,150),((560,430,950,555),(.75,.12,.10),398,330,56,140)]
    else: L=[((130,880,440,1000),(.35,.75,.9),312,330,60,170),((650,730,900,860),(.92,.9,.84),400,690,58,150)]
    for z,c,x,y,w,h in L: m,C=tag(z,c);M=m if True else m;pose(t,M,C,x,y,w,h,-90 if x<390 else 90)
    for x,g in((292,-90),(470,90)):
        e=Image.new('L',(90,30));ImageDraw.Draw(e).text((45,15),'A 1027' if v=='a' else 'B 0318',255,ImageFont.truetype(F,30),anchor='mm');e=np.asarray(e.rotate(g,expand=True),float)[...,None]/255
        for y in(560,): h,w=e.shape[:2];z=slice(y,y+h),slice(x-w//2,x-w//2+w);t[z]=t[z]*(1-e)+np.array([.86,.8,.62])*e
    d=tx('Doors',512);l=d@np.array([.3,.59,.11]);o=((d[...,0]>.55)&(d[...,0]>d[...,2]*1.5))[...,None];d=np.where(o,(l**.8)[...,None]*np.array([.80,.70,.52]),d);g=((d[...,1]>d[...,0]*1.05)&(d[...,1]>d[...,2]*1.1))[...,None];n5=bruit(512,9)[...,None];s=np.clip((n5-.63)/.1,0,1)*(g|o);d=np.where(g,d*[1.7,1.8,1.6]+.035,d);d=d*(1-s)+np.array([.33,.18,.1])*(.6+.8*bruit(512,40)[...,None])*s
    for c,im in((('train'),t),('Doors',d),('PassengerFloor',tx('PassengerFloor',512)*1.5),('door',tx('door',256)*1.9+.03),('Seat.001',tx('Seat.001',256)*2.4+.03),('Seat',tx('Seat',256)*1.35),('Wheel',tx('Wheel',256)*.8),('Bogey',tx('Bogey.006',256)*.7)): x,y,s=PZ[c];W[y:y+s,x:x+s]=im
    for k_,c in enumerate([(.62,.61,.57),(1.,.93,.75),(.6,.03,.02),(.07,.07,.07)]): x,y=UNI[0]+k_%4*64,UNI[1]+k_//4*64;W[y:y+64,x:x+64]=c
    n='mt_rame%s_col.webp'%('' if v=='a' else '_b');Image.fromarray((np.clip(W,0,1)*255).astype('u1')).save(I+'kit/pret/'+n,quality=84,method=5);print(n,os.path.getsize(I+'kit/pret/'+n)//1000,'ko')
atlas('a');atlas('b')
