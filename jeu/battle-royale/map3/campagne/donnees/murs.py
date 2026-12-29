"""murs.py : 10 vrais murs aveugles en ville pour les affiches (mur lisse de 2,4 x 3,6 m, degage devant) -> murs.json"""
from sol_ca import *
import os,bpy;from mathutils.bvhtree import BVHTree;from scipy.spatial import cKDTree as KT
P=D+'essai/etat/pret/';C=json.load(open(P+'m2_carte.json'));PQ=json.load(open(P+'m2_paquets.json'));H,_=lis_sol(P+'m2_sol.bin.gz',C);V=('VERTIGE','CENT-MARCHES','GARE-MINUIT','DERNIER-RANG','BONNE-AFFAIRE','SANG-FROID','PORT-ROUILLE','BRAISE-NOIRE')
B_=[b for b in C['bat'] if b['n'].startswith('entrepot_') and b['lieu'] in V and 'sol' not in b['n']];OB=KT(np.array([q[:2] for n,l in C['inst'].items() if not n.startswith(('entrepot_','herbe','ca_')) for q in l]));M={}
def bvh(n):
    if n not in M:
        f=next((k for k in PQ.get(n,[]) if os.path.exists(P+k+'.json')),None)
        if not f: M[n]=None;return
        j=json.load(open(P+f+'.json'));b=open(P+f+'.bin','rb').read();T=[];K=[]
        for p in j['assets'][n]['parts']['near']:
            q=np.frombuffer(b,'<u2',p['n']*4,p['p']).reshape(-1,4)[:,:3]/65535*np.array(p['sz'])+np.array(p['mn']);x=np.frombuffer(b,'<u4' if p['w'] else '<u2',p['i'],p['x']).astype(int).reshape(-1,3);T.append(q[x]);K+=[p['m']]*len(x)
        T=np.concatenate(T);M[n]=(BVHTree.FromPolygons(T.reshape(-1,3).tolist(),np.arange(len(T)*3).reshape(-1,3).tolist(),all_triangles=True),T,K)
    return M[n]
L=[]
for b in B_:
    m=bvh(b['n'])
    if not m: continue
    t,T,K=m;n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);a=np.linalg.norm(n,axis=1)/2;w=(a>1.5)&(abs(n[:,2])<.02*a);pl={}
    for i in np.nonzero(w)[0]: u=n[i]/a[i]/2;k=(round(float(u[0]),2),round(float(u[1]),2),round(float(u@T[i,0]),1));pl.setdefault(k,[0.,[]]);pl[k][0]+=a[i];pl[k][1].append(i)
    g=math.radians(b['tour']);c_,s_=math.cos(g),math.sin(g);W=lambda q:(b['x']+q[0]*c_-q[1]*s_,b['y']+q[0]*s_+q[1]*c_)
    for (nx,ny,d0),(ar,I) in sorted(pl.items(),key=lambda q:-q[1][0])[:14]:
        if ar<14: continue
        nn=np.array([nx,ny,0.]);nn/=np.linalg.norm(nn);r=np.array([-nn[1],nn[0],0]);Q=T[I].reshape(-1,3);d=float(np.median(Q@nn));s0,s1=(Q@r).min(),(Q@r).max()
        for s in np.arange(s0+1.6,s1-1.5,.7):
            c=nn*d+r*s;x,y=W(c+nn*1.);z=haut(H,x,y)-b['z'];zb=z+1.0
            if abs(z)>1.2: continue
            de=[];mt=set()
            for e in np.linspace(-1.25,1.25,9):
                for h in np.linspace(-.1,3.55,11):
                    o=c+r*e+nn*2.5+np.array([0,0,zb+h]);q=t.ray_cast(tuple(o),tuple(-nn),3.2)
                    if q[0] is None: de=None;break
                    de.append(q[3]);mt.add(K[q[2]])
                if de is None: break
            if de is None or max(de)-min(de)>.03 or len(mt)>1 or any(k in x_ for x_ in mt for k in('verre','glass','porte','signes','affiche')): continue
            if OB.query((x+0,y+0))[0]<1.7: continue
            o=c+nn*1.2+np.array([0,0,zb+1.5])
            if t.ray_cast(tuple(o),(0,0,1),60.)[0] is not None or t.ray_cast(tuple(o),tuple(nn),7.)[0] is not None or t.ray_cast(tuple(o),tuple(r),2.)[0] is not None or t.ray_cast(tuple(o),tuple(-r),2.)[0] is not None: continue      # really out of doors
            wn=np.array([nn[0]*c_-nn[1]*s_,nn[0]*s_+nn[1]*c_]);p=np.array(W(c));L.append(dict(p=p,n=wn,z=b['z']+zb,av=2.5-min(de),lieu=b['lieu'],bat=b['n'],long=float(s1-s0),h=z));break
print('murs aveugles',len(L),{l:sum(1 for q in L if q['lieu']==l) for l in V})
def bouche(q):
    for b in B_:
        if b['n']==q['bat'] or math.hypot(b['x']-q['p'][0],b['y']-q['p'][1])>45 or not bvh(b['n']): continue
        g=math.radians(-b['tour']);R=lambda v:(v[0]*math.cos(g)-v[1]*math.sin(g),v[0]*math.sin(g)+v[1]*math.cos(g));o=R(q['p']+q['n']*.3-np.array([b['x'],b['y']]));v=R(q['n'])
        if bvh(b['n'])[0].ray_cast((*o,q['z']+1.6-b['z']),(*v,0),5.)[0] is not None: return True
O=[];CAS=json.load(open(D+'donnees/cases.json'))['ville']
L.sort(key=lambda q:V.index(q['lieu']) if q['lieu'] in V[:4] else 9)
for tour in(3,9):
    for q in L:
        if len(O)>=10: break
        if any(math.dist(q['p'],o['p'])<38 for o in O) or sum(o['lieu']==q['lieu'] for o in O)>=tour or bouche(q): continue
        O.append(q)
json.dump([dict(objet='ca_affiche_mur_%d'%i,affiche=CAS[i],x=round(float(q['p'][0]+q['n'][0]*q['av']),3),y=round(float(q['p'][1]+q['n'][1]*q['av']),3),z=round(float(q['z']),3),tour=round(math.degrees(math.atan2(q['n'][0],-q['n'][1]))%360,1),lieu=q['lieu'],batiment=q['bat']) for i,q in enumerate(O)],open(D+'donnees/murs.json','w'),ensure_ascii=False,indent=0);print(len(O),'affiches',[(q['lieu'],q['bat'][9:24],round(q['h'],2)) for q in O])
