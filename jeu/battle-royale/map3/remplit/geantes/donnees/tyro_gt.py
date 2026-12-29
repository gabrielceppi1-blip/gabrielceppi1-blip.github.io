"""tyro_gt.py : chaque tyrolienne contre tout ce qui se voit (batiments, sol, objets) : 0,8 m de libre autour du corps (2,25 m sous le cable), et le sol sous chaque bout"""
import sys,json,math,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/remplit/geantes/';sys.path.insert(0,D+'donnees')
import plan_gt as PL,plan_gt29 as PB
P=[];E={'gt':D+'pret/','ml':D+'../../manoir/pret/','cm':D+'../../place_cm/pret/','tv':D+'../../transport/pret/'}
def pts(f,n,pas=.16):
    j=json.load(open(f+'.json'));b=open(f+'.bin','rb').read();O=[]
    for p in j['assets'][n]['parts']['near']:
        q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);x=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).reshape(-1,3).astype(int)
        for t in q[x]:
            m=min(int(max(np.linalg.norm(t[1]-t[0]),np.linalg.norm(t[2]-t[0]),np.linalg.norm(t[2]-t[1]))/pas)+1,160);i,k=np.meshgrid(np.arange(m+1),np.arange(m+1));w=i+k<=m;O.append(t[0]+(i[w]/m)[:,None]*(t[1]-t[0])+(k[w]/m)[:,None]*(t[2]-t[0]))
    return np.concatenate(O)
for n,b in PL.BAT.items(): P.append(pts(D+'pret/entrepot_gt_'+n,'entrepot_gt_'+n)+[b['u'],b['v'],b['z']])
P.append(pts(D+'pret/entrepot_gt_sol','entrepot_gt_sol',.3))
for n,u,v,z,a in PL.DEHORS:
    if n in PB.BOX: q=pts({'cm_kit':D+'../../place_cm/pret/cm_kit','tv_kit':D+'../../transport/pret/tv_kit'}[PB.BOX[n][2]],n,.3);g=math.radians(a);P.append(np.stack([q[:,0]*math.cos(g)-q[:,1]*math.sin(g)+u,q[:,0]*math.sin(g)+q[:,1]*math.cos(g)+v,q[:,2]+z],1))
P=np.concatenate(P);K=np.floor(P).astype(int);print(len(P),'points')
for n,a,b in PL.TYRO:
    a,b=np.array(a),np.array(b);L=np.linalg.norm(b-a);pire=(9,);cor=(9,)
    for s in np.linspace(0,1,int(L/.12)):
        c=a+(b-a)*s;w=(abs(P[:,0]-c[0])<1.6)&(abs(P[:,1]-c[1])<1.6)&(P[:,2]>c[2]-2.25+.06)&(P[:,2]<c[2]+.1);q=P[w]
        if len(q):
            h=np.hypot(q[:,0]-c[0],q[:,1]-c[1]);i=h.argmin();r=(round(float(h[i]),2),'a %.1f m du haut'%((1-s)*L),q[i].round(2).tolist());pire=min(pire,r,key=lambda k:k[0])
    so=[]
    for e in(a,b):
        w=np.hypot(P[:,0]-e[0],P[:,1]-e[1])<.25;so.append(round(float(e[2]-P[w][:,2][P[w][:,2]<e[2]+22].max()),2))
    print(n,'long %.1f pente %.0f deg'%(L,math.degrees(math.asin((b[2]-a[2])/L))),'libre',pire,'hauteur au-dessus du sol bas/haut',so,'arbre le plus pres',round(min(min([99.]+[math.hypot(*(a+(b-a)*s)[:2]-np.array(q[:2])) for s in np.linspace(0,1,60) if (a+(b-a)*s)[2]<13]) for q in PL.ARBRES),1))
