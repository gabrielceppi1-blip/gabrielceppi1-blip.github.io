"""fixes_gu.py <pret> : cinq cachettes dans ce qui existe deja (galerie, moulin, manoir, jetee, grue) -> fixes.json. Rien n'est coupe : on pose un coffre, un ecran, un indice (chiffon rouge)."""
import sys;t=open('/tmp/claude-0/s/676820219990/scratchpad/equipes/guerre/donnees/controle.py',encoding='utf8').read();sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/equipes/guerre/donnees')
i=t.index("for c in json.load(open(D+'donnees/controle.json')):");exec(t[:i]);a=t.index('\n',i)+1;b=t.index("    f=lambda x,y,z,r:bool(");exec('def vox(c):\n'+t[a:b].replace(';vu=flot(V,cor,i,j,k);pts=np.argwhere(vu)*E+[X,Y,Z]','')+'    return V,cor,(X,Y,Z)\n')
from commun_gu import *
from sol_gu import haut
[C['inst'].pop(n) for n in list(C['inst']) if n.startswith('gu_')]
PR=P;ET=Etat(PR);BP=np.array([q[:3] for q in ET.G['bots']['points']]);LI=ET.G['bots']['liens'];BA={q['n'].replace('entrepot_',''):q for q in C['bat']};FX=[]
def gl(b_,u,v): g=math.radians(b_['tour']);return b_['x']+u*math.cos(g)-v*math.sin(g),b_['y']+u*math.sin(g)+v*math.cos(g)
def obst(x,y,r,sauf=()):
    O=[]
    for n,L in C['inst'].items():
        if n in sauf or re.search('sol|dalle|egout|fils|affiche',n): continue
        for o in L:
            if math.hypot(o[0]-x,o[1]-y)>r+30: continue
            A=ET.asset(n) if not n.startswith(('arbre','sapin')) else None;s=A and A[1].get('taille');e=o[4] if len(o)>4 and o[4] else 1
            O.append((n,rect(o[0],o[1],o[3],(s[3]-s[0])*e,(s[4]-s[1])*e,(s[0]+s[3])/2*e,(s[1]+s[4])/2*e) if s else sh.Point(o[:2]).buffer(.6)))
    return [(n,g) for n,g in O if g.distance(sh.Point(x,y))<r]
def chiffon(cx,cy,r0,r1,zm=None,sauf=()):
    """a free spot out of doors, near a path of the bots but not on it"""
    O=obst(cx,cy,r1,sauf);K=[]
    for r in np.arange(r0,r1,.7):
        for k in range(24):
            x,y=cx+r*math.cos(k*.2618),cy+r*math.sin(k*.2618);q=sh.Point(x,y)
            if any(g.distance(q)<.35 for _,g in O): continue
            d=np.hypot(BP[:,0]-x,BP[:,1]-y).min()
            if 1.<d<12: K.append((r+.4*d,x,y))
    if not K: return []
    _,x,y=min(K);z=max([float(haut(H,x,y))]+[z_ for z_ in(nap(x,y),) if z_ is not None]);return [['gu_chiffon',round(x,3),round(y,3),round(z,3),round(math.degrees(math.atan2(cy-y,cx-x)))%360]]
def nap(x,y):
    T=ET.tri(lambda f:True,(x,y),6.)
    if not len(T): return None
    n=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]);T=T[abs(n[:,2])>.8*np.linalg.norm(n,axis=1)];o=None
    for (x0,y0,z0),(x1,y1,z1),(x2,y2,z2) in T:
        d=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
        if abs(d)<1e-9: continue
        u=((y1-y2)*(x-x2)+(x2-x1)*(y-y2))/d;v=((y2-y0)*(x-x2)+(x0-x2)*(y-y2))/d
        if min(u,v,1-u-v)>=-1e-6: z=u*z0+v*z1+(1-u-v)*z2;o=z if (o is None or z>o) and z<float(haut(H,x,y))+1.5 else o
    return o
def coin(nom,x0,y0,z0,tour,ecran,L_=2.3,P_=1.7,mur=.7,rmax=9.,pcof=.5):
    """a free rectangle against a wall, big enough for a chest hidden behind a screen; still reachable once the screen is there"""
    V,cor,(X,Y,Z)=vox(dict(porte=(x0,y0,z0),avant=(x0,y0)));ks=int(round((z0-Z)/E));s=None
    for r in range(0,24):
        for a_ in range(-r,r+1):
            for b_ in range(-r,r+1):
                i,j=int((x0-X)/E)+a_,int((y0-Y)/E)+b_
                for k in range(ks+2,ks-3,-1):
                    if s is None and V[i,j,k-1] and not V[i,j,k] and not cor[i,j,k+3:k+14].any(): s=(i,j,k)
        if s: break
    if not s: print(nom,'pas de depart');return None
    vu=flot(V,cor,*s);P=np.argwhere(vu[:,:,s[2]-2:s[2]+3].any(2));A=ET.asset(ecran)[1]['taille'] if ecran else [0,0,0,.01,.01,.5];w,d=A[3]-A[0],A[4]-A[1];z=z0 if abs(Z+s[2]*E-z0)<.3 else Z+s[2]*E;best=[];sg=[sh.LineString([BP[i][:2],BP[j][:2]]) for i,j in LI if abs(BP[i][2]-z)<1. and math.hypot(BP[i][0]-x0,BP[i][1]-y0)<14 and BP[i][:2].tolist()!=BP[j][:2].tolist()]
    for i,j in P[::5]:
        x,y=X+i*E,Y+j*E
        if math.hypot(x-x0,y-y0)>rmax: continue
        for q in range(4):
            g=math.radians(tour+90*q);f=np.array([math.cos(g),math.sin(g)]);x,y=X+i*E-f[0]*.32,Y+j*E-f[1]*.32;t_=np.array([-f[1],f[0]])      # f: away from the wall
            uu,vv=np.meshgrid(np.arange(-L_/2+.05,L_/2,.12),np.arange(.25,P_,.12));I=lambda u,v:(((x+t_[0]*u+f[0]*v-X)/E).astype(int),((y+t_[1]*u+f[1]*v-Y)/E).astype(int));a_,b_=I(uu,vv)
            if V[a_,b_,s[2]+2:s[2]+17].any() or not V[a_,b_,s[2]-2:s[2]+1].any(2).all(): continue
            if not V[a_,b_,s[2]+17:s[2]+42].any(2).all(): continue      # sous un plafond : jamais dehors sur une terrasse
            c_,d_=I(np.arange(-L_/2+.1,L_/2,.12),np.zeros(1)-.12);c2,d2=I(np.arange(-L_/2+.1,L_/2,.12),np.zeros(1)-.28)
            m_=(V[c_,d_,s[2]+6:s[2]+10].any(1)|V[c2,d2,s[2]+6:s[2]+10].any(1)).mean()
            if m_<mur: continue
            for cote in(-1,1):
                e=np.array([x,y])+f*(P_-d/2-.06)+t_*cote*max(0,(L_-w)/2-.02);r_=rect(e[0],e[1],math.degrees(math.atan2(f[1],f[0]))+90,w,d,(A[0]+A[3])/2,(A[1]+A[4])/2);co=np.array([x,y])+f*.36+t_*cote*max(0,L_/2-.62);db=min([l.distance(r_) for l in sg] or [9.])
                if db<.45: continue
                best.append((-m_*2-min(db,1.5)-.05*math.hypot(x-x0,y-y0),e,co,math.degrees(math.atan2(f[1],f[0]))+90,r_))
    print(nom,'depart',s,'coins',len(best),'cases',len(P))
    for b_ in sorted(best,key=lambda q:q[0])[:40]:
        V2,c2=V.copy(),cor.copy();gx,gy=X+(np.arange(NU)+.5)*E,Y+(np.arange(NU)+.5)*E;xx,yy=np.meshgrid(gx,gy,indexing='ij');k1=int(min(A[5],2.4)/E);V2[sh.contains_xy(b_[4],xx,yy) if ecran else np.zeros(xx.shape,bool),s[2]:s[2]+k1]=True;cb=rect(*b_[2],b_[3],1.0,.55);V2[sh.contains_xy(cb,xx,yy),s[2]:s[2]+5]=True;c2=V2.copy()
        for u in range(-2,3):
            for v in range(-2,3):
                if u*u+v*v<=5: c2|=np.roll(np.roll(V2,u,0),v,1)
        v2=flot(V2,c2,*s);pt=np.argwhere(v2)*E+[X,Y,Z]
        if ((np.hypot(pt[:,0]-b_[2][0],pt[:,1]-b_[2][1])<.95)&(abs(pt[:,2]-z)<.4)).any(): r3=lambda q:[round(float(v),3) for v in q];return dict(nom=nom,obj=[[ecran,*r3(b_[1]),round(z,3),round(b_[3]%360,1)]] if ecran else [],coffre=[*r3(b_[2]),round(z+.02,3),round(b_[3]%360)])
    return None
def garde(f,ind): 
    if f: f['obj']+=ind;FX.append(f);print('  ',f['nom'],f['obj'],f.get('coffre'))
def essaie(nom,x,y,z,tour,L,rmax):
    for e,l,p,m in L:
        f=coin(nom,x,y,z,tour,e,l,p,m,rmax)
        if f: return f
m_=BA['ml_manoir'];garde(essaie('la bibliotheque du manoir',-374.5,514.6,40.73,m_['tour'],[('ml_mb_grandbiblio',2.5,1.8,.6),('ml_mb_biblio_h',2.2,1.7,.5),('ml_mb_biblio_h',1.8,1.6,.35),(None,1.1,.8,.4)],8.),chiffon(m_['x'],m_['y'],15,30))
t_=BA['pt_tour'];x_,y_=gl(t_,-1.5,1.2);zf=max(float(haut(H,*gl(t_,0,-6.4))),nap(*gl(t_,0,-6.4)) or -99)
garde(essaie('le grenier du moulin',x_,y_,t_['z']+6.8,t_['tour'],[('pt_sacs',1.7,1.35,.3),('pt_sacs',1.4,1.2,.2),(None,1.1,.75,.2)],4.),chiffon(*gl(t_,1.9,-6.2),0,4)+[['gu_farine',*[round(v,3) for v in gl(t_,0,-6.4)],round(zf,3),(t_['tour']+90)%360]])
# la jetee : une barque echouee dessous
j_=BA['mr_jetee'];O=[q for q in obst(*gl(j_,0,-38),46) if 'jetee' not in q[0]];V,cor,OO=None,None,None;ok=None
for v in np.arange(-14,-62,-1.):
    for u in(0,1.,-1.,2.,-2.):
        x,y=gl(j_,u,v);z=float(haut(H,x,y))
        if ok is None and .7<z<j_['z']-2.6 and not any(g.distance(sh.Point(x,y))<3.3 for _,g in O): ok=(x,y,z,u,v)
print('jetee',ok)
if ok: x,y,z,u,v=ok;a_=(j_['tour']+90)%360;cx,cy=gl(j_,u+1.9,v+.4);FX.append(dict(nom='le canot sous la jetee',obj=[['pr_barque',round(x,3),round(y,3),round(z-.74,3),a_]]+chiffon(*gl(j_,u,v+9),3,9,sauf=('entrepot_mr_jetee',)),coffre=[round(cx,3),round(cy,3),round(float(haut(H,cx,cy))+.02,3),round(a_)],controle=[dict(nom='le canot sous la jetee',dedans=[*gl(j_,u,v+3.),float(haut(H,*gl(j_,u,v+3.)))],porte=[*gl(j_,u,v+3.),float(haut(H,*gl(j_,u,v+3.)))-.9],avant=[*gl(j_,u+7.,v+6.)],sortie=None,coffre=None)]));print('  ',FX[-1]['obj'],FX[-1]['coffre'])
# la grue
g_=BA['pk_grue'];q=sh.Polygon([gl(g_,*p) for p in((1.9,-7.1),(3.4,-7.1),(3.4,4.3),(1.9,4.3))]);B_=[(n,round(g.distance(q),2)) for n,g in obst(g_['x'],g_['y'],16,('entrepot_pk_grue',)) if g.distance(q)<.35];print('grue, genes :',B_)
if not B_: z=max(float(haut(H,*gl(g_,2.6,3.8))),nap(*gl(g_,2.6,3.8)) or -99);FX.append(dict(nom='la cabine de la grue',obj=[['gu_montee_grue',g_['x'],g_['y'],round(z,3),g_['tour']]]+chiffon(*gl(g_,4.2,3.6),0,5),coffre=[*[round(v,3) for v in gl(g_,1.45,-6.2)],round(z+5.97,3),(g_['tour']+90)%360],controle=[dict(nom='la cabine de la grue',dedans=[*gl(g_,2.5,-5.2),z+5.95],porte=[*gl(g_,2.6,-1.),z+2.4],avant=[*gl(g_,2.6,5.2)],sortie=None,coffre=[*gl(g_,1.45,-6.2),z+5.97])]));print('  ',FX[-1]['obj'],FX[-1]['coffre'])
# la galerie de la carriere
try:
    sys.path.insert(0,Q+'carriere/donnees');import plan_pf as PLF,plan_pf29 as PBF;s_=open(Q+'carriere/donnees/bat_pf.py',encoding='utf8').read()+open(Q+'carriere/donnees/plan_pf.py',encoding='utf8').read()
    R2=getattr(PLF,'R2',None) or float(re.search(r'\bR2\s*=\s*([\d.]+)',s_)[1]) if re.search(r'\bR2\s*=\s*([\d.]+)',s_) or hasattr(PLF,'R2') else [float(v) for v in re.search(r'R1,R2[^=]*=\s*([\d.,\s]+)',s_)[1].split(',')[:2]][1]
    pol=getattr(PLF,'pol',None) or (lambda r,t:(r*math.cos(math.radians(PLF.PHI+t)),r*math.sin(math.radians(PLF.PHI+t))));print('galerie R2',R2,'PHI',PLF.PHI);ZL=PBF.P9.ZL
    for t0 in(14.,11.,17.,20.):
        c0=PBF.W(*pol(R2+2.75,t0));print('galerie',t0,[round(float(v),1) for v in c0],round(ZL,2)) if t0==14. else None;z=ZL+.03-2+4*float(np.interp(t0,[-10+math.degrees(1.25/(R2+1.5))+1,37-math.degrees(1.25/(R2+1.5))-1],[0,1]));f=coin('le coffre de la galerie',*c0,z,PLF.PHI+t0+math.degrees(math.atan2(PBF.W(1,0)[1]-PBF.W(0,0)[1],PBF.W(1,0)[0]-PBF.W(0,0)[0])),None,1.1,.72,.25,7.)
        if f: garde(f,chiffon(*PBF.W(*pol(R2-1.5,-10)),1.,8.));break
except Exception as e: import traceback;traceback.print_exc(limit=2)
json.dump(FX,open(D+'donnees/fixes.json','w'),ensure_ascii=False);print(len(FX),'cachettes')
