"""talus.py : la crete derriere les murs du train, avant (map posee) et apres (virages/essai) : mesures, et vues en relief -> talus.png"""
import json,gzip,sys,math,numpy as np
from PIL import Image,ImageDraw
from scipy.spatial import cKDTree
from scipy.ndimage import map_coordinates as mc
D=__file__.rsplit('/',1)[0]+'/';S=D+'../../'
CAS=[('avant',S+'final/etat/pret/',S+'serre/sol_neuf.npz',S+'train/murs.json'),('apres',D+'essai/etat/pret/',D+'essai/sol.npz',D+'essai/train/murs.json')]
def lit(c):
    n,P,s,m=c;W=json.load(open(P+'m2_reseau.json'))['W'][0];A=np.array(W['P'])*[1,-1];T=np.gradient(A,axis=0);T/=np.hypot(*T.T)[:,None];J=json.load(open(P+'m2_voies.json'));B=gzip.open(P+'m2_voies.bin.gz').read();F=[]
    for f in J:
        if f['n'].split()[0] not in('dalle','chaussee','ballast','rail_loin'): continue
        V=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);F.append((f['n'],np.stack([V[:,0],-V[:,2],V[:,1]],1)[np.frombuffer(B,'<u4' if f['nv']>65535 else '<u2',f['ni'],f['x']).reshape(-1,3)]))
    R=np.concatenate([np.array(w['P'])*[1,-1] for w in json.load(open(P+'m2_reseau.json'))['W'] if not w['rail'] and w['l']>4]);return dict(R=cKDTree(R),H=np.load(s)['H'].astype('f8'),A=A,T=T,N=np.c_[-T[:,1],T[:,0]],h=np.array(W['h']),M=json.load(open(m)),F=F)
def mesure(L):
    """dents : a 25 cm derriere le bord de la dalle, de combien le terrain passe SOUS elle (trou visible) et saute d'un metre a l'autre"""
    o=[];p=[]
    for m in L['M']:
        K=np.arange(m['a'],m['b']);z=np.array(m['z'])+.07;l=np.array(m.get('l',[1.35]*len(K)));g=lambda e:mc(L['H'],[1280-(L['A'][K]+L['N'][K]*(m['c']*(np.array(m['u'])+e))[:,None])[:,1],(L['A'][K]+L['N'][K]*(m['c']*(np.array(m['u'])+e))[:,None])[:,0]+1280],order=1)-z
        v=L['R'].query(L['A'][K]+L['N'][K]*(m['c']*(np.array(m['u'])+1.3))[:,None])[0]>5.5      # hors des ponts et des passages : la, c'est la route qu'on voit
        o.append(np.where(v,g(l+.05),0));p.append(np.where(v,g(-.62)+np.array(m['z'])+.07-(L['h'][K]-.33),0))
    t=np.concatenate(o);d=np.concatenate([np.diff(x) for x in o]);f=np.concatenate(p);return dict(metres=len(t),trous_plus_20cm=int((t<-.2).sum()),trou_pire=round(float(t.min()),2),dents_plus_30cm=int((np.abs(d)>.3).sum()),dent_pire=round(float(np.abs(d).max()),2),terre_devant_le_pied_plus_30cm=int((f>.3).sum()),devant_pire=round(float(f.max()),2))
def vue(L,k,c,w=760,h=430,rec=26,haut=17,de=-14):
    """depuis au-dessus de la voie, vers le mur du cote c au metre k"""
    O=np.r_[L['A'][k+de]-L['N'][k]*c*rec*.35,L['h'][k]+haut];Ci=np.r_[L['A'][k]+L['N'][k]*c*5,L['h'][k]+3.5];f=Ci-O;f/=np.linalg.norm(f);r=np.cross(f,[0,0,1]);r/=np.linalg.norm(r);u=np.cross(r,f);T=[]
    i,j=int(1280-Ci[1]),int(Ci[0]+1280);I,J=np.mgrid[i-34:i+34,j-34:j+34];p=lambda a,b:np.stack([b-1280.,1280.-a,L['H'][a,b]],-1);a,b,cc,d=p(I,J),p(I,J+1),p(I+1,J+1),p(I+1,J);T+=[(np.concatenate([np.stack([a,d,cc],2).reshape(-1,3,3),np.stack([a,cc,b],2).reshape(-1,3,3)]),(118,150,82))]
    for n,t in L['F']: q=t[np.hypot(*(t.mean(1)[:,:2]-Ci[:2]).T)<34];T.append((q,{'dalle':(205,198,182),'chaussee':(96,98,104)}.get(n.split()[0],(120,96,76))))
    for m in L['M']:
        K=np.arange(m['a'],m['b']-1);q=L['A']+L['N']*m['c']*(np.interp(np.arange(len(L['A'])),np.arange(m['a'],m['b']),m['u'])-.4)[:,None]
        for x in K:
            if abs(x-k)<40: a,b=q[x],q[x+1];z0,z1=L['h'][x]-.8,m.get('p',m['z'])[x-m['a']]+.05;T.append((np.array([[[*a,z0],[*b,z0],[*b,z1]],[[*a,z0],[*b,z1],[*a,z1]]]),(168,140,112)))
    P=np.concatenate([t for t,_ in T]);C=np.concatenate([np.tile(c_,(len(t),1)) for t,c_ in T]);n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);n/=np.linalg.norm(n,axis=1)[:,None]+1e-9;n*=np.sign(n[:,2:]+1e-6);C=C*(.45+.6*np.clip(n@np.array([.45,.35,.82]),0,1))[:,None];Q=P-O;z=Q@f;ok=(z>1).all(1);Q,z,C=Q[ok],z[ok],C[ok];x=w/2+(Q@r)/z*620;y=h/2-(Q@u)/z*620;Z=np.full((h,w),1e9);R=np.full((h,w,3),(170,200,225),'u1')      # petit tampon de profondeur
    for t in range(len(Q)):
        x0,x1,y0,y1=max(0,int(x[t].min())),min(w-1,int(x[t].max())+1),max(0,int(y[t].min())),min(h-1,int(y[t].max())+1)
        if x0>=x1 or y0>=y1: continue
        Y,X_=np.mgrid[y0:y1+1,x0:x1+1];(a,b,c3),(d,e,g)=x[t],y[t];D_=(e-g)*(a-c3)+(c3-b)*(d-g)
        if abs(D_)<1e-9: continue
        l=((e-g)*(X_-c3)+(c3-b)*(Y-g))/D_;m=((g-d)*(X_-c3)+(a-c3)*(Y-g))/D_;s=1-l-m;iz=l/z[t][0]+m/z[t][1]+s/z[t][2];g_=(l>=-1e-6)&(m>=-1e-6)&(s>=-1e-6);v=1/np.where(g_,iz,1);k_=g_&(v<Z[y0:y1+1,x0:x1+1]);Z[y0:y1+1,x0:x1+1][k_]=v[k_];R[y0:y1+1,x0:x1+1][k_]=C[t]
    return Image.fromarray(R)
if __name__=='__main__':
    LL=[lit(c) for c in CAS]
    for c,L in zip(CAS,LL): print(c[0],mesure(L))
    V=[(745,1),(2650,1),(2670,-1),(2520,-1)];W=Image.new('RGB',(2*764,len(V)*434))
    for j,(k,c) in enumerate(V):
        for i,L in enumerate(LL): v=vue(L,k,c);ImageDraw.Draw(v).text((6,5),'%s, metre %d'%(CAS[i][0],k),fill=(200,0,0));W.paste(v,(i*764,j*434))
    W.save(D+'talus.png')
