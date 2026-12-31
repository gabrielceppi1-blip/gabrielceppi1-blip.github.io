"""controle_bouches.py <pret> : depuis 1,7 m au-dessus de chaque marche a ciel ouvert et 6 points autour a hauteur d'oeil, des rayons vers les marches ; le premier triangle DESSINE touche doit etre du metro (jamais rue, terre ou objet). Donne aussi ce qui est au-dessus de la tremie, objets compris."""
import sys,os,json,math,numpy as np
A=sys.argv.pop(1).rstrip('/')+'/'                  # trous.py lit aussi argv
import trous as T,plan_mt as P
from mesure_bouches import *
import importlib.util as U;s=U.spec_from_file_location('lib','/home/user/gabrielceppi1-blip.github.io/jeu/battle-royale/map3/voies/essai_objets/lib.py');G=U.module_from_spec(s);s.loader.exec_module(G)
J,O=lis(A);C=json.load(open(A+'m2_carte.json'));G.formes(A);G.formes(P.S+'final/etat/pret/');INC=set()
def dessin(n):
    if n not in G._K: INC.add(n);return np.zeros((0,3,3))
    f,a=G._K[n];p=a['parts'];p=p.get('near') or p.get('pres') or next(iter(p.values()));o=[]
    for k in p:
        lg=(k['r']-k['p'])//k['n'];q=np.frombuffer(G.lire(f,k['p'],k['n']*lg),'<f4' if lg==12 else '<u2').reshape(k['n'],-1)[:,:3];v=q.astype(float) if lg==12 else q/65535.*np.array(k['sz'])+np.array(k['mn']);o.append(v[np.frombuffer(G.lire(f,k['x'],k['i']*(4 if k['w'] else 2)),'<u4' if k['w'] else '<u2').reshape(-1,3).astype(int)])
    return np.concatenate(o)
TROU=set(P.regles()[1]);mauvais=0
for n in P.BOU:
    b=P.bouche(n);c=np.array(b['P']((b['lo']+b['L'])/2,0));zt=P.ZR+b['ztop'];L_=[];nom=[]
    def met(k,t):
        if len(t): L_.append(t);nom.extend([k]*len(t))
    for m,x,y,z,a in T.M:
        if m.endswith('_'+n): met('metro',T.monte(m,'near',x,y,z,a))
    NM=len(nom)
    for f in J:
        if f['mn'][0]<c[0]+9 and f['mn'][0]+f['sz'][0]>c[0]-9 and -f['mn'][2]>c[1]-9 and -f['mn'][2]-f['sz'][2]<c[1]+9: t=pts(f,O)[np.frombuffer(O,'<u2',f['ni'],f['x']).reshape(-1,3)];met('voie '+f['n'],t[np.abs(t[...,:2].mean(1)-c).max(1)<25])
    t=[]
    for i in range(int(1280-c[1])-11,int(1280-c[1])+12):
        for j in range(int(c[0]+1280)-11,int(c[0]+1280)+12):
            if i*2561+j in TROU: continue
            q=[(j+u-1280,1280-i-v,P.H[i+v,j+u]) for v,u in((0,0),(1,0),(1,1),(0,1))];t+=[(q[0],q[1],q[2]),(q[0],q[2],q[3])]
    met('terre',np.array(t,float))
    for m,x in [(m,q) for m,l in C['inst'].items() for q in l if not m.startswith('mt_')]+[(q['n'],(q['x'],q['y'],q['z'],q['tour'])) for q in C['bat']]:
        d=math.hypot(x[0]-c[0],x[1]-c[1])
        if d>45 or x[2]<0: continue
        t=dessin(m)
        if not len(t): continue
        t=G.pose(t.reshape(-1,3),x).reshape(-1,3,3);met('objet '+m,t[(np.abs(t[...,:2].mean(1)-c).max(1)<12)&(t[...,2].max(1)>P.ZR)])
    S=np.concatenate(L_);nom=np.array(nom);r=P.tour(b);k=touche(local(b,S),(b['lo'],b['L'],-b['lg'],b['lg']))&(S[...,2].max(1)>zt-6)&(S[...,2].min(1)<zt+.6);k[:NM]=False;k2=touche(local(b,S),r)&(S[...,2].max(1)>zt-1)&(S[...,2].min(1)<zt+2.2);k2[:NM]=False
    if n==os.environ.get('VUE'):          # image a plat des triangles dessines (couleur = nature), pour l'oeil
        from PIL import Image,ImageDraw;CO={'metro':(205,196,176),'terre':(110,145,80),'voie dalle paves':(160,150,135),'voie bordure':(225,225,220),'voie chaussee rue':(75,75,80),'voie marquage':(250,250,250)};im=[]
        for l,t,h,vl,vt,vz in((b['L']+5.5,-1.5,1.7,-7,1.5,-2.2),(b['L']-1,-6.5,2.6,-1.5,6.5,-3.)):
            e=np.array([*b['P'](l,t),P.sol(*b['P'](l,t))+h]);v=np.array([*b['P'](l+vl,t+vt),e[2]+vz])-e;v/=np.linalg.norm(v);d=np.cross(v,[0,0,1.]);d/=np.linalg.norm(d);u=np.cross(d,v);SS=S;w=S-e;q=np.stack([w@d,w@u,w@v],-1);k_=(q[...,2].min(1)>.25)&(np.linalg.norm(w.mean(1),axis=1)<30);nr=np.cross(S[:,1]-S[:,0],S[:,2]-S[:,0]);nr/=np.linalg.norm(nr,axis=1)[:,None]+1e-9
            k_&=(nom!='metro')|(np.einsum('ij,ij->i',nr,w[:,0])<0);K_=np.flatnonzero(k_);K_=K_[np.argsort(-np.linalg.norm(w[K_].mean(1),axis=1))];o=Image.new('RGB',(640,420),(150,190,230));dr=ImageDraw.Draw(o)
            for a_ in K_: dr.polygon([(320+p[0]/p[2]*330,210-p[1]/p[2]*330) for p in q[a_]],fill=tuple(int(h_*(.5+.5*abs(nr[a_]@[.35,.5,.79]))) for h_ in CO.get(str(nom[a_]),(60,110,60))))
            im.append(np.array(o))
        Image.fromarray(np.concatenate(im,1)).save('essai/r3/vue_%s.png'%n)
    cpt=lambda k:{a:int(z) for a,z in zip(*np.unique(nom[k],return_counts=True))}
    M=[];l=b['h'];z=b['z0']                      # memes marches que fab_mt.marches
    for i in range(b['n']):
        if i==b['mi']: l+=1.2
        z+=b['r'];M.append((l+P.TR/2,P.ZR+z));l+=P.TR
    M=[m for m in M if m[0]>b['lo']];W=lambda l,t,z:np.array([*b['P'](l,t),z]);g=b['lg'];E=[W(l,0,z+1.7) for l,z in M]+[W(b['L']+d,t,P.sol(*b['P'](b['L']+d,t))+1.7) for d,t in((1.,0),(2.5,.8),(2.5,-.8))]+[W(l,t,P.sol(*b['P'](l,t))+1.7) for l,t in((b['L']-2,g+.9),(b['L']-2,-g-.9),(b['lo']-.8,0))]
    au=T.lance;vues=[];bad={}
    for e in E:
        D=np.array([W(l,t,z+.01)-e for l,z in M for t in np.linspace(-g+.1,g-.1,7)]);dd=np.linalg.norm(D,axis=1);D/=dd[:,None];Rm=au(S[:NM],e,D);Ra=au(S[NM:],e,D);Ra2=au(S[NM:][:,::-1],e,D);x=np.minimum(Ra,Ra2);b1=(x<Rm)&(x<dd-.05);vu=(~b1)&(np.abs(Rm-dd)<.06);vues.append(int(vu.sum()))
        if b1.any(): bad[len(vues)-1]=int(b1.sum());i=int(np.argmax(b1));p=e+D[i]*x[i];Q=S[NM:];h=touche(Q[...,:2],(p[0]-.02,p[0]+.02,p[1]-.02,p[1]+.02))&(Q[...,2].min(1)<p[2]+.05)&(Q[...,2].max(1)>p[2]-.05);ici=[str(q) for q in set(nom[NM:][h])],np.round(np.array(local(b,p[None])[0]),2).tolist(),round(float(p[2]-zt),2)
    mauvais+=len(bad)+(min(vues)==0);print(n,'au-dessus de la tremie',cpt(k),'| sur le dallage',cpt(k2),'| marches ouvertes',len(M),'marches vues par point (min)',min(vues),'autour',vues[-6:],'| rayons arretes par autre chose',bad,bad and ici)
print('sans dessin connu',sorted(INC)[:6],'| MAUVAIS',mauvais)
