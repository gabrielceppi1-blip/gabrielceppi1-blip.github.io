"""verif.py i n [poses.json] : chaque meuble de vie4 (et des pieces de l'equipe batiments) contre ce qui se VOIT (triangles visibles, pas les collisions) -> f_i.json [[source,batiment,q,type,lot,rang dans le lot,objet,{faute:detail}]]"""
import sys;A5=sys.argv[:];sys.argv=[A5[0],'0','1']+A5[3:4]
from voir import *
from numba import njit
VERRE={m for m,d in MA.items() if d.get('verre')}
@njit(cache=True)
def aire(T,lo,hi):
    """aire des triangles dans la boite (decoupe exacte)"""
    s=0.;P=np.zeros((16,3));Q=np.zeros((16,3))
    for t in range(len(T)):
        n=3;P[:3]=T[t]
        for ax in range(3):
            for g in(0,1):
                k=0
                for i in range(n):
                    a=P[i].copy();b=P[(i+1)%n].copy();da=(a[ax]-lo[ax]) if g==0 else hi[ax]-a[ax];db=(b[ax]-lo[ax]) if g==0 else hi[ax]-b[ax]
                    if da>=0: Q[k]=a;k+=1
                    if (da>=0)!=(db>=0): Q[k]=a+(b-a)*(da/(da-db));k+=1
                n=k;P[:n]=Q[:n]
                if n==0: break
            if n==0: break
        for i in range(1,n-1): u=P[i]-P[0];v=P[i+1]-P[0];s+=.5*((u[1]*v[2]-u[2]*v[1])**2+(u[2]*v[0]-u[0]*v[2])**2+(u[0]*v[1]-u[1]*v[0])**2)**.5
    return s
assert abs(aire(np.array([[[0,0,0],[2,0,0],[0,2,0.]]]),np.array([0,0,-1.]),np.array([1,1,1.]))-1)<1e-9
_v={}
def vis(n):
    """triangles visibles (opaques, verre) du modele"""
    if n not in _v:
        try: T=tris(n)
        except Exception: T=[]
        o=[t[...,:3] for d,t in T if not d.get('verre')];v=[t[...,:3] for d,t in T if d.get('verre')];_v[n]=[np.concatenate(k) if k else np.zeros((0,3,3)) for k in(o,v)]
    return _v[n]
def pres_(T,p,r): p=np.array(p,float);return T[((T.max(1)>p-r)&(T.min(1)<p+r)).all(1)]
def ray(T,p,d,R): return rayon_mur(np.ascontiguousarray(T),np.array(p,float),np.array(d,float),R) if len(T) else R
PLANTE=('nu_plante','nu_monstera','dt_plante','sf_m_plante','nu_pilea','rp_');NOSER=SERIE|{'x'}
GROS=[k for k in range(len(INST)) if not re.match('arbre|buisson|herbe',INST[k][0])];TG=cKDTree(XY[GROS]);MB={n:KIT[n][1].get('battants') or [] for n in C['inst'] if n in KIT}
BU=np.array([c[:3] for b in D['butin_m'].values() for c in b['coffres']+b['butin']]);TBU=cKDTree(BU[:,:2])
OTES=[]      # objets retires pendant la correction
def proche(L,n,p,r=.3): return any(x[0]==n and abs(x[1]-p[0])<r and abs(x[2]-p[1])<r and abs(x[3]-p[2])<.6 for x in L)
def contexte(m,q0):
    q=next((p for p in C['inst'].get(m,[]) if abs(p[0]-q0[0])<.1 and abs(p[1]-q0[1])<.1),None)
    if q is None: return None
    t=KIT[m][1]['taille'];cx,cy=monde((t[0]+t[3])/2,(t[1]+t[4])/2,q);ra=math.hypot(t[3]-t[0],t[4]-t[1])/2+3
    TO=[];TV_=[]
    for k in voisins(cx,cy,ra):
        n,p,_=INST[k]
        if RA[k]>4 or n.startswith('entrepot'):
            if re.match('arbre|buisson|herbe',n): continue
            a,b=vis(n);a=tourne(a,p);b=tourne(b,p);TO.append(a[((a.max(1)[:,:2]>[cx-ra,cy-ra])&(a.min(1)[:,:2]<[cx+ra,cy+ra])).all(1)]);TV_.append(b)
    TO=np.concatenate(TO);TV_=np.concatenate(TV_) if TV_ else np.zeros((0,3,3));BA_=[(*monde(*b.get('d',(b['x'],b['y'])),p),p[2]+b['z']) for k in voisins(cx,cy,ra) for p in[INST[k][1]] for b in MB.get(INST[k][0],[])]
    return q,(TO,TO.min(1),TO.max(1)),TV_,BA_
def lot5(X_,ob):
    """fautes de chaque objet d'un ensemble : [(rang, objet, {faute:detail})]"""
    q,(TO,TLO,THI),TV_,BA_=X_;R=[];princ=True
    for r_,a in enumerate(ob):
        n=a[0];f={};lo,hi=[np.array(v,float) for v in DI[n][:2]];p=a[1:5];c=np.array([*monde(*((lo+hi)[:2]/2),p),p[2]]);pc=c+[0,0,1.2];T=TO[(THI>pc-3.2).all(1)&(TLO<pc+3.2).all(1)];G=pres_(TV_,c+[0,0,1.2],3.2);g=math.radians(p[3]+DOS.get(n,90));d=np.array([math.cos(g),math.sin(g),0]);e=np.array([-d[1],d[0],0]);dep=abs((hi-lo)[:2]@np.abs([math.cos(math.radians(DOS.get(n,90))),math.sin(math.radians(DOS.get(n,90)))]));lar=(hi-lo)[:2].sum()-dep;h=hi[2]-lo[2]
        TF=T[(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0])@d)<0]      # seulement les faces tournees vers la piece : une vitrine vue de dedans n'en a pas
        if n.startswith(MURAL):
            z=p[2]+(lo[2]+hi[2])/2;r=[ray(T,c*[1,1,0]+[0,0,z]-d*(dep/2+.25)+e*lar*u+np.array([0,0,h*v]),d,2.)-dep-.25 for u,v in((0,0),(.4,.4),(-.4,.4),(.4,-.4),(-.4,-.4))];rf=[ray(TF,c*[1,1,0]+[0,0,z]-d*(dep/2+.25)+e*lar*u+np.array([0,0,h*v]),d,2.)-dep-.25 for u,v in((0,0),(.4,.4),(-.4,.4),(.4,-.4),(-.4,-.4))]
            if max(rf)>.13: f['flotte']=[round(x,2) for x in rf]
            if min(r)<-dep-.03: f['cache']=[round(x,2) for x in r]
            o=[k for k in TX.query_ball_point(c[:2],2.5) if RA[k]<4 and INST[k][0] in DI and not proche(ob+OTES,INST[k][0],INST[k][1]) and abs(INST[k][1][2]-a[3])<2.4]
        else:
            s=.8 if n.startswith(PLANTE) else 1.;mi=(lo+hi)/2;de=(hi-lo)/2*s-.05;bl,bh=mi-de,mi+de;bl[2]=lo[2]+.1;bh[2]=hi[2]-.04;ax={90:(bh,1,-.14),180:(bl,0,.14),0:(bh,0,-.14),270:(bl,1,.14)}[DOS.get(n,90)];ax[0][ax[1]]+=ax[2]      # le dos peut mordre dans une plinthe, un lambris, une rambarde
            if (bh>bl).all():
                X=aire(np.ascontiguousarray(loc(T,p)),bl,bh)
                if X>.02: f['dans_batiment']=round(float(X),2)
                for k in TX.query_ball_point(c[:2],4.5):
                    n2,p2,_=INST[k]
                    if RA[k]>4 or n2 not in KIT or n2.startswith('entrepot') or proche(ob+OTES,n2,p2): continue
                    if math.hypot(p2[0]-c[0],p2[1]-c[1])>RA[k]+math.hypot(*de[:2]) or abs(p2[2]-a[3])>3: continue
                    V=vis(n2)[0]
                    if len(V): X=aire(np.ascontiguousarray(loc(tourne(V,p2),p)),bl,bh);X>.02 and f.setdefault('dans_objet',[]).append([n2,round(float(X),2)])
            ap=not any(b!=a and b[3]<a[3]-.05 and math.hypot(b[1]-a[1],b[2]-a[2])<1.2 for b in ob)      # pose au sol
            if ap:
                s=[ray(T,c-d*k+e*w+[0,0,.3],[0,0,-1.],2.)-.3 for k in(0,dep*.35,-dep*.35) for w in(lar*.35,-lar*.35)]
                if min(s)>.06 or max(s)>.35: f['sol']=[round(x,2) for x in s]
            if princ and ap:
                top=ray(T,c+[0,0,h+.05],[0,0,1.],3.2)+h+.05;hs=[min(2.2,top-.35),min(2.6,top-.3),max(top-.3,1.5)];TG_=np.concatenate([T,G]);P0=c-d*(dep/2);u=dep+.6
                ha=[ray(TG_,P0+[0,0,x],d,u) for x in hs];ba=[ray(TF,P0+[0,0,x]+e*lar*w,d,u) for x in(.25,) for w in(-.3,0,.3)]
                if min(ha)>=u: f['pas_de_mur']=[round(x-dep,2) for x in ha]
                if min(ba)>=u: f['vitrine']=1
                dv=min(ray(T,c-d*(dep/2)+[0,0,min(.6,h*.6)]+e*lar*w,-d,1.) for w in(-.3,0,.3))
                if dv<.45 and n not in('cl_chaise',): f['bouche']=round(dv,2)
                zz=a[3]+min(2.2,top-.25);TZ_=TO[(TLO[:,2]<zz)&(THI[:,2]>zz)];w=[ray(T,c-d*(dep/2+.6)+[0,0,1.1],[math.cos(k*math.pi/12),math.sin(k*math.pi/12),0],25.) for k in range(24)];w2=[ray(TZ_,c-d*(dep/2+.6)+[0,0,min(2.2,top-.25)],[math.cos(k*math.pi/12),math.sin(k*math.pi/12),0],25.) for k in range(24)]
                f['_clos']=round(float(np.mean(np.array(w2)<25)),2);f['_large']=round(float(np.median(w2)),1);f['_haut']=round(top,1)
                princ=False
            for b in BA_:
                if abs(b[2]-a[3])<.8:
                    v=loc(np.array(b,float),p);x=np.maximum(np.maximum(lo[:2]-v[:2],v[:2]-hi[:2]),0)
                    if math.hypot(*x)<.75: f['porte']=round(math.hypot(*x),2)
            for k in TBU.query_ball_point(c[:2],2.5):
                if abs(BU[k,2]-a[3])<.9:
                    v=loc(BU[k],p);x=np.maximum(np.maximum(lo[:2]-v[:2],v[:2]-hi[:2]),0)
                    if math.hypot(*x)<.3: f['butin']=round(math.hypot(*x),2)
            if 'chaise' not in n and n not in('nu_etag_fer','nu_vestiaire','sf_m_lit','rp_lit_camp','sf_m_sieges','nu_chevet','gm_banc','cl_table','nu_table_r','ba_gueridon'):
                k=[INST[k][1] for k in TX.query_ball_point(c[:2],5.) if INST[k][0]==n and not proche(ob+OTES,n,INST[k][1]) and abs(INST[k][1][2]-a[3])<.5];k=[p_ for p_ in k if ray(T,[*c[:2],a[3]+1.9],np.array([p_[0]-c[0],p_[1]-c[1],0])/max(math.hypot(p_[0]-c[0],p_[1]-c[1]),.01),9.)>math.hypot(p_[0]-c[0],p_[1]-c[1])]
                if k: f['double']=round(min(math.hypot(p_[0]-c[0],p_[1]-c[1]) for p_ in k),1)
        R.append((r_,a,f))
    return R
def controle5(src,m,q0,L):
    X_=contexte(m,q0);return [] if X_ is None else [[src,m,[round(v,2) for v in X_[0][:2]],ty,[b[0] for b in ob],r_,a,f] for ty,ob in L for r_,a,f in lot5(X_,ob) if f]
def lots5():
    """{batiment:([ensembles vie4],[ensembles batiments])}"""
    LV={}
    TY={(n,*q[:2],o[0][0],round(o[0][1],2),round(o[0][2],2)):g.split()[1] for f in glob.glob(VI+'t_*.json') for n,q,g,o in json.load(open(f))[0]}
    for b,l in PJ:
        for g,o in l: LV.setdefault((b[0],*b[1:3]),([],[]))[0].append((TY.get((b[0],*b[1:3],o[0][0],round(o[0][1],2),round(o[0][2],2)),'?'),o))
    for f in glob.glob(S+'remplit/batiments/essai/tirage_*.json'):
        for n,q,g,o in json.load(open(f)):
            if g.startswith('piece') and all((round(a[1],1),round(a[2],1)) in {(round(p[0],1),round(p[1],1)) for p in C['inst'].get(a[0].split('@')[0],[]) if p[2]>-100} for a in o) and not any('@' in a[0] for a in o): LV.setdefault((n,*q[:2]),([],[]))[1].append((g.split()[1],o))
    return LV
if __name__=='__main__':
    LV=lots5()
    a,n=int(A5[1]),int(A5[2]);R=[];t=time.time();ks=sorted(LV)[a::n]
    for k in ks:
        for s in(0,1):
            try: R+=controle5('vb'[s],k[0],k[1:3],LV[k][s])
            except Exception as e: import traceback;traceback.print_exc(limit=-2);print(k)
    json.dump(R,open(I5+'f_%d.json'%a,'w'),default=float);K_=collections.Counter((r[0],x) for r in R for x in r[7]);print(a,len(ks),'bat',sum(len(o) for k in ks for _,o in LV[k][0]),sum(len(o) for k in ks for _,o in LV[k][1]),dict(K_),round(time.time()-t),'s')
