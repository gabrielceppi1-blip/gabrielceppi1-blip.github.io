"""places_cab.py -> cabanons.json : 14 places de cabanon en campagne, face a une petite route a 8-24 m, plates, sentier droit de moins de 11 %, loin des lieux et entre elles"""
from base import *
from scipy.ndimage import distance_transform_edt as edt,uniform_filter as uf
if __name__=='__main__':
    X=Map('avant/pret','avant/data');O=occupe(X);dur=O[0]|O[2]|O[3]
    for c in json.load(open('cours.json')): i=Image.new('L',(N,N));ImageDraw.Draw(i).polygon([(x+R_,R_-y) for x,y in c['pts']],fill=1);dur|=np.array(i)>0
    ba=np.zeros((N,N),bool)
    for n,l in X.C['inst'].items():
        if n.startswith(('entrepot','bf_','rp_tente')):
            for q in l:
                if q[2]>-100: ba[int(R_-q[1]),int(q[0]+R_)]=1
    DB=edt(~ba);ED=edt(~dur);vg=uf(O[1].astype('f4'),45);bp=cKDTree([p[:2] for p in X.PL['bots']['points']]);from tables_suite_ch import ACCIDENTS;AC=[a[1:3] for a in ACCIDENTS];K=[]
    for w in X.W:
        if w['nom'] in('RAIL','autoroute') or w['nom'].startswith('entree') or w.get('rail'): continue
        P=np.array([(p[0],-p[1]) for p in w['P']])
        for k in range(6,len(P)-6,9):
            t=P[k+3]-P[k-3];t/=np.hypot(*t)+1e-9
            for s in(1,-1):
                n=np.array([-t[1],t[0]])*s
                for D_ in(10,14,18,23):
                    c=P[k]+n*(w['l']/2+D_);
                    if math.hypot(c[0]-JX,c[1]-JY)>770: continue
                    i,j=int(R_-c[1]),int(c[0]+R_)
                    if ED[i,j]<7.5 or DB[i,j]<38 or any(math.hypot(c[0]-a,c[1]-b)<45 for a,b in AC) or bp.query(c)[0]<6: continue
                    U,V=np.meshgrid(np.arange(-7,7.1,1),np.arange(-5,5.1,1));x,y=(c[0]+U*t[0]+V*n[0]).ravel(),(c[1]+U*t[1]+V*n[1]).ravel();H=X.H[np.rint(R_-y).astype(int),np.rint(x+R_).astype(int)];A=np.c_[U.ravel(),V.ravel(),np.ones(U.size)];p=np.linalg.lstsq(A,H,rcond=None)[0];b=float(np.abs(A@p-H).max());g=math.hypot(p[0],p[1])
                    if g>.07 or b>.5: continue
                    F=c-n*4.6;Z=[float(w['h'][k])]+[X.sol(*(P[k]+(F-P[k])*q)) for q in np.linspace(.25,1,6)];d=float(np.hypot(*(F-P[k])));pe=max(abs(Z[1]-Z[0])/(d*.25),max(abs(b_-a) for a,b_ in zip(Z[1:],Z[2:]))/(d*.15))
                    if pe>.11: continue
                    v=X.TV.query(F,k=60)[1];v=[q for q in v if X.Vn[q]!='RAIL']
                    if not v or X.Vn[v[0]]!=w['nom']: continue
                    K.append((round(g*60+b*4+pe*30-vg[i,j]*30,2),round(float(c[0]),1),round(float(c[1]),1),round(math.degrees(math.atan2(n[1],n[0]))-90)%360,w['nom']))
    K.sort();G=[]
    for k in K:
        if all(math.hypot(k[1]-q[1],k[2]-q[2])>125 for q in G) and sum(q[4]==k[4] for q in G)<3: G.append(k)
        if len(G)==14: break
    json.dump([k[1:4] for k in G],open('cabanons.json','w'));print(len(K),G)
