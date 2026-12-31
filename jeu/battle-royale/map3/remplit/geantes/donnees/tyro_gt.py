"""tyro_gt.py : chaque tyrolienne contre tout ce qui se voit (batiments, sol, objets) : 0,8 m de libre autour du corps (2,25 m sous le cable), et le sol sous chaque bout"""
import sys,os,json,math,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/';sys.path.insert(0,D+'donnees')
import plan_gt as PL,plan_gt29 as PB
CAB=[(np.array(a),np.array(b)) for _,a,b in PL.TYRO]
def pres_(T,d):
    """triangles (n,3,3) dont la boule touche un cable a moins de 4 m, une fois poses en d"""
    c=T.mean(1)+d;r=np.linalg.norm(T-T.mean(1)[:,None],axis=2).max(1);k=np.zeros(len(T),bool)
    for a,b in CAB: s=np.clip(((c-a)@(b-a))/((b-a)@(b-a)),0,1);k|=np.linalg.norm(c-(a+s[:,None]*(b-a)),axis=1)<r+4
    return k
def proche(q,d,R=4.5):
    c=q+np.array(d);k=np.zeros(len(q),bool)
    for a,b in CAB: s=np.clip(((c-a)@(b-a))/((b-a)@(b-a)),0,1);k|=np.linalg.norm(c-(a+s[:,None]*(b-a)),axis=1)<R
    return q[k]
P=[];E={'gt':D+'pret/','ml':D+'../../manoir/pret/','cm':D+'../../place_cm/pret/','tv':D+'../../transport/pret/'}
def pts(f,n,pas=.25,d=(0,0,0)):
    j=json.load(open(f+'.json'));b=open(f+'.bin','rb').read();O=[]
    for p in j['assets'][n]['parts']['near']:
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);x=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).reshape(-1,3).astype(int)
        for t in q[x][pres_(q[x],np.array(d))]:
            m=min(int(max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]))/pas)+1,160);i,k=np.meshgrid(np.arange(m+1),np.arange(m+1));w=i+k<=m;O.append(proche(t[0]+(i[w]/m)[:,None]*(t[1]-t[0])+(k[w]/m)[:,None]*(t[2]-t[0]),d))
    return np.concatenate(O) if O else np.zeros((0,3))
CA_=D+'essai/pts_tyro.npy'
if 'cherche' in sys.argv: P=np.load(CA_)
else:
    for n,b in PL.BAT.items(): P.append(pts(D+'pret/entrepot_gt_'+n,'entrepot_gt_'+n,d=(b['u'],b['v'],b['z']))+[b['u'],b['v'],b['z']])
    P.append(pts(D+'pret/entrepot_gt_sol','entrepot_gt_sol',.3))
    for n,u,v,z,a in PL.DEHORS:
        if n in PB.BOX: q=pts(D+'../../%s/pret/%s'%(PB.KITS_[PB.BOX[n][2]],PB.BOX[n][2]),n,.3,(u,v,z));g=math.radians(a);P.append(np.stack([q[:,0]*math.cos(g)-q[:,1]*math.sin(g)+u,q[:,0]*math.sin(g)+q[:,1]*math.cos(g)+v,q[:,2]+z],1))
    P=np.concatenate(P);K=np.floor(P).astype(int);print(len(P),'points')
    np.save(CA_,P.astype('f4'))
def mesure(a,b):
    a,b=np.array(a),np.array(b);L=np.linalg.norm(b-a);pire=(9,)
    for s in np.linspace(0,1,int(L/.2)):
        c=a+(b-a)*s;q=P[(abs(P[:,0]-c[0])<1.6)&(abs(P[:,1]-c[1])<1.6)&(P[:,2]>c[2]-2.19)&(P[:,2]<c[2]+.1)]
        if len(q): h=np.hypot(q[:,0]-c[0],q[:,1]-c[1]);i=h.argmin();pire=min(pire,(round(float(h[i]),2),'a %.1f m du haut'%((1-s)*L),q[i].round(1).tolist()),key=lambda k:k[0])
    so=[]
    for e in(a,b): z=P[np.hypot(P[:,0]-e[0],P[:,1]-e[1])<.3][:,2];z=z[z<e[2]];so.append(round(float(e[2]-z.max()),2) if len(z) else None)
    return pire,so,L
TOUT,O_=P,{}
for n,a,b in PL.TYRO:
    a_,b_=np.array(a),np.array(b);s=np.clip(((TOUT-a_)@(b_-a_))/((b_-a_)@(b_-a_)),0,1);P=TOUT[np.linalg.norm(TOUT-(a_+s[:,None]*(b_-a_)),axis=1)<4.2]
    pire,so,L=mesure(a,b);print(n,'long %.1f'%L,'libre',pire,'hauteur bas/haut',so,flush=True)
    if pire[0]>=.8 or 'cherche' not in sys.argv: continue
    R=[]         # le plus petit deplacement du bout qui coince (haut, ou bas s'il est sur un toit) qui laisse 0,9 m
    for e in((1,0) if a[2]>20 else (1,)):
        for du,dv in sorted(((x*.4,y*.4) for x in range(-3,4) for y in range(-3,4)),key=lambda q:math.hypot(*q)):
            A_,B_=list(a),list(b);k=(A_,B_)[e];k[0]=round(k[0]+du,2);k[1]=round(k[1]+dv,2);r,s_,_=mesure(A_,B_);ok=s_[e] is not None and 3.2<s_[e]<4.6;ok and R.append((min(r[0],.9),-math.hypot(du,dv),r[0],A_,B_,s_))
            if ok and r[0]>=.9: break
        if R and max(R)[0]>=.9: break
    if R: m=max(R);print('   ->',m[2:],flush=True);O_[n]=[m[3],m[4]]
if 'cherche' in sys.argv: f=D+'donnees/tyro.json';V=json.load(open(f)) if os.path.exists(f) else {};V.update(O_);json.dump(V,open(f,'w'),ensure_ascii=False)
