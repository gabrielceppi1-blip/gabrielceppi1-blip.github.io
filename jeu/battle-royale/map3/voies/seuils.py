"""seuils.py : apres raccord.py, avant prep.py. A chaque porte de ville, le vieux bout de rue (tordu) s'en va et la route neuve va jusqu'a la rue de la ville par UNE courbe douce, loin des murs. -> neuf.json, coupes.json (lu par pose_neuf.py)"""
from bases import *
import time
from raccord import her,ang
from PIL import Image,ImageDraw
t0=time.time();NE=json.load(open('neuf.json'));PO=json.load(open('portes.json'));COU=[];BIL=[]
WQ=[(w,np.stack(TS.T(*(np.array(w['P'])*[1,-1]).T),1)) for w in W0];WI=[at(DL,*q.T)<.5 for w,q in WQ]
# ce qu'on ne traverse pas : les objets et batiments poses (boites a l'echelle), 0,5 m par point
CA=json.load(open(P+'m2_carte.json'));DI=json.load(open(S+'plein/dims.json'));Z=2;GEN=[];OB=Image.new('L',(N*Z,N*Z),0);OD=ImageDraw.Draw(OB);nat=('arbre','sapin','buisson','rocher','herbe','fleur','souche','fougere','pylone','feu_passage','barriere_levante','gm_voie')
petit=lambda n,a,b:max(b[0]-a[0],b[1]-a[1])<2.2 or n.startswith(('mo_','ro_','pa_'))
for n,L in list(CA['inst'].items())+[(b['n'],[[b['x'],b['y'],b['z'],b['tour'],1]]) for b in CA['bat']]:
    if n.startswith(nat) or n not in DI: continue
    a,b=DI[n][:2]
    if petit(n,a,b) or b[2]<.35: continue
    for q in L:
        x,y=map(float,TS.T(q[0],q[1]));t=math.radians(q[3]+float(TS.tour(q[0],q[1])));k=q[4] if len(q)>4 and q[4] else 1;c,s=math.cos(t),math.sin(t);GEN.append((n,x,y));OD.polygon([((x+(u*c-v*s)*k+R_)*Z,(R_-y-(u*s+v*c)*k)*Z) for u,v in((a[0],a[1]),(b[0],a[1]),(b[0],b[1]),(a[0],b[1]))],fill=1)
OM=np.array(OB)>0
def libre(q):          # distance au plus proche mur, 7 m au plus
    r=9
    for x,y in q[::2]:
        i,j=int((R_-y)*Z),int((x+R_)*Z);o=np.argwhere(OM[max(0,i-14):i+15,max(0,j-14):j+15])
        if len(o): r=min(r,float(np.hypot(*(o-[min(i,14),min(j,14)]).T).min())/Z)
    return r
def tour_max(p):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];u=np.arange(0,d[-1],1.);q=np.stack([np.interp(u,d,p[:,0]),np.interp(u,d,p[:,1])],1)
    if len(q)<9: return 99.,0.
    a=[ang(q[i+2]-q[i],q[i+6]-q[i+4]) for i in range(len(q)-6)];return min(4/max(np.radians(max(a)),1e-3),99.),float(np.abs(np.diff(np.unwrap(np.arctan2(*np.diff(q[::3],axis=0).T[::-1])))).sum())
for g in PO:
    c=np.array([g['x'],g['y']]);ch=None;autres=[]
    for z,(w,q) in enumerate(WQ):
        if w['rail']: continue
        d=np.hypot(*(q-c).T);i=int(d.argmin())
        if d[i]>5: continue
        for s in(1,-1):
            I=[];trou=0
            for j in range(70):
                k=i+s*j
                if not 0<=k<len(q): break
                if WI[z][k]: I.append(k);trou=0
                else:
                    trou+=1
                    if j>4 and trou>12: break
            if len(I)>=3: autres.append((z,I))
    m=min(((np.hypot(*(np.array(r['pts'][e])-c)),z,e) for z,r in enumerate(NE) if r['genre']!='rail' for e in(0,-1)),key=lambda t:t[0]);nom=NE[m[1]]['nom']
    if g['i'] in(2,3,50): continue                       # TÔLE-FROIDE : la grande rue traverse, deja bonne
    if not autres or g['i'] in(0,4,6): BIL.append((g['i'],'COUPE SEULE',g['lieu'],nom,round(m[0],1)));[COU.append([WQ[z][0]['nom'],min(I),max(I)]) for z,I in autres if len(I)<45];continue
    z,I=max(autres,key=lambda t:len(t[1]));w,q=WQ[z];Q=q[I]
    if g['i']==40:
        BIL.append((40,'COUPE SEULE'));[COU.append([WQ[z3][0]['nom'],min(I3),max(I3)]) for z3,I3 in autres if len(I3)<45];continue      # HAUTE-TENSION ouest : cul-de-sac
    if m[0]>(16 if g['i']==50 else 5): BIL.append((g['i'],'SANS ROUTE',g['lieu'],g['voie'],nom,round(m[0],1)));continue
    r=NE[m[1]];p=np.array(r['pts'],float);p=p if m[2]==0 else p[::-1];L=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]
    # la rue ou finit le vieux bout
    e=Q[-1];ru=None
    for z2,(w2,q2) in enumerate(WQ):
        if z2==z or w2['rail']: continue
        d=np.hypot(*(q2-e).T);k=int(d.argmin())
        if d[k]<7 and WI[z2][k] and (ru is None or d[k]<ru[0]) and (w2['nom'].startswith('rue') or w2['l']>=5): t=q2[min(len(q2)-1,k+3)]-q2[max(0,k-3)];ru=(d[k],q2[k],t/np.hypot(*t),w2['l'],w2['nom'],w2['h'][k],0 if min(k,len(q2)-1-k)>5 or np.hypot(*(q2[0]-q2[-1]))<9 else 1 if k>5 else -1)
    cand=[]
    if len(I)>=54: cand=[(j,0) for j in range(0,40,2) if ang(Q[j]-Q[j+4],Q[j+6]-Q[j+10])<14]
    else: cand=[(len(I)-1,1)]
    best=None
    for j,bout in cand:
        A=Q[j]
        for D in range(6,70,4):
            fin=L[-1]<D+4;k=len(p)-1 if fin else int(np.searchsorted(L,D));B=p[k];tb=(p[min(len(p)-1,k+2)]-p[max(0,k-1)]) if not fin else B-A
            for mix in((0.,.35,.7,1.) if bout else (0.,)):
                if bout:
                    u=(B-A)/np.hypot(*(B-A))
                    if ru is not None:
                        nn=np.array([-ru[2][1],ru[2][0]]);nn=nn if nn@u>0 else -nn;nn=ru[2]*ru[6] if ru[6] else nn;ta=u*(1-mix)+nn*mix
                    else: v=Q[-1-min(6,len(Q)-1)]-Q[-1];v=v/(np.hypot(*v)+1e-9);ta=u*(1-mix)+v*mix
                else: ta=Q[j]-Q[j+6]
                A2=A if ru is None or not bout else ru[1]-ru[2]*ru[6]*1.8 if ru[6] else ru[1]+ta/np.hypot(*ta)*(ru[3]/2-.5)
                n=her(A2,ta,B,tb);y=np.concatenate([n,p[k+1:k+9]]);y=y if bout else np.concatenate([Q[j:j+9][::-1],y[1:]]);R,vi=tour_max(y);li=libre(n)
                cout=max(0,11-R)*3+max(0,18-R)*.35+vi*2.2+max(0,r['l']/2+.7-li)*14+D*.045+(0 if ru is None or not bout else np.radians(ang(ta,ru[2]*ru[6]))*2.6 if ru[6] else abs(ta/np.hypot(*ta)@ru[2])*3)
                if best is None or cout<best[0]: best=(cout,j,D,R,vi,li,n,np.concatenate([n,p[k+1:]]),bout)
            if fin: break
    cout,j,D,R,vi,li,n,x,bout=best;h=float(ru[5]) if bout and ru is not None else float(w['h'][I[j]])
    r['pts']=[[round(float(a),2),round(float(b),2)] for a,b in(x if m[2]==0 else x[::-1])];r['ha' if m[2]==0 else 'hb']=round(h,3);COU.append([w['nom'],min(I[0],I[j]),max(I[0],I[j])]);[COU.append([WQ[z3][0]['nom'],min(I3),max(I3)]) for z3,I3 in autres if (z3!=z and len(I3)<20) or (z3==z and I3 is not I and w['nom'].startswith('entree') and g['i'] not in(13,))]
    vieux=round(libre(Q[:j+1]),1);qui=[]
    if li<r['l']/2+.3: GX=np.array([o[1:] for o in GEN]);d=np.hypot(GX[:,None,0]-n[None,:,0],GX[:,None,1]-n[None,:,1]).min(1);qui=[(GEN[u][0],round(float(d[u]),1)) for u in np.argsort(d)[:3]]
    BIL.append((g['i'],g['lieu'],nom,'rue',(ru[4]+(' FIN' if ru[6] else '')) if ru else '-','bout' if bout else 'suite %d/%d'%(j,len(I)),'courbe',D,'rayon',round(R,1),'mur',round(li,1),('!! avant %s'%vieux+str(qui)) if R<8 or li<r['l']/2 else ''))
NP=np.concatenate([np.array(r['pts'],float)[:,:2] for r in NE if r['nom']!='p6']);NP=__import__('scipy.spatial',fromlist=['cKDTree']).cKDTree(NP)
for z,(w,q) in enumerate(WQ):                       # les bouts de rue qui ne menent plus a rien, ou dechires entre deux blocs
    if not w['nom'].startswith('entree'): continue
    k=WI[z].copy()
    for a,b_,c_ in COU:
        if a==w['nom']: k[b_:c_+1]=False
    pas=np.hypot(*np.diff(q,axis=0).T);dech=np.r_[False,pas>2.5*w['ds']]|np.r_[pas>2.5*w['ds'],False];e=np.flatnonzero(np.diff(np.r_[0,(k&~dech).astype(int),0]))
    for i in np.flatnonzero(dech&k): COU.append([w['nom'],int(i),int(i)])
    for a,b_ in zip(e[::2],e[1::2]):
        d=NP.query(q[a:b_])[0].min()
        if d>5: COU.append([w['nom'],int(a),int(b_-1)]);print('bout sans suite',w['nom'],b_-a,q[a].round(),q[b_-1].round(),round(float(d),1))
NE=[r for r in NE if r['nom']!='p6']      # p6 menait a un bout de rue qui n'existe plus
for r in NE:                        # p76 finissait 1,4 m sous la cour des tuyaux ; p1 mordait la dalle du parking
    for bout,k in((0,'ha'),(-1,'hb')):
        e=r['pts'][bout]
        if r['nom']=='p76' and math.hypot(e[0]-864,e[1]-202)<9: r[k]=round(r.get(k,0)+1.4,3);print('p76',k,r[k],e)
        if r['nom']=='p1' and math.hypot(e[0]-487,e[1]+389)<9:
            q=r['pts'] if bout==0 else r['pts'][::-1]
            while math.hypot(q[0][0]-e[0],q[0][1]-e[1])<2.6: q=q[1:]
            r['pts']=q if bout==0 else q[::-1];print('p1 raccourcie',q[0])
json.dump(NE,open('neuf.json','w'));json.dump(COU,open('coupes.json','w'));[print(*b) for b in BIL];print(len(BIL),'portes',len(COU),'coupes',round(time.time()-t0),'s')
