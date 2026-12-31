from base_st import *
X,a,s=prepare();C=json.load(open('cours.json'));Vv=json.load(open('acces.json'))
for v in Vv: a.disques(np.array(v['pts']),3.3,R.ROUTE)
for z in json.load(open('sites_st.json')):
    if z.get('vieux'): continue
    c=[q for q in C if q['nom']==z['nom']][0];PS.aplat(X.H,c['pts']);x,y,cp,L,P=z['x'],z['y'],z['cap'],z['L'],z['P'];pl=np.array([rep(x,y,cp,u,v) for u in(-8,0,8) for v in(-6,0,6)]);pl=np.linalg.lstsq(np.c_[pl,np.ones(9)],a.sols(pl),rcond=None)[0]
    for co in('gauche','droite','fond'):
        for A in(18,14,11):
            for B in((28,24,20,16) if co!='fond' else (38,32,26)):
                for g in range(-10,13,2):
                    U,V=(g,P/2+A/2) if co=='fond' else ((-1 if co=='gauche' else 1)*(L/2+A/2),g);la,pr=(B,A) if co=='fond' else (A,B);u,v=(q.ravel() for q in np.meshgrid(np.linspace(U-la/2+.5,U+la/2,int(la)),np.linspace(V-pr/2+.5,V+pr/2,int(pr))));p=np.array(rep(x,y,cp,u,v)).T;i,j=a.ij(p);k=(a.G[j,i]&(DUR|R.ROUTE))!=0;d=a.sols(p)-np.c_[p,np.ones(len(p))]@pl
                    if k.mean()<.006 and np.abs(d).max()<2.3: print(z['nom'],co,'prof',A,'long',B,'glisse',g,'ecart %.1f %.1f'%(d.min(),d.max()));break
                else: continue
                break
