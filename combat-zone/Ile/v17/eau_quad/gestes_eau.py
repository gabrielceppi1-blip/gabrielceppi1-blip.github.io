# Swimming and riding, made from the movements of the game (same bones, same picture of movements): anim_eau.json + .bin
# python gestes_eau.py <folder of perso.json and anim.bin> <folder f/>
import numpy as np,json,math,sys
IN,OUT=sys.argv[1]+'/',sys.argv[2]+'/'
d=json.load(open(IN+'perso.json'));NB=d['os'];CL=d['clips'];RAW=np.frombuffer(open(IN+'anim.bin','rb').read(),'<f2').astype(float).reshape(-1,NB,3,4)
B=['Pelvis','Spine','Spine1','Spine2','Neck','Head']+[f'{s} {n}' for s in 'LR' for n in('Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0')];I={n:i for i,n in enumerate(B)};GUN=len(B)
P={'Spine':'Pelvis','Spine1':'Spine','Spine2':'Spine1','Neck':'Spine2','Head':'Neck'}
for s in 'LR':P.update({f'{s} Clavicle':'Spine2',f'{s} UpperArm':f'{s} Clavicle',f'{s} Forearm':f'{s} UpperArm',f'{s} Hand':f'{s} Forearm',f'{s} Thigh':'Pelvis',f'{s} Calf':f'{s} Thigh',f'{s} Foot':f'{s} Calf',f'{s} Toe0':f'{s} Foot'})
J={'Pelvis':np.array([0,.967,0.])}
for n,p in P.items():
    M=RAW[:,I[n]]-RAW[:,I[p]];J[n]=np.linalg.lstsq(M[:,:,:3].reshape(-1,3),-M[:,:,3].reshape(-1),rcond=None)[0]
KIDS={n:[n] for n in B}
for n in B:
    q=n
    while q in P:q=P[q];KIDS[q].append(n)
def frame(clip,i):
    a,n=CL[clip][:2];m=np.tile(np.eye(4),(NB,1,1));m[:,:3]=RAW[a+i%n];return m
def T4(t):k=np.eye(4);k[:3,3]=t;return k
def rot(ax,a):
    ax={'X':(1,0,0),'Y':(0,1,0),'Z':(0,0,1)}.get(ax,ax) if isinstance(ax,str) else ax;x,y,z=np.array(ax,float)/np.linalg.norm(ax);c,s=math.cos(a),math.sin(a);C=1-c;k=np.eye(4)
    k[:3,:3]=[[c+x*x*C,x*y*C-z*s,x*z*C+y*s],[y*x*C+z*s,c+y*y*C,y*z*C-x*s],[z*x*C-y*s,z*y*C+x*s,c+z*z*C]];return k
def at(m,n):return (m[I[n]]@np.append(J[n],1))[:3]
def moved(m,n,K):
    for q in KIDS[n]:m[I[q]]=K@m[I[q]]
def about(m,n,ax,a):t=at(m,n);moved(m,n,T4(t)@rot(ax,a)@T4(-t))
def swing(u,v):
    u=u/np.linalg.norm(u);v=v/np.linalg.norm(v);c=np.cross(u,v);s=np.linalg.norm(c);return np.eye(4) if s<1e-7 else rot(c,math.atan2(s,u@v))
def basis(d_,r):d_=np.array(d_,float);d_/=np.linalg.norm(d_);z=np.cross(d_,r);z/=np.linalg.norm(z);return np.stack([d_,np.cross(z,d_),z],1)
v0=frame('vise',0);HB={'R':v0[I['R Hand']][:3,:3].T@basis((-.15,-.35,-1),(-1,0,.1)),'L':v0[I['L Hand']][:3,:3].T@basis((.45,.5,-1),(.6,.75,.1))}
def reach(m,s,to,d_=None,palm=None,pole=(0,-1,.3)):
    A,E0,H=at(m,f'{s} UpperArm'),at(m,f'{s} Forearm'),at(m,f'{s} Hand');l1,l2=np.linalg.norm(E0-A),np.linalg.norm(H-E0);v=np.array(to,float)-A;L=min(np.linalg.norm(v),(l1+l2)*.992);v/=np.linalg.norm(v);T=A+v*L;x=(l1*l1-l2*l2+L*L)/(2*L);q=np.array(pole,float);q=q-v*(q@v);q/=np.linalg.norm(q);E=A+v*x+q*math.sqrt(max(0,l1*l1-x*x))
    moved(m,f'{s} UpperArm',T4(A)@swing(E0-A,E-A)@T4(-A));H=at(m,f'{s} Hand');moved(m,f'{s} Forearm',T4(E)@swing(H-E,T-E)@T4(-E))
    if d_ is not None:k=np.eye(4);k[:3,:3]=basis(d_,palm)@HB[s].T;m[I[f'{s} Hand']]=T4(at(m,f'{s} Hand'))@k@T4(-J[f'{s} Hand'])
    return T
def leg(m,s,hip,knee,out=0):
    """Bends a leg: hip forward, knee back (radians)."""
    about(m,f'{s} Thigh','X',hip);
    if out:about(m,f'{s} Thigh','Y',out)
    t=at(m,f'{s} Calf');h=at(m,f'{s} Thigh');ax=np.cross(t-h,(0,0,-1)) if abs((t-h)[2])<.95*np.linalg.norm(t-h) else np.array([1.,0,0]);moved(m,f'{s} Calf',T4(t)@rot((math.cos(out),0,-math.sin(out)),-knee)@T4(-t))
def droit(m,lean=0.):
    """Chest straight and arms free of the weapon."""
    for n in('Spine','Spine1','Spine2','Neck','Head'):
        t=at(m,n);k=np.eye(4);k=rot('X',-lean) if n!='Head' and n!='Neck' else np.eye(4);p=t;
        new=T4(p)@k@T4(-J[n]);K=new@np.linalg.inv(m[I[n]]);moved(m,n,K)
def dosarme(m):
    """The weapon slung across the back, muzzle up to the left."""
    c=m[I['Spine2']];b=np.array([-.50,.86,0.]);b/=np.linalg.norm(b);z=-b;x=np.array([0,0,1.]);y=np.cross(z,x);R=np.eye(4);R[:3,:3]=np.stack([x,y,z],1);m[GUN]=c@T4(J['Spine2']+np.array([.02,-.10,.215]))@R
def sans(m):m[GUN]=T4((0,-50,0))
OUTC={};ALL=[]
N=24
def souffle(i,n):return math.sin(i/n*2*math.pi)
def add(n,L,speed=0,loop=1):
    OUTC[n]=[len(ALL),len(L),speed,loop];ALL.extend(L)
def tout(m,K):
    """The whole body, and what it carries."""
    for q in range(NB):m[q]=K@m[q]
def keys(K,t):
    """Smooth value of a closed list of keys [t, ...] at t in 0..1."""
    n=len(K)
    for i in range(n):
        a,b=K[i],K[(i+1)%n];t1=b[0]+(1 if i==n-1 else 0)
        if a[0]<=t<t1:
            u=(t-a[0])/(t1-a[0]);p=K[i-1];q=K[(i+2)%n];tp=p[0]-(1 if i==0 else 0);tq=q[0]+(1 if i>=n-2 else 0);A,B=np.array(a[1:]),np.array(b[1:]);ma=(B-np.array(p[1:]))/(t1-tp)*(t1-a[0]);mb=(np.array(q[1:])-A)/(tq-a[0])*(t1-a[0]);h=u*u*(3-2*u);return A*(1-h)+B*h+ma*(u**3-2*u*u+u)*.6+mb*(u**3-u*u)*.6
    return np.array(K[0][1:],float)
def droit0(k=0.):
    """Upright, straight legs, weapon across the back: what every swimming movement starts from."""
    m=frame('repos',0);droit(m,k)
    for s,q in(('L',-1),('R',1)):
        for n in(f'{s} Thigh',f'{s} Calf',f'{s} Foot'):
            t=at(m,n);K=T4(t)@rot('Y',-q*.04)@(rot('X',.0) if n[2:]!='Foot' else rot('X',-1.05))@T4(-J[n]);moved(m,n,K@np.linalg.inv(m[I[n]]))
    return m
def jambe(m,s,hip,knee,out=0.,pied=0.):
    q=-1 if s=='L' else 1;t=at(m,f'{s} Thigh');moved(m,f'{s} Thigh',T4(t)@rot('Z',q*out)@rot('X',hip)@T4(-t));t=at(m,f'{s} Calf');ax=m[I[f'{s} Thigh']][:3,:3]@np.array([1.,0,0]);moved(m,f'{s} Calf',T4(t)@rot(ax,-knee)@T4(-t));
    if pied:t=at(m,f'{s} Foot');moved(m,f'{s} Foot',T4(t)@rot(ax,pied)@T4(-t))
def couche(m,tilt,h=.40,roll=0.):
    """Lies on the chest, head forward and a little up; the hips h above the root."""
    p=at(m,'Pelvis');tout(m,T4((0,h,0))@rot('X',tilt-math.pi/2)@rot('Y',roll)@T4(-p))
def tete(m,a):about(m,'Neck','X',a*.5);about(m,'Head','X',a*.5)
def bras_(m,s,K,t,rel,poles,doigts,paume):
    """The hand on its way: (sideways, up, forward) from the shoulder, in the frame rel of the chest."""
    q=-1 if s=='L' else 1;p=at(m,f'{s} UpperArm');f=lambda v:rel@np.array([v[0]*q,v[1],-v[2]]);reach(m,s,p+f(keys(K,t)),f(keys(doigts,t)),f(keys(paume,t)),f(keys(poles,t)))
# ---------- Crawl: one arm after the other, the shoulders roll, the legs beat ----------
CR=[[0,-.03,.03,.56],[.14,.02,-.16,.52],[.32,-.03,-.46,.18],[.48,.00,-.34,-.30],[.58,.07,-.06,-.46],[.70,.26,.20,-.24],[.84,.24,.26,.16],[.94,.08,.16,.45]]
CP=[[0,.5,-.35,-.2],[.2,.9,.35,0],[.45,.9,.3,-.2],[.6,.5,1,-.1],[.84,.5,1,.1]]
CF=[[0,0,-.05,1],[.2,0,-.75,.65],[.4,0,-1,-.05],[.55,0,-.35,-1],[.7,.1,-1,-.1],[.86,0,-.55,.8]]
CN=[[0,0,-1,0],[.2,0,-.65,-.75],[.4,0,0,-1],[.55,0,1,-.3],[.7,-.3,0,-1],[.86,0,-.8,-.55]]
L=[];N1=34
for i in range(N1):
    t=i/N1;w=2*math.pi*t;m=droit0();roll=.34*math.sin(w+.35)
    for s,o in(('L',0),('R',math.pi)):jambe(m,s,.05+.17*math.sin(w*3+o),.14+.16*math.sin(w*3+o-1.1),.02,.12*math.sin(w*3+o-1.6))
    tete(m,.62);about(m,'Head','Y',-roll*.7);dosarme(m);couche(m,.34,.23,-roll);R3=rot('X',.05)[:3,:3]
    bras_(m,'R',CR,t,R3,CP,CF,CN);bras_(m,'L',CR,(t+.5)%1,R3,CP,CF,CN);L.append(m)
add('nage',L,1.75)
# ---------- Breast stroke, under water: both arms open, close under the chin and shoot; the legs fold and whip ----------
BR=[[0,-.14,.02,.55],[.14,-.13,.02,.55],[.32,.30,-.05,.40],[.46,.24,-.24,.12],[.58,-.10,-.20,.14],[.70,-.14,-.06,.30],[.84,-.145,.02,.52]]
BP=[[0,.6,-.4,-.1],[.32,.7,.5,-.1],[.46,.9,.2,-.3],[.58,.8,-.4,-.4],[.8,.7,-.5,-.1]]
BF=[[0,-.05,0,1],[.32,.55,-.35,.8],[.46,-.15,-.8,.6],[.58,-.4,.2,.9],[.8,-.08,0,1]]
BN=[[0,.45,-.9,0],[.32,.55,-.6,-.55],[.46,-.5,-.3,-.8],[.58,-.6,.8,0],[.8,.2,-1,0]]
def brasse(n,tilt):
    L=[]
    for i in range(n):
        t=i/n;m=droit0();k=float(keys([[0,0],[.40,0],[.55,.55],[.68,1],[.80,.30],[.90,0]],t)[0]);out=float(keys([[0,.02],[.52,.05],[.68,.30],[.79,.62],[.90,.05]],t)[0]);k=max(0,k)
        for s in'LR':jambe(m,s,.04+.95*k,.10+2.0*k,max(0,out),-.85*k)
        a=float(keys([[0,0],[.32,.03],[.50,.13],[.70,.02],[.86,-.03]],t)[0]);tete(m,.50);dosarme(m);couche(m,tilt+a,.42);bras_(m,'R',BR,t,rot('X',tilt-.22+a*.6)[:3,:3],BP,BF,BN);bras_(m,'L',BR,t,rot('X',tilt-.22+a*.6)[:3,:3],BP,BF,BN);L.append(m)
    return L
add('brasse',brasse(46,.26),1.35);add('brasse_bas',brasse(46,-.55),1.35);add('brasse_haut',brasse(46,.92),1.35)
# ---------- Treading water: upright, the head out, hands sculling, legs turning one after the other ----------
L=[];N2=40
for i in range(N2):
    t=i/N2;w=2*math.pi*t;m=droit0(.10)
    for s,o in(('L',0),('R',math.pi)):jambe(m,s,.62+.30*math.sin(w+o),1.05+.42*math.cos(w+o),.26+.10*math.cos(w+o),-.3)
    tete(m,.08);dosarme(m);p=at(m,'Pelvis');tout(m,T4((0,-.06+.018*math.sin(2*w)-p[1],0)))
    for s,q in(('L',-1),('R',1)):
        a=at(m,f'{s} UpperArm');g=math.sin(w*1+(.4 if s=='L' else 0));reach(m,s,a+np.array([q*(.22+.13*g),-.20+.03*math.cos(2*w),-.34+.05*math.cos(w)]),(q*(.25+.3*g),-.05,-1),(-q*.5*math.cos(w),-1,.1),(q*.9,-.7,.35))
    L.append(m)
add('nage_place',L)
# ---------- On the quad. The origin is the middle of the machine, on the ground; the measures are those of plus_quad.py ----------
AXE=np.array([0,.838,.546]);PIV=np.array([0,.9134,-.4217]);POIG=np.array([.366,1.088,-.300]);BRAQUE=.55
def enselle(z,h,lean,pied,k=0.):
    m=droit0();about(m,'Spine','X',-lean*.4);about(m,'Spine1','X',-lean*.35);about(m,'Spine2','X',-lean*.25);tete(m,lean*.9);p=at(m,'Pelvis');tout(m,T4((0,h-p[1],z-p[2])))
    for s,q in(('L',-1),('R',1)):
        A=at(m,f'{s} Thigh');to=np.array([q*pied[0],pied[1],pied[2]]);G,F=at(m,f'{s} Calf'),at(m,f'{s} Foot');l1,l2=np.linalg.norm(G-A),np.linalg.norm(F-G);v=to-A;d=min(np.linalg.norm(v),(l1+l2)*.99);v/=np.linalg.norm(v);x=(l1*l1-l2*l2+d*d)/(2*d);pole=np.array([q*.55,.35,-1.]);pole-=v*(pole@v);pole/=np.linalg.norm(pole);E=A+v*x+pole*math.sqrt(max(0,l1*l1-x*x))
        moved(m,f'{s} Thigh',T4(A)@swing(G-A,E-A)@T4(-A));F=at(m,f'{s} Foot');moved(m,f'{s} Calf',T4(E)@swing(F-E,A+v*d-E)@T4(-E));t=at(m,f'{s} Foot');n=f'{s} Foot';moved(m,n,T4(t)@rot('Y',-q*.22)@T4(-J[n])@np.linalg.inv(m[I[n]]))
    return m
L=[];NQ=25
for i in range(NQ):
    a=(i/(NQ-1)*2-1)*BRAQUE;m=enselle(.10,.925,.30,(.345,.345,-.06));about(m,'Spine','Z',a*.24);about(m,'Spine2','Z',a*.14);about(m,'Neck','Z',-a*.22);about(m,'Spine1','Y',a*.22);about(m,'Neck','Y',-a*.10);dosarme(m);K=T4(PIV)@rot(AXE,a)@T4(-PIV)
    for s,q in(('L',-1),('R',1)):
        g=(K@np.array([POIG[0]*q,POIG[1],POIG[2],1]))[:3];ax=(K[:3,:3]@np.array([-q*1.,.06,.10]));reach(m,s,g+np.array([0,.042,.080]),(-q*.16,-.34,-1),(-q*.10,-1,.30),(q*1.,.25,.45))
    L.append(m)
add('quad',L,0,1)
L=[]
for i in range(N):
    c=souffle(i,N);m=enselle(.545,.985,.10,(.40,.350,.27));about(m,'Spine2','X',.012*c);dosarme(m);p=at(m,'Pelvis')
    for s,q in(('L',-1),('R',1)):reach(m,s,p+np.array([q*.185,.15+.006*c,-.40]),(-q*.55,-.05,-1),(-q,-.1,.1),(q*.9,-.7,.4))
    about(m,'Head','Y',.16*c);L.append(m)
add('quad2',L)
Z=np.zeros((len(ALL),NB*3,4),'<f2')
for f,m in enumerate(ALL):Z[f]=m[:,:3].reshape(NB*3,4)
open(OUT+'anim_eau.bin','wb').write(Z.tobytes());json.dump({'images':len(ALL),'clips':OUTC},open(OUT+'anim_eau.json','w'));print(len(ALL),'images',len(Z.tobytes())//1024,'Ko');print(OUTC)
for n in OUTC:
    a,k=OUTC[n][:2];m=ALL[a];print(n,{b:at(m,b).round(2).tolist() for b in('Pelvis','Head','L Hand','R Hand','L Calf','L Foot','R Foot')})
