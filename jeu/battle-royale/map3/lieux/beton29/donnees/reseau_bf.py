"""reseau_bf.py : les palissades pleines du chantier. Chaque lot est ferme ; on passe par des portes de 3,6 m (6,6 m pour les engins), chacune avec un ecran derriere (chicane). [sorte, points (u, v), portes [(distance depuis le debut, largeur, cote de l'ecran)]]"""
import math,os,json,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/'
P,VE,BE='palis','vert','beton'
LIGNES=[
 # --- lots de l'ouest
 [P,[(-60,-71),(-60,-34)],[(17,3.6,1)]],[P,[(-60,-34),(-60,8)],[(17,6.6,-1),(33,3.6,1)]],[P,[(-60,8),(-60,63)],[(11,3.6,-1),(27,3.6,1),(43,3.6,-1)]],
 [VE,[(-92,36),(-60,36)],[(9,3.6,1)]],[VE,[(-92,14),(-60,14)],[(27,3.6,-1)]],[VE,[(-91,-11.6),(-60,-11.6)],[(8,3.6,1)]],[VE,[(-92,-33.4),(-60,-33.4)],[(14,3.6,-1)]],[VE,[(-91,-51),(-60,-51)],[(10,3.6,1)]],
 [BE,[(-94.5,-17.6),(-67,-17.6)],[]],[BE,[(-94.5,-27.2),(-67,-27.2)],[]],[BE,[(-91,-27),(-91,-21.6)],[]],[BE,[(-83,-23.4),(-83,-17.8)],[]],[P,[(-93.2,48),(-93.2,57.6),(-95.6,62),(-98.4,65.6)],[]],
 [BE,[(-59.6,-29),(-43.6,-29)],[(6,3.6,1)]],
 # --- autour de la tour et de la grue
 [BE,[(-59.5,19),(-55.4,19)],[]],[P,[(-40,34.6),(-40,63)],[(12,3.6,1)]],[BE,[(-28.6,29),(-26.6,39),(-15.6,41.4)],[(6.4,3.6,1)]],[BE,[(-38,6.2),(-38,-14)],[(10,6.6,1)]],
 [BE,[(-41,-14),(1.6,-13.6)],[(8,3.6,1),(32,3.6,1)]],[BE,[(-.8,-13.4),(-.6,16.2)],[(5,6.6,1),(20,3.6,-1)]],[BE,[(-.6,16.2),(18,16.8),(40.8,16.6)],[(5,3.6,1),(27,3.6,1)]],[P,[(-27,6),(-19.6,6.6)],[]],[P,[(-8.4,9.4),(-8.6,23.4)],[]],
 [BE,[(-19,-13.2),(-19,-3.6)],[]],[VE,[(60,-10),(60,16.6)],[(15,3.6,1)]],[P,[(-12,44.6),(-12,64.6)],[(9,3.6,-1)]],
 [VE,[(24,-15.6),(24,-5)],[]],[VE,[(20,16.4),(20,8)],[]],
 # --- nord
 [P,[(7,44),(7.6,69),(10.6,77)],[(12,3.6,-1)]],[VE,[(8,33.4),(40.6,31.6)],[(24,3.6,1)]],[VE,[(8,55),(41,54.4)],[(16.5,3.6,1)]],[P,[(41,-9),(41,56)],[(15,3.6,-1),(51,3.6,1)]],[P,[(41,56),(42,97)],[(14,3.6,1)]],[VE,[(14,78.6),(41.6,77.4)],[(8,3.6,1)]],
 [P,[(12,4.6),(27,2.4)],[]],
 # --- centrale, tranchee
 [BE,[(2.4,-43.6),(2.4,-14)],[(8,3.6,1),(22,3.6,-1)]],[P,[(8.6,-15.6),(37,-16.2)],[(16,6.6,-1)]],[P,[(-59.6,-44.4),(37,-44.4)],[(12,3.6,-1),(38,3.6,-1),(70,3.6,1),(86,3.6,1)]],[P,[(-43.4,-43.6),(-43.4,-16)],[(6,3.6,1),(18,3.6,-1)]],
 [VE,[(-36.4,-71.4),(-36.4,-45)],[(17,3.6,1)]],[VE,[(-7,-71.4),(-7,-45)],[(7.7,5.,0)]],[VE,[(14.4,-71.4),(14.4,-45)],[(15.,5.,-1)]],
 # --- est
 [P,[(41.6,13.6),(60,17.4),(80,21.8),(100,26.6),(118,30)],[(9,3.6,1),(28,3.6,-1),(52,3.6,1)]],[VE,[(79,-9),(79,20)],[(18,3.6,1)]],[VE,[(98,-10),(98,20)],[(8,3.6,1)]],[P,[(79,21),(79.6,90)],[(9,3.6,1),(33,3.6,-1),(54,3.6,1)]],[VE,[(41.6,43.8),(56,45.4),(70,51),(79,56)],[(26,3.6,1)]],[VE,[(79.4,43),(120,42)],[(16,3.6,-1)]],[VE,[(42,74.6),(79,73.4)],[(12,3.6,1)]],[VE,[(100,43),(101,84)],[(26,3.6,1)]],
]
def cloture(G,L_,dr):
    """the fence along the road, 6.6 m inside it, closed, a gate every 42 m"""
    out=[]
    for r in G['routes']:
        Q=np.array([L_(*p[:2]) for p in (r['pts'] if isinstance(r,dict) else r)])
        if np.hypot(Q[:,0]+20,Q[:,1]).min()>115 or len(Q)<20: continue
        cen=np.array([-20.,0.]);n_=[]
        for i in range(0,len(Q)):
            t=Q[min(i+1,len(Q)-1)]-Q[max(0,i-1)];t=t/np.linalg.norm(t);n=np.array([-t[1],t[0]]);n=n if n@(cen-Q[i])>0 else -n
            if Q[i][0]>47: n=np.array([-t[1],t[0]]);n=n if n[1]>0 else -n
            n_.append(Q[i]+n*4.55)
        out.append([P,[tuple(map(float,q)) for q in n_[::2]],'auto'])
    return out
def segments(lignes,cote_ouest=1):
    """-> list of (sort, cu, cv, angle, index in line, 'mur' or 'ecran')"""
    O=[];R=np.random.default_rng(4)
    for il,(s,Q,po) in enumerate(lignes):
        Q=np.array(Q,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(Q,axis=0).T))];T=d[-1];f=lambda x:np.array([np.interp(x,d,Q[:,0]),np.interp(x,d,Q[:,1])])
        if po=='auto': po=[(x,6.6 if k%3==1 else 3.6,1) for k,x in enumerate(np.arange(22,T-12,41.)) if f(x)[0]>-56];xs=np.arange(0,T,.5);w_=[x for x in xs if f(x)[0]<-90 and abs(f(x)[1]+22)<3.4];po=sorted(po+([(w_[0],6.8,0)] if w_ else []))      # a l'ouest la route domine de 7 a 12 m : une seule entree, la rampe
        w=4.95 if s==BE else 4.05;bo=[0.]
        for x,l,c in po: bo+=[x,x+l]
        bo.append(T)
        for a,b in zip(bo[::2],bo[1::2]):
            if b-a<1.2: continue
            n=max(1,int(math.ceil((b-a)/w-.12)));st=(b-a)/n
            for k in range(n):
                m=a+(k+.5)*st;p,q=f(max(0,m-st/2)),f(min(T,m+st/2));t=(q-p)/(np.linalg.norm(q-p)+1e-9);c=(p+q)/2+np.array([-t[1],t[0]])*(.05 if k%2 else -.05);O.append((s,float(c[0]),float(c[1]),math.degrees(math.atan2(t[1],t[0]))+float(R.uniform(-.8,.8)),il*31+k,'mur'))
        for x,l,c in po:
            if not c: continue
            p,q=f(x),f(x+l);t=(q-p)/np.linalg.norm(q-p);n=np.array([-t[1],t[0]])*c;m=(p+q)/2+n*(3.3 if l<4 else 6.2);k_=2 if l<5 else 3;e=VE if s==BE else BE if (il+int(x))%2 else s;W=4.95 if e==BE else 4.05
            for k in range(k_): c_=m+t*(k-(k_-1)/2)*W;O.append((e,float(c_[0]),float(c_[1]),math.degrees(math.atan2(t[1],t[0]))+(180 if c>0 else 0)+float(R.uniform(-2,2)),il*31+k,'ecran'))
    return O
NOMS={P:['bf_palis']*6+['bf_palis_nom']+['bf_palis']*4,VE:['bf_palis_vert'],BE:['bf_mur_l','bf_mur_l2','bf_mur_l']}
def objets(G,L_,dedans,pb,dr,occupe):
    """pieces ready to be laid, without those which touch a building, the road, or something laid by hand"""
    O=[]
    for s,u,v,a,k,g in segments(cloture(G,L_,dr)+LIGNES):
        if not dedans(u,v) or dr(u,v)<4.1: continue
        l=1.7 if s!=BE else 2.1;c,z=math.cos(math.radians(a)),math.sin(math.radians(a))
        if min(pb(u+x*c,v+x*z) for x in(-l,0,l))<(.25 if g=='mur' else 1.4): continue
        if occupe(u,v,a,l): O.append((None,u,v,None,a));continue
        if g=='ecran' and any(e[0] and math.hypot(e[1]-u,e[2]-v)<2.3 for e in O): continue
        N=NOMS[s];O.append((N[k%len(N)],round(u,2),round(v,2),None,round(a,1)))
    if os.path.exists(ICI+'plus_bf.json'):
        for n,u,v,a in json.load(open(ICI+'plus_bf.json')): O.append((n,u,v,None,a))
    return O
