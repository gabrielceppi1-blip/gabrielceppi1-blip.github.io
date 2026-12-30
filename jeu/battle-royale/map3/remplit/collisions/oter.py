"""oter.py <pret> <data> : pose les reparations de l'equipe collisions sur une map posee. A lancer AVANT donnees3 (juste apres « remplissage » / « vehicules » dans final/pose_lieux.py) : donnees3 recopie les solides dans les paquets du jeu. Relancable.
 1. a_oter.json [modele,x,y,raison] : objet enterre a z=-500 (jamais efface : les rangs servent ailleurs) ; fils_oter.json [x1,y1,x2,y2] : travee otee de PL.fils
 2. cols.json (solide remplace : boites, ou version de loin du modele) et ajouts.json (boites en plus), baies.json (portes ouvertes a percer) : ecrits a la fin du .bin du kit ; refuse si le modele a change de taille
 2b. retailles.json {modele:{taille,n0,ote,plus}} (chasse3) : sur le solide obtenu, triangles sans rien de visible retires, faces visibles sans solide ajoutees
 3. m2_murs.json : les vieux murs en travers des vehicules retournes (TOURNES) sont retires : le jeu prend alors ceux du kit"""
import sys,os,json,math,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/';P=sys.argv[1].rstrip('/')+'/';D=sys.argv[2].rstrip('/')+'/'
L=lambda f,d=None:json.load(open(f,encoding='utf8')) if os.path.exists(f) else d
def ecris(f,o):
    with open(f+'.tmp','w',encoding='utf8') as h: json.dump(o,h,ensure_ascii=False,separators=(',',':'))
    os.replace(f+'.tmp',f)
TOURNES=('fourgon','break_bleu','auto2_berline_epave','auto2_citadine_epave','barriere_levante')
F_=np.array([[0,2,1],[0,3,2],[4,5,6],[4,6,7],[0,1,5],[0,5,4],[1,2,6],[1,6,5],[2,3,7],[2,7,6],[3,0,4],[3,4,7]])
def tris(B): return np.concatenate([np.array([[a,c,e],[b,c,e],[b,d,e],[a,d,e],[a,c,f],[b,c,f],[b,d,f],[a,d,f]],float)[F_] for a,b,c,d,e,f in B]) if B else np.zeros((0,3,3))
def objets():
    C=L(P+'m2_carte.json');PL=L(D+'m2_placements.json');A=L(ICI+'a_oter.json',[]);F=L(ICI+'fils_oter.json',[]);vus=set()
    for i,(m,x,y,*_) in enumerate(A):
        for I in(C['inst'],PL.get('inst',{})):
            q=[q for q in I.get(m) or [] if isinstance(q,list) and math.hypot(q[0]-x,q[1]-y)<.3]
            if not q or any(e[2]<-100 for e in q): vus|={i} if q else set();continue      # deja fait ; deux au meme endroit : un seul part
            min(q,key=lambda e:math.hypot(e[0]-x,e[1]-y))[2]=-500.;vus.add(i)
    for m,*q in L(ICI+'a_poser.json',[]):      # objet qui manque la ou son solide est deja
        for I in(C['inst'],PL.get('inst',{})):
            if m in I and not any(math.hypot(e[0]-q[0],e[1]-q[1])<.1 for e in I[m]): I[m].append(q)
    n=len(PL.get('fils',[]));PL['fils']=[t for t in PL.get('fils',[]) if not any(math.dist(t[0][:2],f[:2])+math.dist(t[1][:2],f[2:4])<1 for f in F)]
    ecris(P+'m2_carte.json',C);ecris(D+'m2_placements.json',PL);print('objets enterres',len(vus),'sur',len(A),'; travees otees',n-len(PL['fils']))
def coupe(P,k,s,v):      # garde le cote s*(p[k]-v)>=0 d'un polygone
    O=[]
    for a,b in zip(P,P[1:]+P[:1]):
        da,db=s*(a[k]-v),s*(b[k]-v)
        if da>=0: O.append(a)
        if (da>0)!=(db>0) and abs(da-db)>1e-9: O.append(a+(b-a)*(da/(da-db)))
    return O
def rabat(a,B,L):      # [x0,x1,y0,y1,z0,z1,axe,valeur] : les points dessines de la boite sont ramenes a cette valeur : un long morceau (lisse de cloture) s'arrete la
    for bo in L:
        for k in [k for l in a['parts'].values() for k in l if k.get('n')]:
            lg=(k['r']-k['p'])//k['n'];q=np.frombuffer(bytes(B[k['p']:k['p']+k['n']*lg]),'<f4' if lg==12 else '<u2').reshape(k['n'],-1).copy();v=q[:,:3].astype(float) if lg==12 else q[:,:3]/65535.*np.array(k['sz'])+np.array(k['mn'])
            g=((v>[bo[0],bo[2],bo[4]])&(v<[bo[1],bo[3],bo[5]])).all(1);x=int(bo[6]);q[g,x]=bo[7] if lg==12 else round(max(0,min(1,(bo[7]-k['mn'][x])/k['sz'][x]))*65535);B[k['p']:k['p']+k['n']*lg]=q.tobytes()
def creuse(T,b):      # retire des triangles ce qui est dans la boite [x0,x1,y0,y1,z0,z1]
    N=[]
    for t in T:
        if any(t[:,k].max()<=b[2*k]+1e-6 or t[:,k].min()>=b[2*k+1]-1e-6 for k in range(3)): N.append(t);continue
        P=list(t)
        for k in range(3):
            for s,v in((1,b[2*k]),(-1,b[2*k+1])):
                g=coupe(P,k,-s,v);P=coupe(P,k,s,v)
                N+=[x for x in(np.array([g[0],g[i],g[i+1]]) for i in range(1,len(g)-1)) if np.linalg.norm(np.cross(x[1]-x[0],x[2]-x[0]))>1e-5]
    return np.array(N)
def solides():
    BA=L(ICI+'baies.json',{});R=L(ICI+'cols.json',{});J_=L(ICI+'ajouts.json',{});RT=L(ICI+'retailles.json',{});ou={};PQ=L(P+'m2_paquets.json',{})
    for f in sorted(os.listdir(P)):
        if f.endswith('.json') and os.path.exists(P+f[:-5]+'.bin'):
            j=L(P+f);B=None
            if not isinstance(j,dict) or 'assets' not in j: continue
            for n,a in j['assets'].items():
                r,p,ba,rt=R.get(n),J_.get(n),BA.get(n),RT.get(n)
                if not r and not ba and not rt and not (p and (p['boites'] or p.get('ote'))) or PQ.get(n,[f[:-5]])[0]!=f[:-5]: continue
                if (r or p or ba or rt).get('taille')!=a.get('taille'): ou.setdefault('CHANGE, laisse',[]).append(n);continue
                if B is None: B=bytearray(open(P+f[:-5]+'.bin','rb').read())
                c0=a.get('col_avant') or a.get('col') or {'n':0,'p':0};a['col_avant']=c0
                for x,y,z in (ba or {}).get('lampes',[]):      # lanterne dessinee devant une porte coulissante : triangles aplatis, lumiere retiree
                    a['lamps']=[l for l in a['lamps'] if math.dist(l[:3],(x,y,z))>.5]
                    for k in a['parts']['near']:
                        lg=(k['r']-k['p'])//k['n'];q=np.frombuffer(bytes(B[k['p']:k['p']+k['n']*lg]),'<u2').reshape(-1,lg//2)[:,:3]/65535.*np.array(k['sz'])+np.array(k['mn']);w='<u4' if k['w'] else '<u2';i=np.frombuffer(bytes(B[k['x']:k['x']+k['i']*(4 if k['w'] else 2)]),w).reshape(-1,3).copy()
                        g=(abs(q[i]-[x,y,z])<[.45,.45,.6]).all((1,2));i[g]=i[g][:,:1];B[k['x']:k['x']+i.size*i.itemsize]=i.tobytes()
                for bo in (ba or {}).get('efface',[]):      # morceau dessine qui n'a plus sa place (cloture sur les rails) : triangles aplatis a toutes les distances ; son solide part par « boites »
                    for k in [k for l in a['parts'].values() for k in l if k.get('i')]:
                        lg=(k['r']-k['p'])//k['n'];q=np.frombuffer(bytes(B[k['p']:k['p']+k['n']*lg]),'<f4').reshape(-1,3).astype(float) if lg==12 else np.frombuffer(bytes(B[k['p']:k['p']+k['n']*lg]),'<u2').reshape(-1,lg//2)[:,:3]/65535.*np.array(k['sz'])+np.array(k['mn']);w='<u4' if k['w'] else '<u2';i=np.frombuffer(bytes(B[k['x']:k['x']+k['i']*(4 if k['w'] else 2)]),w).reshape(-1,3).copy()
                        g=((q[i]>[bo[0],bo[2],bo[4]])&(q[i]<[bo[1],bo[3],bo[5]])).all((1,2));i[g]=i[g][:,:1];B[k['x']:k['x']+i.size*i.itemsize]=i.tobytes()
                rabat(a,B,(ba or {}).get('rabat',[]))
                if r and 'lod' in r:
                    O=[]
                    for k in a['parts'][r['lod']]:
                        lg=(k['r']-k['p'])//k['n'];b=bytes(B[k['p']:k['p']+k['n']*lg]);q=np.frombuffer(b,'<f4').reshape(-1,3).astype(float) if lg==12 else np.frombuffer(b,'<u2').reshape(-1,lg//2)[:,:3]/65535.*np.array(k['sz'])+np.array(k['mn'])
                        i=np.frombuffer(bytes(B[k['x']:k['x']+k['i']*(4 if k['w'] else 2)]),'<u4' if k['w'] else '<u2');O.append(q[i].reshape(-1,3,3))
                    T=np.concatenate(O);no=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);l=np.linalg.norm(no,axis=1);T=T[l>1e-7];no=no[l>1e-7]/l[l>1e-7][:,None];T=np.concatenate([T,T[no[:,2]<-.55][:,::-1]])      # un plancher tourne vers le bas ne porterait personne
                elif r: T=tris(r['boites'])
                else:
                    p=p or {'boites':[]};T=np.frombuffer(bytes(B[c0['p']:c0['p']+c0['n']*36]),'<f4').reshape(-1,3,3);T=np.concatenate([np.delete(T,p['ote'],0) if p.get('ote') and p.get('n0')==len(T) else T,tris(p['boites'])])
                for b in (ba or {}).get('boites',[]): T=creuse(T,b)      # grandes portes ouvertes que le solide fermait
                if rt and rt['n0']==len(T): T=np.concatenate([np.delete(T,rt['ote'],0),np.array(rt['plus'],float).reshape(-1,3,3)])
                elif rt: ou.setdefault('CHANGE, laisse',[]).append(n+' retaille')
                t=T.astype('<f4').tobytes();c1=a.get('col') or {}
                if c1.get('n')==len(T) and bytes(B[c1['p']:c1['p']+len(t)])==t: ou.setdefault('deja',[]).append(n);continue
                while len(B)%8: B.append(0)
                a['col']={'n':len(T),'p':len(B)};B+=t;ou.setdefault('refait' if r else 'complete',[]).append(n)
            if B is not None:
                with open(P+f[:-5]+'.bin.tmp','wb') as h: h.write(B)
                os.replace(P+f[:-5]+'.bin.tmp',P+f[:-5]+'.bin');ecris(P+f,j)
    print('solides',{k:len(v) for k,v in ou.items()},'laisses',ou.get('CHANGE, laisse',[])[:8],'introuvables',[n for n in [*R,*J_] if (R.get(n) or J_[n].get('boites')) and not any(n in v for v in ou.values())][:8])
    f=D+'m2_murs.json';M=L(f)
    if M: k=[n for n in TOURNES if M.pop(n,None)];ecris(f,M);print('vieux murs retires',k)
def cables():      # portees de ligne qui passent dans un batiment : leurs triangles sont aplatis (rien ne bouge dans le fichier)
    import gzip;K=L(ICI+'cables_oter.json',[]);f=P+'m2_voies.bin.gz'
    if not K or not os.path.exists(f): return
    B=bytearray(gzip.open(f).read());k=0
    for v in L(P+'m2_voies.json'):
        if v['n'].split()[0]!='cable' or not v['nv']: continue
        q=np.frombuffer(bytes(B[v['p']:v['p']+v['nv']*6]),'<u2').reshape(-1,3)/65535.*np.array(v['sz'])+np.array(v['mn']);i=np.frombuffer(bytes(B[v['x']:v['x']+v['ni']*2]),'<u2').reshape(-1,3).copy();T=np.stack([q[:,0],-q[:,2]],-1)[i];m=np.zeros(len(i),bool)
        for x0,y0,x1,y1 in K:
            u=np.array([x1-x0,y1-y0]);n=np.linalg.norm(u);u=u/n;r=T-np.array([x0,y0]);h=r@u;e=np.abs(r[...,0]*u[1]-r[...,1]*u[0]);m|=((h>-.5)&(h<n+.5)&(e<7)).all(1)
        m&=(i[:,0]!=i[:,1]);i[m]=i[m][:,:1];k+=int(m.sum());B[v['x']:v['x']+v['ni']*2]=i.tobytes()
    if k:
        with gzip.GzipFile(f+'.tmp','wb',9,mtime=0) as h: h.write(bytes(B))
        os.replace(f+'.tmp',f)
    print('cables : portees',len(K),'triangles aplatis',k)
if __name__=='__main__':
    t=np.array([[0,0,0],[4,0,0],[0,0,4]],float);r=creuse([t],[1,2,-1,1,0,1]);assert abs(sum(np.linalg.norm(np.cross(x[1]-x[0],x[2]-x[0]))/2 for x in r)-7)<1e-6      # un trou de 1 m2 dans un triangle de 8
    objets();cables();solides()
