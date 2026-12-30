from coffres import *
def quoi(x,y,z):
    d,w=gene(np.array([[x,y,z]]),T,K,c,L,.3,.8);s=dessous(np.array([[x,y,z+.02]]),-1,T,K,c,L,.5);return OB[w[0]][0] if d[0]<.3 else '','%s a %.2f sol %.2f'%(OB[s[1][0]][0] if s[1][0]>=0 else '',s[0][0],sol(x,y)[0])
CF=[(q[4],*q[:4]) for q in C['coffres']];S=[]
C2=[(164.043,351.83,28.1),(163.27,352.09,31.53),(259.38,294.88,13.82),(-395.071,-101.448,6.183),(-384.706,-87.313,.662),(600.798,-135.388,25.256),(-42.296,231.256,18.608),(306.6,468,26.86),(326.2,-407.1,30.04)]
for x,y,z in C2:
    o=min(CF,key=lambda q:math.dist(q[1:4],(x,y,z)));n,x,y,z,t=o;print(o,*quoi(x,y,z));best=None
    if abs(x-306.6)<1: print('   marche',marche(x,y,z,R=45.,pas=.5,maxi=20000),'bot a %.0f m'%BO.query([x,y,z])[0]);continue
    for r in np.arange(.3,7,.3):
        g=np.array([[x+r*math.cos(a),y+r*math.sin(a),z] for a in np.arange(0,6.28,.3/r)]);f=plancher(g,.5);ok=(f>z-(4.5 if n=='EVASION' else 3.8))&(abs(f-sol(g[:,0],g[:,1]))<9);g[:,2]=f;ok&=gene(g,T,K,c,L,.12,.9)[0]>.36
        for p in g[ok]:
            u=np.array([[math.cos(a),math.sin(a)] for a in np.arange(0,6.28,math.pi/8)]);mu=gene(np.c_[p[:2]+u*.6,np.full(16,p[2])],T,K,c,L,.35,.8)[0];av=gene(np.c_[p[:2]-u*.9,np.full(16,p[2])],T,K,c,L,.45,1.4)[0];fl=plancher(np.c_[p[:2]-u*.9,np.full(16,p[2])]);k=(mu<.22)&(av>.45)&(abs(fl-p[2])<.25)
            if not k.any(): continue
            m,q=marche(*p)
            if m: i=int(np.nonzero(k)[0][0]);best=(p,math.degrees(math.atan2(-u[i][0],u[i][1]))%360,q);break
        if best: break
    if best: p,a,q=best;S.append([n,x,y,z,*[round(float(v),3) for v in p],round(a,1)]);print('  ->',S[-1][4:],'marche %.1f m'%q,*quoi(*p))
    else: print('   RIEN')
json.dump(S,open('coffres_corriges.json','w'),ensure_ascii=False)
for x,y,z in((667.73,511.44,49.01),(-170.86,71.02,17.53),(-43.58,-318.72,5.88),(-55.5,-333.6,5.51)): print(x,y,z,*quoi(x,y,z))
