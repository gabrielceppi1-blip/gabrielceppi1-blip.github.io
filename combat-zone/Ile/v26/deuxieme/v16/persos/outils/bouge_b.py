"""The giant of round 50 has a skeleton and movements of his own, made by hand: bouge_b.py -> sortie/b_anim.npy, sortie/b_clips.json"""
import bpy,numpy as np,math,json
from mathutils import Matrix,Vector
D='/tmp/claude-0/s/676820219990/scratchpad/v16/persos/'; import sys; NOM=sys.argv[-1]; PRE={'behemoth':'b_','colosse':'m_'}[NOM]; X=np.load(D+f'sortie/{NOM}_os.npy'); RL,RR=(1.28,1.38) if NOM=='behemoth' else (1,1); B=['Pelvis','Spine','Spine1','Spine2','Neck','Head']+[f'{s} {n}' for s in 'LR' for n in('Clavicle','UpperArm','Forearm','Hand','Thigh','Calf','Foot','Toe0')]; I={n:i for i,n in enumerate(B)}; NB=23
PA={'Spine':'Pelvis','Spine1':'Spine','Spine2':'Spine1','Neck':'Spine2','Head':'Neck'}
for s in 'LR': PA.update({f'{s} Clavicle':'Spine2',f'{s} UpperArm':f'{s} Clavicle',f'{s} Forearm':f'{s} UpperArm',f'{s} Hand':f'{s} Forearm',f'{s} Thigh':'Pelvis',f'{s} Calf':f'{s} Thigh',f'{s} Foot':f'{s} Calf',f'{s} Toe0':f'{s} Foot'})
KID={n:[c for c,p in PA.items() if p==n] for n in B}; REST=[Matrix.Translation(Vector(x)) for x in X]
def moved(m,n,new):
    k=new@m[I[n]].inverted(); todo=[n]
    while todo: q=todo.pop(); m[I[q]]=k@m[I[q]]; todo+=KID[q]
def about(m,n,ax,a): b=m[I[n]].copy(); t=b.translation.copy(); moved(m,n,Matrix.Translation(t)@Matrix.Rotation(a,4,ax)@Matrix.Translation(-t)@b)
def deux(m,A,Bn,Cn,to,pole):
    a,b,h=(m[I[n]].copy() for n in(A,Bn,Cn)); A0,B0,H0=a.translation,b.translation,h.translation; l1,l2=(B0-A0).length,(H0-B0).length; v=Vector(to)-A0; L=max(.12,min(v.length,(l1+l2)*.992)); v.normalize(); T=A0+v*L; x=(l1*l1-l2*l2+L*L)/(2*L); q=Vector(pole); q=(q-v*q.dot(v)).normalized(); E=A0+v*x+q*math.sqrt(max(0,l1*l1-x*x))
    r=(B0-A0).rotation_difference(E-A0).to_matrix().to_4x4(); moved(m,A,Matrix.Translation(A0)@r@Matrix.Translation(-A0)@a); b=m[I[Bn]].copy(); r=(m[I[Cn]].translation-E).rotation_difference(T-E).to_matrix().to_4x4(); moved(m,Bn,Matrix.Translation(E)@r@Matrix.Translation(-E)@b)
BALL={s:Vector(X[I[s+' Toe0']]) for s in 'LR'}; ANK={s:Vector(X[I[s+' Foot']]) for s in 'LR'}
_pi={s:math.atan2((ANK[s]-BALL[s]).y,abs((ANK[s]-BALL[s]).z)) for s in 'LR'}; PI0={s:min(_pi.values())-_pi[s] for s in 'LR'}; _zm=(BALL['L'].z+BALL['R'].z)/2; _xm=(abs(BALL['L'].x)+abs(BALL['R'].x))/2; _ym=min(BALL['L'].y,BALL['R'].y); DEC={s:Vector(((1 if s=='R' else -1)*_xm-BALL[s].x,_ym-BALL[s].y,_zm-BALL[s].z)) for s in 'LR'}; print(NOM,'pieds',PI0,DEC)
N0=dict(px=0,py=-.02,pz=0,rx=0,ry=0,rz=0,sx=0,sy=0,sz=0,hx=0,hy=0,hz=0,Lx=-.55,Ly=-.52,Lz=-.10,Rx=.47,Ry=-.42,Rz=-.12,lx=0,ly=0,lz=0,lp=0,qx=0,qy=0,qz=0,qp=0,ik=1,gx=0,gy=0,gz=0,gr=0)
def pose(**o):
    p={**N0,**o}; m=[x.copy() for x in REST]; t=m[0].translation.copy(); moved(m,'Pelvis',Matrix.Translation(t+Vector((p['px'],p['py'],p['pz'])))@Matrix.Rotation(p['ry'],4,'Y')@Matrix.Rotation(p['rx'],4,'X')@Matrix.Rotation(p['rz'],4,'Z'))
    for n,k in(('Spine',.30),('Spine1',.35),('Spine2',.35)): about(m,n,'Y',p['sy']*k); about(m,n,'X',p['sx']*k); about(m,n,'Z',p['sz']*k)
    about(m,'Neck','X',p['hx']*.5-p['sx']*.45); about(m,'Head','X',p['hx']*.5-p['sx']*.25); about(m,'Neck','Y',p['hy']*.5-p['sy']*.5); about(m,'Head','Y',p['hy']*.5); about(m,'Head','Z',p['hz'])
    if p['ik']>0:
        for s,a in(('L','l'),('R','q')):
            r=Matrix.Rotation(-p[a+'p']-PI0[s],3,'X'); d=Vector((p[a+'x'],p[a+'y'],p[a+'z']))+DEC[s]; w=BALL[s]+r@(ANK[s]-BALL[s])+d; k=1 if s=='R' else -1; deux(m,s+' Thigh',s+' Calf',s+' Foot',w,(k*.35,.1,-1)); f=m[I[s+' Foot']].translation.copy(); moved(m,s+' Foot',Matrix.Translation(f)@r.to_4x4())
    c=m[I['Spine2']]; R=c.to_3x3()
    for s,a in(('L','L'),('R','R')): k=1 if s=='R' else -1; deux(m,s+' UpperArm',s+' Forearm',s+' Hand',c.translation+R@(Vector((p[a+'x'],p[a+'y'],p[a+'z']))*(RL if s=='L' else RR)),R@Vector((k*.9,-.25,.55)))
    if p['gr'] or p['gy'] or p['gz']: g=Matrix.Translation(Vector((p['gx'],p['gy'],p['gz'])))@Matrix.Translation((0,.10,-.1))@Matrix.Rotation(p['gr'],4,'X')@Matrix.Translation((0,-.10,.1)); m=[g@x for x in m]
    return m
def cles(K,n,boucle=False):
    """Marked poses [[time, {…}]…], softly."""
    out=[]; noms=sorted({k for _,q in K for k in q})
    for i in range(n):
        t=i/(n-1); j=max(0,min(len(K)-2,sum(k[0]<=t for k in K)-1)); (a,p),(b,q)=K[j],K[j+1]; e=K[j+1][1].get('dur',2); k=min(1,max(0,(t-a)/(b-a))); k=k*k*(3-2*k) if e==2 else k**e; out.append(pose(**{x:p.get(x,N0.get(x,0))*(1-k)+q.get(x,N0.get(x,0))*k for x in noms if x!='dur'}))
    return out
S,C,P2=math.sin,math.cos,math.tau; CL={}; ALL=[]
def add(n,L,v=0,loop=1): n=PRE+n[2:]; CL[n]=[len(ALL),len(L),v,loop]; ALL.extend(L)
def pas(u,A,d,haut,pm=.45):
    """One foot: on the ground going back, then lifted and thrown forward. -> z, y, heel up"""
    u%=1
    if u<d: k=u/d; return -A+2*A*k,0,pm*max(0,(k-.70)/.30)**1.5
    k=(u-d)/(1-d); e=k*k*(3-2*k); return A-2*A*e,haut*S(k*math.pi)**.9,pm*(1-k)**2-.22*S(k*math.pi)*k
def marche(t,T,v,d,haut,lean,bras,roulis,bob):
    A=v*T*d/2; lz,ly,lp=pas(t,A,d,haut); qz,qy,qp=pas(t+.5,A,d,haut); w=S(P2*(t+.02)); c=C(P2*(t+.02)); b=C(2*P2*(t-.06))
    return pose(px=-.055*S(P2*(t-.05))*roulis,py=-.05-bob*b,pz=-.02,ry=.16*c*roulis,rz=.06*S(P2*(t-.05))*roulis,rx=-lean*.35,sx=-lean+.03*b,sy=-.30*c*roulis,sz=-.05*w,hx=lean*.35+.05*S(2*P2*t+1),hy=.10*w,hz=.05*c,lz=lz,ly=ly,lp=lp,lx=.02,qz=qz,qy=qy,qp=qp,qx=-.02,Lx=-.50-.03*c,Ly=-.48+.05*b,Lz=-.12+bras*c,Rx=.42+.03*c,Ry=-.40+.05*b,Rz=-.16-bras*c)
n=40; add('b_marche',[marche(i/n,1.333,.95,.62,.15,.16,.24,1.0,.028) for i in range(n)],.95); n=22; add('b_court',[marche(i/n,.733,2.6,.42,.26,.42,.36,1.15,.060) for i in range(n)],2.6)
n=60; add('b_repos',[pose(py=-.03+.008*S(P2*i/n),sx=-.05-.035*S(P2*i/n),hx=.05*S(P2*i/n+1),hy=.22*S(P2*i/n+.5),hz=.06*S(P2*i/n*2),sy=.05*S(P2*i/n+2),Ly=-.50+.012*S(P2*i/n),Ry=-.41+.012*S(P2*i/n),Lz=-.12+.03*S(P2*i/n+1),Rz=-.14+.03*S(P2*i/n+2)) for i in range(n)])
W=dict(Lx=-.16,Ly=.66,Lz=.10,Rx=.16,Ry=.60,Rz=.10); H=dict(Lx=-.13,Ly=-.30,Lz=-1.0,Rx=.13,Ry=-.30,Rz=-1.0)
add('b_sol',cles([(0,{}),(.14,dict(py=-.10,sx=-.22,rx=-.05,Ly=-.5,Ry=-.4)),(.34,dict(py=.05,sx=.42,rx=.10,hx=.25,pz=.05,**W)),(.44,dict(dur=.7,py=-.24,pz=-.16,sx=-.92,rx=-.36,hx=.45,**H)),(.50,dict(py=-.25,pz=-.16,sx=-.96,rx=-.38,hx=.30,**H)),(.68,dict(py=-.22,pz=-.14,sx=-.85,rx=-.33,hx=.35,**H)),(1,{})],34),0,0)
add('b_frappe',cles([(0,{}),(.34,dict(py=-.05,sy=.75,ry=.18,sx=.10,sz=.10,Lx=-.72,Ly=.22,Lz=.42,Rx=.45,Ry=-.25,Rz=-.40,hy=-.2)),(.50,dict(dur=.8,py=-.12,pz=-.10,sy=-.55,ry=-.14,sx=-.34,Lx=.10,Ly=-.22,Lz=-.86,Rx=.55,Ry=-.35,Rz=.10,hx=.2)),(.64,dict(py=-.12,pz=-.10,sy=-.85,ry=-.20,sx=-.38,Lx=.42,Ly=-.35,Lz=-.60,Rx=.58,Ry=-.35,Rz=.15)),(1,{})],30),0,0)
add('b_jet',cles([(0,{}),(.12,dict(py=-.16,sx=-.55,sy=-.35,Rx=.42,Ry=-.66,Rz=-.40)),(.32,dict(py=.02,sx=.36,sy=-.62,ry=-.2,sz=-.10,Rx=.40,Ry=.50,Rz=.40,Lx=-.45,Ly=.05,Lz=-.66,hx=.1)),(.43,dict(dur=.8,py=-.10,pz=-.12,sx=-.48,sy=.45,ry=.12,Rx=-.05,Ry=.30,Rz=-.80,Lx=-.60,Ly=-.35,Lz=.10,hx=.25)),(.60,dict(py=-.13,pz=-.12,sx=-.60,sy=.55,Rx=-.22,Ry=-.35,Rz=-.62,Lx=-.60,Ly=-.35,Lz=.15,hx=.25)),(1,{})],34),0,0)
cri=[]; n=52
for i in range(n): t=i/(n-1); e=min(1,t/.22)*min(1,(1-t)/.25); e=e*e*(3-2*e); k=S(t*46)*e; cri.append(pose(py=-.04-.05*e,sx=.34*e,rx=.06*e,hx=.42*e+.05*k,hz=.07*k,hy=.05*S(t*31)*e,sz=.02*k,Lx=-.55-.10*e,Ly=-.50+.42*e+.02*k,Lz=-.10+.05*e,Rx=.47+.14*e,Ry=-.42+.40*e-.02*k,Rz=-.12+.08*e))
add('b_cri',cri,0,0)
add('b_chancelle',cles([(0,{}),(.14,dict(dur=.7,py=-.08,pz=.12,sx=.50,sz=.28,sy=.3,hx=.4,hz=.3,Lx=-.72,Ly=-.05,Lz=.10,Rx=.66,Ry=.10,Rz=.05)),(.34,dict(py=-.16,pz=.20,sx=-.30,sz=-.22,sy=-.2,qz=.34,hx=-.3,Lx=-.60,Ly=-.45,Lz=-.40,Rx=.30,Ry=.02,Rz=-.42)),(.62,dict(py=-.12,pz=.12,sx=-.42,sz=.08,qz=.30,hx=-.2,Lz=-.30,Rx=.20,Ry=.12,Rz=-.38)),(1,{})],40),0,0)
gen=dict(ik=1,lp=.9,qp=.9,lz=.52,qz=.46,ly=.0,qy=.0)
add('b_mort',cles([(0,{}),(.10,dict(dur=.7,py=-.05,pz=.08,sx=.55,hx=.6,sz=.15,Lx=-.72,Ly=.10,Rx=.66,Ry=.20)),(.24,dict(py=-.12,sx=-.10,hx=-.2,sz=-.12,Lx=-.45,Ly=-.35,Lz=-.45,Rx=.30,Ry=-.10,Rz=-.45)),(.42,dict(dur=1.8,py=-.50,pz=-.02,sx=-.28,hx=-.35,Lx=-.52,Ly=-.45,Lz=-.10,Rx=.46,Ry=-.40,Rz=-.05,**gen)),(.54,dict(py=-.52,pz=-.02,sx=-.10,hx=.15,sy=.12,Lx=-.55,Ly=-.45,Lz=-.10,Rx=.48,Ry=-.42,Rz=-.05,**gen)),(.74,dict(dur=1.9,py=-.47,pz=-.10,rx=-.98,sx=-.28,hx=.42,sy=.10,Lx=-.60,Ly=.22,Lz=-.10,Rx=.56,Ry=.14,Rz=-.10,**gen)),(.80,dict(py=-.43,pz=-.10,rx=-.92,sx=-.24,hx=.30,sy=.14,Lx=-.60,Ly=.24,Lz=-.02,Rx=.56,Ry=.15,Rz=-.02,**gen)),(.86,dict(py=-.48,pz=-.10,rx=-1.0,sx=-.28,hx=.46,sy=.14,hy=.5,Lx=-.60,Ly=.24,Lz=-.08,Rx=.56,Ry=.15,Rz=-.08,**gen)),(1,dict(py=-.48,pz=-.10,rx=-1.0,sx=-.28,hx=.46,sy=.14,hy=.6,Lx=-.60,Ly=.24,Lz=-.08,Rx=.56,Ry=.15,Rz=-.08,**gen))],66),0,0)
T=np.zeros((len(ALL),NB*3,4),np.float32); inv=[m.inverted() for m in REST]
for f,m in enumerate(ALL):
    for b in range(22): T[f,b*3:b*3+3]=np.array(m[b]@inv[b])[:3]
    T[f,66:69]=np.eye(4)[:3]
np.save(D+f'sortie/{PRE}anim.npy',T); json.dump(CL,open(D+f'sortie/{PRE}clips.json','w')); print(len(ALL),'images',CL)
