"""controle_st.py : repose tout en memoire et dit POURQUOI un objet est refuse ; liens de bots coupes -> liens_coupes.json ; portes, acces, appui au sol"""
import sys;from base_st import *;import pose_stations as M,table_st
X=Map(ICI+'essai/base',ICI+'essai/base');b0={n:len(l) for n,l in X.C['inst'].items()};H0=X.H.copy();a=M.pose(X);NM={'obj':R.OBJ,'eau':R.EAU,'lieu':R.LIEU,'route':R.ROUTE,'cime':R.CIME}
ref=[r for r in X.refus if len(r)==2];J=json.load(open(ICI+'sites_st.json'))
for s in J:
    for n,u,v,r,k in table_st.T[s['nom']]['obj']:
        m=next((q for q in n.split('|') if q in X.DI),n)
        if (s['nom'],m) not in ref or k.get('sur'): continue
        x,y=rep(s['x'],s['y'],s['cap'],u,v);p=a.monde(m,x,y,s['cap']+r,.15);i,j=a.ij(p);g=a.G[j,i];h=a.sols(p);q=[o for o in X.neufs if math.hypot(o[0]-x,o[1]-y)<.4 and o[3]==m]
        if not q: print(s['nom'][11:],m,(u,v),{c:round(float(((g&b)!=0).mean()),2) for c,b in NM.items() if (g&b).any()},'denivele %.2f'%(h.max()-h.min()),'sol %.1f eau %.1f'%(h.mean(),X.E[int(1280-y),int(x+1280)]),[(o[3],round(math.hypot(o[0]-x,o[1]-y),1)) for o in X.O+X.neufs if math.hypot(o[0]-x,o[1]-y)<min(o[2],9)+1.5 and o[3]!=m and not o[3].startswith(VEG)][:4])
# bots : quels liens passent dans nos objets
B=json.load(open(ICI+'essai/pret/m2_jeu.json'))['bots'];Pt=np.array([q[:2] for q in B['points']]);K=np.array([k[:2] for k in B['liens']]);T=[]
for x,y,r,n in X.neufs:
    if n not in X.DI or X.DI[n][1][2]<.42: continue
    for n_ in [X.C['inst'][n]]:
        for q in n_[b0.get(n,0):]:
            if abs(q[0]-x)<.01 and abs(q[1]-y)<.01: T.append(a.monde(n,q[0],q[1],q[3],.1)[:, :2])
T=cKDTree(np.concatenate(T));co=[]
for i,(p,q) in enumerate(K):
    A,B_=Pt[p],Pt[q]
    if min(math.hypot(*(A-[s['x'],s['y']])) for s in J)>75: continue
    l=np.linspace(A,B_,max(2,int(math.dist(A,B_)/.3)))
    if T.query(l)[0].min()<.3: co.append([i,int(p),int(q),*A.round(1).tolist(),*B_.round(1).tolist()])
pc=[int(i) for i in np.nonzero(T.query(Pt)[0]<.4)[0]];json.dump(dict(liens=co,points=pc),open(ICI+'liens_coupes.json','w'));print('liens de bots coupes',len(co),'points dans un objet',len(pc),'liens en tout pres des stations',sum(min(math.hypot(*(Pt[p]-[s['x'],s['y']])) for s in J)<=75 for p,_ in K))

# ce qui etait deja la et dont le sol a bouge ; ce qui sort du cercle ; ce qui flotte (coins du dessous contre le sol)
D=json.load(open(ICI+'cours.json'));sol0=lambda x,y:float(H0[int(round(1280-y)),int(round(x+1280))]);bg=[]
for n,l in list(X.C['inst'].items())+[('bat '+q['n'],[[q['x'],q['y'],q['z']]]) for q in X.C['bat']]+[('coffre',X.C['coffres']),('panneau',[q[1:] for q in X.C['panneaux']])]:
    for i,q in enumerate(l):
        if q[2]<-100 or i>=b0.get(n,9**9) or n.startswith('bat ') and any(n[4:]==o[3] and math.hypot(o[0]-q[0],o[1]-q[1])<.1 for o in X.neufs) or min(math.hypot(q[0]-s['x'],q[1]-s['y']) for s in J)>60: continue
        d=X.sol(q[0],q[1])-sol0(q[0],q[1])
        if abs(d)>.12: bg.append((n,round(q[0]),round(q[1]),round(d,2)))
print('deja la, sol bouge :',len(bg),bg[:14]);print('hors du cercle',[o[3] for o in X.neufs if math.hypot(o[0]-JX,o[1]-JY)>JR]);fl=[]
for n,l in X.C['inst'].items():
    if n not in X.DI or n.startswith('entrepot'): continue
    for q in l[b0.get(n,0):]:
        h=a.sols(a.monde(n,q[0],q[1],q[3]))-(q[2]+(0 if n.startswith(('gu_bache','rp_fum')) else X.DI[n][0][2]))
        if h.max()<-.06 or h.min()<-.35 or h.max()>.45: fl.append((n,round(q[0]),round(q[1]),round(float(h.min()),2),round(float(h.max()),2)))
print('appui douteux',fl)
for s in J: print(s['nom'],len([o for o in X.neufs if math.hypot(o[0]-s['x'],o[1]-s['y'])<45]),end=' ; ')
