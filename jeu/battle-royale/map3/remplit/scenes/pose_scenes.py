"""pose_scenes.py : def pose(X) pose les scenes de table.py aux places de sites.json. `python pose_scenes.py` choisit les places et ecrit sites.json, acces.json, cours.json (depuis essai/)."""
import os,sys,json,math,time,numpy as np
ICI=os.path.dirname(os.path.abspath(__file__))+'/';[sys.path.insert(0,p) for p in(ICI+'../routes',ICI+'..',ICI)]
import pose_routes as R;from table import T
from outil import JX,JY,JR
from scipy.ndimage import distance_transform_edt as edt
VIDES=[(680,-448,86),(-56,724,61),(492,464,60),(352,-664,59),(-488,408,56),(672,212,53),(-184,752,50),(-536,280,47),(888,336,46),(868,-164,46),(388,-420,45),(-240,-420,45),(624,96,44),(4,-136,43),(356,820,43),(-264,20,40),(716,620,40),(184,588,40),(516,-84,39),(608,-344,38),(0,84,38),(-248,248,37),(-164,-380,37),(24,-552,37),(624,-560,37),(-12,-688,37)]      # sortie de vides.py
rad=math.radians;DUR=R.OBJ|R.EAU|R.LIEU;R.PIED+=('rp_eolienne',);BATS=('ca_cabanon','ca_cabane','ca_kiosque','entrepot','gu_guerite','gu_edicule','cm_lavoir')
def rep(x,y,cap,u,v): c,t=math.cos(rad(cap)),math.sin(rad(cap));return x+u*c-v*t,y+u*t+v*c
def coin(L,P,k=1.6): a,b=L/2,P/2;return [(-a+k,-b),(a-k,-b),(a,-b+k),(a,b-k),(a-k,b),(-a+k,b),(-a,b-k),(-a,-b+k)]
def aplat(H,pts):
    """meme calcul que voies/pose_neuf.py : le plan moyen du sol dans le polygone, raccord de 5 m"""
    from PIL import Image,ImageDraw
    i=Image.new('L',H.shape[::-1]);ImageDraw.Draw(i).polygon([(x+1280,1280-y) for x,y in pts],fill=1);m=np.array(i)>0;y,x=np.nonzero(m);p=np.linalg.lstsq(np.c_[x,y,np.ones(len(x))],H[m],rcond=None)[0];b=(slice(max(0,y.min()-6),y.max()+7),slice(max(0,x.min()-6),x.max()+7));Y,Z=np.mgrid[b];f=np.clip(1-edt(~m[b])/5,0,1);H[b]=H[b]*(1-f)+(p[0]*Z+p[1]*Y+p[2])*f
def place(a,t,x,y,cap,mi,essai=True,main=0):
    """les objets de la scene avec leur hauteur ; essai : None si un seul ne tient pas ; sinon la liste de ceux qui tiennent"""
    o=[];zb=a.X.sol(x,y);g=-1 if mi else 1
    for n,u,v,r,k in t['obj']:
        X_,Y_=rep(x,y,cap,g*u,v);r=(g*r+cap)%360
        if k.get('sur'): z=zb+k['dz'] if 'dz' in k else zb if t['obj'][0][0]=='entrepot_tv_station' else a.X.sol(X_,Y_)
        elif k.get('bat'):
            z=a.ok(n,X_,Y_,r,m=.2,dz=.95,liens=False,non=DUR|R.ROUTE)
            if z is not None: z=zb=float(a.sols(a.monde(n,X_,Y_,r)).max())-.05 if n.startswith(('entrepot','rp_ch')) else z
        else: z=a.ok(n,X_,Y_,r,m=.15,non=DUR|R.ROUTE|(0 if main else R.PT),liens=not main)      # main : place choisie a la main, elle passe avant les chemins de bots
        if z is None:
            if essai: a.rate=n;return None
            a.X.refus.append((t['nom'],n))
            if n.startswith('entrepot'): return []
            continue
        o.append((n,X_,Y_,r,z,k))
    return o
def met(a,t,o):
    for n,x,y,r,z,k in o:
        a.met(n,x,y,r,t['nom'],1,z)
        if n.startswith('entrepot'): a.X.C['bat'].append(dict(n=n,voulu=n,x=round(x,3),y=round(y,3),z=round(z,3),tour=round(r,2),lieu=t['nom'].upper()))
VEG=('arbre','sapin','buisson','ca_buisson','rocher_0','souche')
def defriche(X,J,W):
    """enterre (-500, comme a_oter.json) les arbres et buissons des cours, des acces et des scenes choisies a la main"""
    from PIL import Image,ImageDraw
    i=Image.new('L',X.H.shape[::-1]);d=ImageDraw.Draw(i);p=lambda q:[(x+1280,1280-y) for x,y in q]
    for s in J:
        if not s.get('main'): continue
        if s.get('cour'): d.polygon(p(s['cour']),fill=1)
        else:
            for n,u,v,_,_ in W[s['nom']]['obj']: x,y=p([rep(s['x'],s['y'],s['cap'],-u if s['mi'] else u,v)])[0];k=min(3.6,X.rayon(n));d.ellipse((x-k,y-k,x+k,y+k),fill=1)
    for v in json.load(open(ICI+'acces.json')): d.line(p(v['pts']),fill=1,width=int(v['l']+1))
    m=edt(np.array(i)==0)<=5.5;o=0      # 5.5 : la cime (2.6 m) d un arbre voisin fait refuser un grand batiment
    for n,l in X.C['inst'].items():
        if not n.startswith(VEG): continue
        for I in(l,X.PL['inst'].get(n,[])):
            for q in I:
                if q[2]>-100 and 0<=1280-q[1]<2560 and 0<=q[0]+1280<2560 and m[int(1280-q[1]+.5),int(q[0]+1280.5)]: q[2]=-500.;o+=1
    print('arbres et buissons enterres',o//2)
def pose(X):
    J=json.load(open(ICI+'sites.json'));W={t['nom']:t for t in T};n0=len(X.neufs);r0=len(X.refus);tot=0;defriche(X,J,W)
    for s in J:
        if s.get('cour'): aplat(X.H,s['cour'])
    a=R.A(X)
    for s in J:
        t=W[s['nom']];o=place(a,t,s['x'],s['y'],s['cap'],s['mi'],False,s.get('main',0));tot+=len(t['obj'])
        if len(o)*2<len(t['obj']): X.refus.append((t['nom'],'SCENE PERDUE'));continue
        met(a,t,o)
    print('SCENES',len(J),'objets',len(X.neufs)-n0,'sur',tot,'; chemins de bots touches',a.coupes)
    print('SCENES refusees',X.refus[r0:])
# ------------------------------------------------------------------ choix des places (hors jeu)
class Choix:
    def __init__(s,X):
        s.X=X;s.a=a=R.A(X);c=json.load(open(ICI+'../routes/compte.json'));s.sc=[tuple(p) for l in c['scenes'].values() for p in l]+[tuple(p[:2]) for p in c['bus'] if isinstance(p,(list,tuple))];s.S=[];s.acc=[];s.cou=[]
        V={i:(x,y,q) for i,(x,y,q) in enumerate(VIDES)};s.mien=[V[i] for i in R.SCENES];s.non=[(x,y,r*1.12) for i,(x,y,r) in V.items() if i in R.MONT|R.FORET]
        for p in('grande','douce','chalet'):
            z=np.load(ICI+'../montagnes/relief.npz');r=z[p+'_R'];co=z[p+'_c'];s.rel=getattr(s,'rel',[])+[(co,np.abs(r)>.15)]
        s.K=[q for q in a.bords(8) if not q[0]['n'].startswith('entree')];s.plats={}
    def interdit(s,x,y):
        if any(math.hypot(x-a,y-b)<r for a,b,r in s.non): return True
        for (a,b,c,d),m in s.rel:      # la ou le sol des montagnes change
            i,j=int(d-y),int(x-a)
            if 0<=i<m.shape[0] and 0<=j<m.shape[1] and m[i,j]: return True
        return False
    def loin(s,x,y): return min((math.hypot(x-p,y-q) for p,q in s.sc),default=999)
    def note(s,x,y): return min(s.loin(x,y),130)+(45 if any(math.hypot(x-a,y-b)<r+12 for a,b,r in s.mien) else 0)+(int(x*7+y*13)%97)*.12
    def pareil(s,t,x,y):
        for n in {o[0] for o in t['obj']}:
            d=400 if n.startswith(BATS) else 45 if s.X.rayon(n)>1.9 and not n.startswith(('ca_cloture','ca_muret','gu_sacs')) else 0
            if d and any(math.hypot(q[0]-x,q[1]-y)<d for q in s.X.C['inst'].get(n,[]) if q[2]>-100): s.a.rate='pareil '+n;return True
        l=t.get('loin');return bool(l) and any(z['nom']==l[0] and math.hypot(z['x']-x,z['y']-y)<l[1] for z in s.S)
    def plat(s,L,P,pente):
        a=s.a;bad=(a.G&(DUR|R.ROUTE))!=0;D=edt(~bad)*R.RES;H=s.X.H;gy,gx=np.gradient(H);u,v=(q.ravel() for q in np.meshgrid(np.arange(-L/2,L/2+.1,1.5),np.arange(-P/2,P/2+.1,1.5)));o=[]
        for x in np.arange(JX-JR+20,JX+JR-19,5.):
            for y in np.arange(JY-JR+20,JY+JR-19,5.):
                if math.hypot(x-JX,y-JY)>JR-28 or D[int((y-R.Y0)/R.RES),int((x-R.X0)/R.RES)]<P/2: continue
                i,j=int(1280-y),int(x+1280)
                if math.hypot(gx[i-7:i+8,j-7:j+8].mean(),gy[i-7:i+8,j-7:j+8].mean())>pente*1.4 or s.interdit(x,y) or s.loin(x,y)<60: continue
                d,c0,n,co=s.X.route(x,y);c0+=0 if co>0 else 180
                if d>70: continue
                for dc in(0,25,-25,90,-90):
                    c=rad(c0+dc);p=np.c_[x+u*math.cos(c)-v*math.sin(c),y+u*math.sin(c)+v*math.cos(c)];jj=((p-[R.X0,R.Y0])/R.RES).astype(int)
                    if bad[jj[:,1],jj[:,0]].any(): continue
                    h=a.sols(p);M=np.c_[p-p.mean(0),np.ones(len(p))];q,*_=np.linalg.lstsq(M,h,rcond=None);pe=math.hypot(q[0],q[1]);r=float(np.abs(h-M@q).max())
                    if pe<pente and r<.95: o.append((s.note(x,y)-700*pe-22*r-.5*d-(12 if abs(dc)==90 else 0),float(x),float(y),round((c0+dc)%360,1),round(pe*100,1),round(r,2)))
        o.sort(reverse=True);return o
    def voie(s,bx,by,hd,l,poly):
        """la voie la plus courte de l'axe d'une route jusqu'a (bx,by) en arrivant au cap hd : rayon 9 m, pente 12 %, rien dessus"""
        a=s.a;best=None;db=np.array([math.cos(rad(hd)),math.sin(rad(hd))]);B=np.array([bx,by]);cx,cy=np.mean(poly,axis=0);rp=[(p,q) for p,q in zip(poly,poly[1:]+poly[:1])]
        dedans=lambda p,m=.3: np.all([(q[0]-r[0])*(p[:,1]-r[1])-(q[1]-r[1])*(p[:,0]-r[0])>-m*math.dist(r,q) for r,q in rp],axis=0)
        C=[]
        for w in a.W:
            if w['rail'] or w['h']<2.6 or w['n'].startswith('entree'): continue
            d=np.hypot(*(w['p']-B).T)
            for i in np.nonzero((d<85)&(d>9))[0][::4]:
                if 12<i<len(d)-12 and not w['f'][max(0,i-12):i+12].any(): C.append((float(d[i]),w,int(i)))
        C.sort(key=lambda q:q[0]);t=np.linspace(0,1,41)[:,None]
        for d,w,i in C[:60]:
            if best and d>best[0]: break
            A=w['p'][i];th=w['th'][i];sd=1 if math.cos(rad(th))*(by-A[1])-math.sin(rad(th))*(bx-A[0])>0 else -1
            for ph in(90,65,115,45,135):
                h=rad(th+sd*ph);d0=np.array([math.cos(h),math.sin(h)])
                for k in(.36,.52):
                    P1=A+d0*d*k;P2=B-db*d*k;p=(1-t)**3*A+3*(1-t)**2*t*P1+3*(1-t)*t*t*P2+t**3*B;e=np.diff(p,axis=0);le=np.hypot(*e.T);g=np.unwrap(np.arctan2(e[:,1],e[:,0]));cu=np.abs(np.diff(g))/((le[1:]+le[:-1])/2+1e-9)
                    if cu.max()>1/9 or le.sum()>d*1.7: continue
                    z=a.sols(p);sa=np.r_[0,np.cumsum(le)];zz=np.interp(np.arange(0,sa[-1],7.),sa,z)
                    if len(zz)>1 and np.abs(np.diff(zz)).max()/7>.115: continue
                    n=np.gradient(p,axis=0);n=np.c_[-n[:,1],n[:,0]]/np.hypot(*n.T)[:,None];q=(p[:,None]+n[:,None]*np.arange(-l/2-.6,l/2+.61,.5)[None,:,None]).reshape(-1,2)
                    q=q[(np.abs((w['p'][max(0,i-25):i+26][None]-q[:,None])).__pow__(2).sum(2).min(1)>(w['h']+1.3)**2)&~dedans(q)];ii,jj=a.ij(q)
                    if (a.G[jj,ii]&(DUR|R.ROUTE)).any(): continue
                    c=float(le.sum())+(6 if ph in(45,135) else 0)
                    if not best or c<best[0]: best=(c,p,w['n'],round(float(1/cu.max())),round(float(np.abs(np.diff(zz)).max()/7*100),1) if len(zz)>1 else 0)
        return best
    def essaie_cour(s,t,q):
        L,P,sol,acs=t['ou'];_,x,y,cap=q[:4];poly=[rep(x,y,cap,*c) for c in coin(L,P)];G0=s.a.G.copy();H0=s.X.H.copy();l=t.get('acl',4.5);vo=[]
        if s.pareil(t,x,y): return False
        aplat(s.X.H,poly)
        if not any(place(s.a,t,x,y,cap,m) for m in((0,) if len(acs)==1 else (0,1))): s.X.H[:]=H0;return False
        for c,k in acs:
            u,v,h={'f':(k,-P/2+1,90),'g':(-L/2+1,k,0),'d':(L/2-1,k,180)}[c];b=s.voie(*rep(x,y,cap,u,v),cap+h,l,poly)
            if not b: s.a.rate='acces '+c;break
            vo.append(b);s.a.disques(np.array(b[1]),l/2+.8,R.ROUTE)
        else:
            for mi in(0,) if len(acs)==1 else (0,1):
                o=place(s.a,t,x,y,cap,mi)
                if o:
                    met(s.a,t,o);s.S.append(dict(nom=t['nom'],x=x,y=y,cap=cap,mi=mi,cour=[[round(a,2),round(b,2)] for a,b in poly],pente=q[4],bosse=q[5]));s.sc.append((x,y));s.cou.append(dict(nom=t['nom'],pts=s.S[-1]['cour'],sol=sol))
                    for i,b in enumerate(vo): s.acc.append(dict(nom='acces_%s%s'%(t['nom'].replace(' ','_'),'_%d'%(i+1) if len(vo)>1 else ''),l=l,pts=[[round(float(a),2),round(float(c),2)] for a,c in b[1][::4]],route=b[2],rayon=b[3],pente=b[4],long=round(b[0])))
                    return True
        s.a.G[:]=G0;s.X.H[:]=H0;return False
    def cour(s,t,lache=1.):
        L,P,_,acs=t['ou'];k=(L,P,t.get('pente',.045)*lache);s.why={}
        if k not in s.plats: s.plats[k]=s.plat(*k)
        O=[q for q in s.plats[k] if s.loin(q[1],q[2])>=60];vu=[];n=0
        for q in O:
            if sum(math.hypot(q[1]-a,q[2]-b)<9 for a,b in vu)>=3: continue
            vu.append((q[1],q[2]));n+=1
            if time.time()-t0>50 or n>(170 if t.get('fort') else 70): break
            if s.essaie_cour(t,q): return True
            r=s.a.rate;s.why[r]=s.why.get(r,0)+1
        return False
    def bord(s,t):
        a=s.a;vm=min(min(a.monde(n,u,v,r)[:,1]) for n,u,v,r,k in t['obj']);C=[];s.why={}
        for j,(w,i,c) in enumerate(s.K):
            x,y=w['p'][i]
            if w['h']*2<t.get('large',5.4) or s.loin(x,y)<62 or s.interdit(x,y) or a.vlieu(x,y)<14: continue
            if t['ou']=='eau' and a.veau(x,y)>45: continue
            C.append((s.note(x,y)+((j*7919)%97)*.1,j))
        C.sort(reverse=True)
        for st in(0,2.8,5.6):
            for _,j in C[:260]:
                w,i,c=s.K[j];x,y,cap=a.ancre(w,i,c,w['h']+1.1-vm+st)
                if s.pareil(t,x,y): s.why[a.rate]=s.why.get(a.rate,0)+1;continue
                for mi in((0,) if t['nom'] in('controle de police','depanneuse au travail','accident') else (0,1)):
                    o=place(a,t,x,y,cap,mi)
                    if o: met(a,t,o);s.S.append(dict(nom=t['nom'],x=round(float(x),2),y=round(float(y),2),cap=round(float(cap),1),mi=mi,route=w['n']));s.sc.append((x,y));return True
                s.why[a.rate]=s.why.get(a.rate,0)+1
        return False
def verifie(a):
    """la table elle-meme : modeles inconnus, objets qui se touchent, objets hors de la cour"""
    for t in T:
        for o in t['obj']:
            if o[0] not in a.X.DI: print('INCONNU',t['nom'],o[0])
        E=[(o[0],{(int(math.floor(p[0]/.25)),int(math.floor(p[1]/.25))) for u in(0,.12) for p in a.monde(o[0],o[1]+u,o[2]+u,o[3])}) for o in t['obj'] if o[0] in a.X.DI and not o[4].get('sur')]
        for i in range(len(E)):
            for j in range(i):
                k=len(E[i][1]&E[j][1])
                if k>1: print('TOUCHE',t['nom'],E[i][0],E[j][0],k)
            if not isinstance(t['ou'],str):
                L,P=t['ou'][:2];q=[p for p in E[i][1] if abs(p[0]*.25)>L/2+.3 or abs(p[1]*.25)>P/2+.3]
                if q: print('DEHORS',t['nom'],E[i][0],len(q))
if __name__=='__main__':
    from outil import Map
    t0=time.time();X=Map(ICI+'essai/pret',ICI+'essai/data')
    if sys.argv[1:]==['table']: verifie(R.A(X));sys.exit()
    E=lambda f,o:json.dump(o,open(ICI+f,'w',encoding='utf8'),ensure_ascii=False,indent=0);L_=lambda f:json.load(open(ICI+f)) if os.path.exists(ICI+f) else []
    s=Choix(X);s.S,s.acc,s.cou,rate=L_('sites.json'),L_('acces.json'),L_('cours.json'),L_('refusees.json');W={t['nom']:t for t in T}      # on reprend ou on s'etait arrete
    for z in s.S:
        if z.get('cour'): aplat(X.H,z['cour'])
    for v in s.acc: q=np.array(v['pts']);s.a.disques(np.concatenate([a+(b-a)*np.linspace(0,1,8)[:,None] for a,b in zip(q,q[1:])]),v['l']/2+.8,R.ROUTE)
    for z in s.S: met(s.a,W[z['nom']],place(s.a,W[z['nom']],z['x'],z['y'],z['cap'],z['mi'],False));s.sc.append((z['x'],z['y']))
    fait={z['nom'] for z in s.S}|set(rate);reste=[t for t in sorted(T,key=lambda t:-t.get('fort',0)) if t['nom'] not in fait]
    for t in reste:
        if time.time()-t0>44: break
        ok=s.bord(t) if isinstance(t['ou'],str) else s.cour(t) or (t.get('fort') and time.time()-t0<40 and s.cour(t,1.3))
        if not ok and time.time()-t0>50: break      # pas fini : on recommencera
        z=s.S[-1] if ok else {}
        if not ok: rate.append(t['nom'])
        print('ok ' if ok else 'NON',t['nom'],[z.get(k) for k in('x','y','cap','route','pente','bosse')] if ok else sorted(s.why.items(),key=lambda q:-q[1])[:4],round(time.time()-t0),flush=True)
        E('sites.json',s.S);E('acces.json',s.acc);E('cours.json',s.cou);E('refusees.json',rate)
    print(len(s.S),'scenes,',len(s.acc),'acces,',len(s.cou),'cours, reste',len([t for t in T if t['nom'] not in {z['nom'] for z in s.S}|set(rate)]))
