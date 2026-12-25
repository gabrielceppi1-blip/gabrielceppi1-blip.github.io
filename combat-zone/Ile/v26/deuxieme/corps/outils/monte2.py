"""monte2.py <skin> : monte.py with the surfaces of the three skins: scales, patched wool, rags, locks, forged metal, soft embers; and a head that can be hidden inside a mask. Recipe: "motif" on a piece or in "peau", "tete":{"cache":1}."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils')
src=open('/tmp/claude-0/s/676820219990/scratchpad/v25/corps/outils/monte.py').read()
def ch(a,b):
    global src; assert src.count(a)==1,(src.count(a),a[:70]); src=src.replace(a,b)
ch("hh=hh+(bruit(p,55.,9,3)-.5)*np.where(du==0,.0012,np.where(du==5,.0010,.0002))","hh=hh+(bruit(p,55.,9,3)-.5)*np.where(du==0,.0012,np.where(du==5,.0010,.0002));MO_={};hh=hh+relief2(q,p,z,MO_)")
ch("if q.get('image'): im=","c=couleur2(q,p,z,c,MO_,R);\n        if q.get('image'): im=")
ch("if q.get('braises'): c,ro=braises(p,c,ro,q['braises'])","ro=MO_.get('ro',lambda r:r)(ro)\n        if q.get('braises'): c,ro=braises(p,c,ro,q['braises'])")
ch("    ao=ombre(P,N);a=interp(ao,F,I,B,m)[:,0];eye=","    c,_r2=peau2(R,p,c);ao=ombre(P,N);a=interp(ao,F,I,B,m)[:,0];eye=")
ch("H=np.zeros((sz,sz));H[m]=pore;","pore=pore+_r2;H=np.zeros((sz,sz));H[m]=pore;")
ch("PCS=[dict(q) for q in R['pieces']];geo={q['nom']:piece(q['nom'],s) for q in PCS};hd=tete(s,V,R['peau'])","PCS=[dict(q) for q in R['pieces']];geo={q['nom']:piece(q['nom'],s) for q in PCS};hd=tete(s,V,R['peau']);CACHE_=R['tete'].get('cache')\n    if CACHE_: _c=J['head']+[0,.045,.012];hd['P']=_c+(hd['P']-_c)*np.array([.62,.62,.52]);V=V.copy();_h=b['W'][:,mh.OS.index('head')]>.5;V[_h]=_c+(V[_h]-_c)*np.array([.62,.62,.52])")
src=src.replace("@njit(cache=True)","@njit").replace("@njit(parallel=True,cache=True)","@njit(parallel=True)")
ch(".resize((s1,s1)))/255.",".resize((s1,s1)))/255.;ey=oeil2(ey,t.get('oeil'))")
def oeil2(e,o):
    """embers instead of the white of the eye; the pupil stays dark"""
    if not o: return e
    l=e.mean(-1,keepdims=True);sat=(e.max(-1,keepdims=True)-e.min(-1,keepdims=True));bl=np.clip((l-.45)/.35,0,1)*np.clip(1-sat*1.6,0,1);return np.array(o[0])*bl*(.55+.45*l)+(1-bl)*np.clip(l*2.6,0,1)*np.array(o[1])
exec(src.split("YE=[]\nif __name__")[0])
YE=[]
@njit(parallel=True)
def cell(P,f,s):
    """nearest and second nearest seed of a net of cells: distance 1, distance 2, number of the cell"""
    n=len(P);A=np.zeros(n);B=np.zeros(n);I=np.zeros(n)
    for q in prange(n):
        x,y,z=P[q,0]*f,P[q,1]*f,P[q,2]*f;i,j,k=int(np.floor(x)),int(np.floor(y)),int(np.floor(z));a=b=9.;c=0.
        for di in(-1,0,1):
            for dj in(-1,0,1):
                for dk in(-1,0,1):
                    u,v,w=i+di,j+dj,k+dk;d=np.sqrt((u+h3(u,v,w,s)-x)**2+(v+h3(u,v,w,s+1)-y)**2+(w+h3(u,v,w,s+2)-z)**2)
                    if d<a: b=a;a=d;c=h3(u,v,w,s+3)
                    elif d<b: b=d
        A[q]=a;B[q]=b;I[q]=c
    return A,B,I
def braises(p,c,ro,f):
    """embers under a crust: few cracks, dark on their banks, a dull red that spreads, a warm heart; never a bright yellow line"""
    m=f.get('maille',7.);q=p+(np.stack([bruit(p,18.,61+i,2) for i in range(3)],1)-.5)*.075;a,b,_=cell(q,m,65);d=np.maximum((b-a)/m,0);w=f.get('largeur',.006)*(.55+.9*bruit(p,34.,68,2));z=sm(bruit(p,5.,67,2),.40,.62)*(1-.75*np.exp(-((1.05-b)/.16)**2)*(b<1.05)-.75*(b>=1.05));l=np.exp(-(d/(w*(.35+z)))**2)*z;ha=np.exp(-(d/(w*4.2))**2)*z;fo=f.get('force',.6);suie=np.exp(-(d/(w*7.))**2)*z*.55
    c=c*(1-suie[:,None]);c=c+np.array([.55,.075,.012])*(ha*fo*.55)[:,None];co=np.array(f.get('couleur',(.98,.36,.06)));k=(l*fo)[:,None];return c*(1-k)+co*k,ro+l*.1
def relief2(q,p,z,M):
    mo=q.get('motif');o=np.zeros(len(p))
    if not mo: return o
    M['mo']=mo;t=mo['t'];zo=np.isin(z,mo.get('zones',list(range(8))));f=mo.get('f')
    if t in('ecailles','rags'):
        f=f or 62.;a,b,i=cell(p*mo.get('etire',[1,1,1]),f,31);M['ec']=(a,b,i);e=sm(b-a,.03,.42);dome=e*(.0012+.0010*(1-a/ .9).clip(0,1))*62./f
        if t=='ecailles': o=np.where(zo,dome,0);M['ro']=lambda r:np.where(zo,np.clip(.44+.30*(1-e)+.10*i,.2,1),r)
        else:
            n=bruit(p*[1,2.0,1],mo.get('g',7.5),83+mo.get('graine',0),3);n=n+.05*(bruit(p,170.,85,2)-.5);hg=p[:,1].min()*0+mo.get('hanche',.93);n=n-.5*np.exp(-(p[:,0]/.13)**2-((p[:,1]-hg)/.13)**2);n=n-.5*np.exp(-(p[:,0]/.17)**2-((p[:,1]-hg-.36)/.15)**2)*(p[:,2]>0)*mo.get('buste',0);s0=mo.get('seuil',.62);tr=sm(n,s0,s0+.012);fr=np.exp(-((n-s0)/.014)**2);M['tr'],M['fr']=tr*zo,fr*zo;o=np.where(zo,-tr*.0016+dome*tr*.8+fr*(bruit(p*[1,.2,1],520.,86,1)-.5)*.0016,0);M['ro']=lambda r:np.where(zo,r*(1-tr)+(.46+.25*(1-e))*tr,r)
    elif t=='laine':
        g=bruit(p*[1,.32,1],230.,41,2)-.5;h=bruit(p*[1,3.2,1],150.,42,2)-.5;o=np.where(zo,(g+h)*.0011,0);a,b,i=cell(p+(np.stack([bruit(p,9.,91+k,1) for k in range(3)],1)-.5)*.05,mo.get('f',5.2),51);d=(b-a)/mo.get('f',5.2);M['pi']=(d,i);pi_=(i<mo.get('part',.30));bo=np.exp(-((d-.0045)/.0022)**2)*pi_;M['bo']=bo;pt=bo*(np.sin((p[:,0]+p[:,2])*2*np.pi/.013)*np.sin(p[:,1]*2*np.pi/.013)>-.1);M['pt']=pt;o=np.where(zo,o+pi_*sm(d,0,.004)*.0010+pt*.0010,0)
    elif t=='poil': g=bruit(p*mo.get('sens',[1,.10,1]),mo.get('f',900.),43,2)-.5;g2=bruit(p*mo.get('sens',[1,.10,1]),210.,44,2)-.5;M['g']=(g,g2);o=np.where(zo,g*.0011+g2*.0018,0);M['ro']=lambda r:np.where(zo,.62-.14*g2,r)
    elif t=='forge': a,b,i=cell(p,95.,33);n=bruit(p,26.,34,3);M['fo']=(n,a);o=np.where(zo,-(1-a).clip(0,1)**2*.00055+(n-.5)*.0011,0);M['ro']=lambda r:np.where(zo,np.clip(.34+.34*n,.2,1),r)
    elif t=='bois': g=bruit(p*[1,.12,1],160.,45,3)-.5;M['g']=(g,g);o=np.where(zo,g*.0030,0)
    return o
def mix(c,k,t): return c*(1-t[:,None])+np.asarray(k,float)*t[:,None]
def couleur2(q,p,z,c,M,R):
    mo=q.get('motif')
    if not mo: return c
    t=mo['t'];zo=np.isin(z,mo.get('zones',list(range(8))));K=lambda n:np.array(R['couleurs'][n]) if isinstance(n,str) else np.array(n);o=c.copy()
    if t in('ecailles','rags'):
        a,b,i=M['ec'];e=sm(b-a,.02,.34);dos,ven=K(mo.get('dos','dos')),K(mo.get('ventre','ventre'));bande_=sm(bruit(p*[.6,2.2,.6],8.,71,2),.50,.60)*mo.get('bandes',.6);k=np.tile(dos,(len(p),1))*(.72+.56*i)[:,None];k=mix(k,K(mo.get('tache','tache')),bande_*.75);v=mo.get('v');k=mix(k,ven,sm(-p[:,2]*0+v[0]-p[:,1],0,v[1])) if v else k;k=k*(.34+.66*e)[:,None]
        if t=='ecailles': o=k
        else: tr,fr=M['tr'],M['fr'];o=mix(o*(1-.35*fr*(1-tr))[:,None],np.array([.46,.42,.33]),fr*(1-tr)*.55*(bruit(p*[1,.2,1],420.,87,1)>.42));o=o*(1-tr)[:,None]+k*tr[:,None]*.85
    elif t=='laine':
        d,i=M['pi'];pi_=(i<mo.get('part',.30));L=[K(n) for n in mo['pieces']];j=(i/mo.get('part',.30)*len(L)).astype(int).clip(0,len(L)-1)
        for n,k in enumerate(L): u=(pi_&(j==n))*sm(d,.0005,.0025);o=mix(o,k*1.,u*.92)
        g=bruit(p*[1,.3,1],230.,41,2);o=o*(.80+.40*g)[:,None];o=mix(o,K(mo.get('fil',[.5,.45,.33])),M['pt']*.85);sa=sm(bruit(p,4.2,47,3),.50,.72)*.28;o=o*(1-sa[:,None])
    elif t=='poil': g,g2=M['g'];o=o*(1+g*.75+g2*.85)[:,None];o=mix(o,K(mo['clair']),sm(bruit(p*[1,.06,1],120.,48,2),.55,.72)*.55) if mo.get('clair') else o
    elif t=='forge': n,a=M['fo'];o=mix(o*(.62+.70*n)[:,None],K(mo.get('chaud',[.30,.10,.06])),sm(bruit(p,6.5,49,3),.52,.72)*.70)
    elif t=='bois': o=o*(1+M['g'][0]*1.3)[:,None]
    return np.where(zo[:,None],o,c)
def peau2(R,p,c):
    mo=R['peau'].get('motif');o=np.zeros(len(p))
    if mo and mo['t']=='ride': # old weathered skin: fine creases, sun, spots
        J_=p[:,1];w=(bruit(p*[.5,3.4,.5],70.,52,2)-.5);w2=(bruit(p*[1.8,1.,1.],95.,53,2)-.5);kf=mo.get('force',.6);o=(np.minimum(w,0)*.0024+np.minimum(w2,0)*.0016)*kf;c=c*(1+(.55*np.minimum(w,0)+.35*np.minimum(w2,0))*kf*.8)[:,None];u=sm(bruit(p,46.,54,2),.64,.78)*.22*kf;c=c*(1-u[:,None]*np.array([.45,.75,.90]))
    if mo and mo['t']=='ecorce': a,b,i=cell(p,mo.get('f',34.),36);e=sm(b-a,.0,.30);o=e*.0011;kf=mo.get('force',.55);c=c*(1-.34*kf*(1-e))[:,None]*(1+.28*kf*(i-.5))[:,None];o=o*kf
    return c,o
if __name__=='__main__': import bpy;[monter(n) for n in sys.argv[1:]]
