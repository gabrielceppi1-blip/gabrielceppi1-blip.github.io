"""flou6.py <pret> <data> : phare, cuve a gaz, distributeur, citerne : triangles tries par zone, coordonnees refaites sur de petites matieres nettes (images/f6_*), plaques decoupees dans la tole. Pres et moyen seulement (de loin la vieille image suffit). Relancable ; une piece absente ou changee est refusee (ligne REFUS), le reste continue. --empreintes : note l'etat attendu dans avant.json"""
import sys,os,json,glob,math,hashlib;import numpy as np
ICI=os.path.dirname(os.path.realpath(__file__))+'/';sys.path[:0]=[ICI+'../dessin4']
from uv import P,TA,lire,rangs,place,morceau,couleurs,familles,image,boite,lin,ecris
TV='ind_tv_f6_';PEINT=dict(couleur='ind_peint_col.webp',relief='ind_peint_nor.webp',rugosite_metal='ind_peint_arm.webp',rugosite=.6,metal=0.,verre=False);LARMEE=dict(PEINT,couleur='ind_larmee_col.webp',relief='ind_larmee_nor.webp',rugosite_metal='ind_larmee_arm.webp')
f6=lambda n:dict(PEINT,couleur='f6_%s_col.webp'%n,relief='f6_%s_nor.webp'%n,rugosite_metal='f6_%s_arm.webp'%n)
teinte=lambda c,moy=(217,217,215):[round(float(x),4) for x in lin(np.array(c)/255.)/lin(np.array(moy)/255.)]
MA=dict(pierre=dict(f6('pierre'),teinte=[.8,.8,.8]),pierre2=dict(f6('pierre'),teinte=[.45,.45,.44]),tole=f6('tole'),inox=f6('inox'),camion=f6('camion'),distrib=f6('distrib'),roues=dict(PEINT,couleur='f6_roues_col.webp'),signes=dict(PEINT,couleur='f6_signes_col.webp'))
class V:      # un morceau, vu triangle par triangle
    def __init__(s,B,k,mat,F):
        s.B,s.k,s.F=B,k,F;I=rangs(B,k);s.t=place(B,k)[I];s.w=lire(B,k,'u')[I].astype(float);n=np.cross(s.t[:,1]-s.t[:,0],s.t[:,2]-s.t[:,0]);s.ar=np.linalg.norm(n,axis=1)/2;s.n=n/np.maximum(2*s.ar,1e-12)[:,None];s.c=s.t.mean(1);s.m=s.w.mean(1);s.col=couleurs(B,k,I,image(mat['couleur']));s.I=I;s.libre=np.ones(len(I),bool);s.O=[];s.M={};s.R={};s.ecart=1
    def dans(s,*z): return (s.m[:,0]>=z[0])&(s.m[:,0]<=z[1])&(s.m[:,1]>=z[2])&(s.m[:,1]<=z[3])      # zone de la vieille image
    def met(s,nom,q,uv,mat=None):
        q=q&s.libre;s.libre&=~q
        if q.any(): s.R[nom]=np.where(q)[0];s.O.append(morceau(s.B,s.k,q,uv[q],TV+nom));s.M[TV+nom]=mat or MA[nom]
    def peint(s,nom,q,n=3,rep=.588):      # aplats de couleur : tole peinte teintee, une matiere par famille
        q=q&s.libre
        if not q.any(): return
        G=s.F.setdefault(nom,None);G=s.F[nom]=familles(s.col[q],s.ar[q]+1e-9,n) if G is None else G;f=np.linalg.norm(s.col[:,None]-G,axis=2).argmin(1);uv=boite(s.t,rep)
        for i,g in enumerate(G): s.met('%s%d'%(nom,i),q&(f==i),uv,dict(PEINT,teinte=teinte(np.maximum(g*255,16))))
    def colle(s,q,ab,rect,im,e=.006,nom='signes',H=1024):      # plaque : les triangles q coupes au rectangle (a0,a1,b0,b1) du plan deplie ab, image im en points
        A=np.concatenate([s.t,lire(s.B,s.k,'r')[s.I][...,:3]/127.,lire(s.B,s.k,'c')[s.I].astype(float),ab],-1);T=[];a0,a1,b0,b1=rect
        for i in np.where(q)[0]:
            p=list(A[i])
            for d,l,g in((10,a0,1),(10,a1,-1),(11,b0,1),(11,b1,-1)):
                o=[]
                for x,y in zip(p,p[1:]+p[:1]):
                    u,v=(x[d]-l)*g,(y[d]-l)*g
                    if u>=0: o.append(x)
                    if u*v<0: o.append(x+(y-x)*u/(u-v))
                p=o
                if not p: break
            T+=[(p[0],p[j],p[j+1]) for j in range(1,len(p)-1)]
        if not T: raise ValueError('plaque hors de la piece')
        X=np.array(T);X=X[np.linalg.norm(np.cross(X[:,1,:3]-X[:,0,:3],X[:,2,:3]-X[:,0,:3]),axis=1)>1e-8].reshape(-1,12);n=X[:,3:6]/np.maximum(np.linalg.norm(X[:,3:6],axis=1),1e-9)[:,None];p=X[:,:3]+n*e*s.ecart      # de plus loin la profondeur est moins fine : la plaque s'ecarte de 2 cm
        u=np.stack([im[0]+(X[:,10]-a0)/(a1-a0)*(im[1]-im[0]),im[2]+(X[:,11]-b0)/(b1-b0)*(im[3]-im[2])],1)/H;return [p,n,X[:,6:10],u,nom,abs((a1-a0)*(b1-b0))]
    def plaques(s,L):      # toutes les plaques d'une matiere dans un seul morceau
        for nom in dict.fromkeys(l[4] for l in L):
            p,n,c,u=(np.concatenate([l[i] for l in L if l[4]==nom]) for i in range(4));B,mn=s.B,p.min(0);sz=np.maximum(p.max(0)-mn,1e-6);o=dict(s.k,m=TV+nom,n=len(p),i=len(p),w=0,mn=mn.tolist(),sz=sz.tolist());z=np.zeros((len(p),1))
            for q,a in(('p',np.c_[np.round((p-mn)/sz*65535),z]),('r',np.c_[np.round(n*127),z]),('u',u),('c',np.round(c)),('x',np.arange(len(p))[:,None])): B.extend(b'\0'*(-len(B)%4));o[q]=len(B);B.extend(a.astype(TA[q][0] if q in TA else '<u2').tobytes())
            s.O.append(o);s.M[TV+nom]=MA[nom]
    def fin(s):      # ce qui n'a pas change de matiere
        if s.libre.any(): s.O.insert(0,morceau(s.B,s.k,s.libre,s.w[s.libre],s.k['m']))
        return s.O
def tour(t,y0,z0,R): return R*np.abs(np.arctan2(t[...,1]-y0,t[...,2]-z0))      # longueur d'arc depuis le haut : « vers le bas » des deux cotes
def phare(v):
    h=np.stack([-v.n[:,1],v.n[:,0],np.zeros(len(v.n))],1);h/=np.maximum(np.linalg.norm(h,axis=1),1e-9)[:,None];b=np.cross(v.n,h);uv=np.stack([(v.t*h[:,None]).sum(-1),-(v.t*b[:,None]).sum(-1)],-1)/3;mur=(np.abs(v.n[:,2])<.5)&(np.hypot(v.c[:,0],v.c[:,1])>1.5)
    v.met('pierre',mur&v.dans(.16,.39,0,.475)&(v.c[:,2]<19.4),uv);v.met('pierre2',mur&v.dans(.66,.90,0,.08)&(v.c[:,2]<22.6)&(v.ar>.05),uv)
    v.met('pont',(np.abs(v.n[:,2])>.8)&(v.c[:,2]>16)&(v.ar>.02)&(v.col.max(1)<.62),boite(v.t,.7),dict(LARMEE,teinte=teinte((112,112,108))));v.peint('ph',~v.dans(0,.125,.5,.625),3);return []
def cuve(v):
    X,S=v.t[...,0],tour(v.t,-.25,1.7,1.27);corps=v.dans(0,.33,.128,.5);bout=np.abs(v.n[:,0])>.72;cy=np.stack([(X+2.3)/1.95+.5,S/1.95],-1);pl=np.stack([(v.t[...,1]+.25)/1.95+.5,(1.7-v.t[...,2])/1.95+.293],-1);v.met('tole',corps,np.where(bout[:,None,None],pl,cy));v.met('tole2',v.dans(0,.27,0,.128),boite(v.t,.5)+[0,.55],MA['tole']);v.peint('cur',v.col[:,0]>1.6*v.col[:,1],1);v.peint('cu',v.libre,2);L=[]
    for g in(-1,1):
        q=corps&~bout&((v.c[:,1]+.25)*g>0);ab=np.stack([-g*X,S],-1);o=-.35 if g<0 else -.04      # derriere, le tuyau debout passe entre deux plaques
        for a,b,s0,s1,im in((-1.75,-1.13,1.22,1.84,(520,776,296,552)),(-1.03,.33,1.19,1.87,(0,512,296,552)),(.45,1.73,1.19,1.51,(0,640,560,720)),(.45,1.05,1.58,1.835,(648,1024,560,720)),(1.15,1.55,1.60,1.747,(784,1024,464,552))): L.append(v.colle(q,ab,(a+o,b+o,s0,s1),im))
    return L
def distrib(v):
    t=v.t;av=(v.c[:,2]>.1)&(v.c[:,1]<-.42)&((v.n[:,1]<-.5)|(np.abs(v.c[:,0])<.585)&(np.abs(v.c[:,2]-1)<.885));v.met('distrib',av,np.stack([(t[...,0].clip(-.6,.6)+.6)/1.2*.622+.0015,(1.9-t[...,2]).clip(0,1.8)/1.8*.935+.0015],-1));o=v.O[-1];v.B[o['r']:o['r']+o['n']*4]=np.tile(np.int8([0,-127,0,0]),o['n']).tobytes();noir=v.col.max(1)<.25;v.met('jaune',~noir,boite(t,.588),dict(PEINT,teinte=teinte((226,176,84))));v.peint('di',v.libre,1);L=[]
    for g in(-1,1): L.append(v.colle((v.n[:,0]*g>.95)&(v.ar>.01),np.stack([g*t[...,1],-t[...,2]],-1),(-.36,.36,-1.62,-.42),(640,1024,0,640),.004,'distrib'))
    L.append(v.colle((v.n[:,1]>.95)&(v.ar>.01),np.stack([-t[...,0],-t[...,2]],-1),(-.42,.42,-1.36,-.52),(640,1024,640,1024),.004,'distrib'));return L
def citerne(v):
    X,S=v.t[...,0],tour(v.t,0,1.85,.97);u=v.w;corps=v.dans(.62,.76,.12,.26);v.met('inox',corps,np.stack([(X+8.5)/2.54,S/2.54],-1));v.met('inox2',v.dans(.70,.76,.055,.11)&(np.abs(v.n[:,0])>.3),np.stack([v.t[...,1]/2.54,-v.t[...,2]/2.54],-1),MA['inox']);v.met('inox3',v.dans(.18,.225,.09,.13),boite(v.t,.39),MA['inox'])
    v.met('marche',v.dans(0,.375,.25,.32)|v.dans(.125,.25,0,.058),boite(v.t,1.),dict(LARMEE,teinte=teinte((150,150,150))));v.peint('ci',(v.m[:,1]<.13)&(v.m[:,0]<.5)&~(v.dans(.1255,.25,.0625,.125)&(np.ptp(u,axis=1).min(1)>1e-3)),2);v.met('camion',v.dans(.375,.5,.25,.5),np.stack([(u[...,0]*2-.75)*4,(u[...,1]*2-.5)*2],-1))
    ro=v.dans(.344,.5,.817,.964);v.met('roues',ro|v.dans(.125,.25,.0625,.125),np.where(ro[:,None,None],np.stack([(u[...,0]*2048-704)*403/320/1024,(262+((u[...,1]-.5)*4096-1300)*756/600)/1024],-1),np.stack([u[...,0]*8-1,u[...,1]*4-.25],-1)));L=[]
    for g in(-1,1):
        q=corps&(v.c[:,1]*g>0);ab=np.stack([-g*X,S],-1);o=2.15*g      # milieu de la citerne a x = -2,15
        for i in range(5): L.append(v.colle(q,ab,(o-6.25+i*2.5,o-3.75+i*2.5,1.76,1.936),(0,1024,0,72)))
        for a,b,s0,s1,im in((-2.1,2.1,.74,1.593,(0,1024,80,288)),(4.9,5.5,1.15,1.55,(784,1024,296,456)),(-5.5,-5.06,1.12,1.56,(520,776,296,552))): L.append(v.colle(q,ab,(o+a,o+b,s0,s1),im))
    ar=v.dans(.70,.76,.055,.11)&(v.n[:,0]<-.3);L.append(v.colle(ar,np.stack([-v.t[...,1],-v.t[...,2]],-1),(-.3,.3,-1.75,-1.35),(784,1024,296,456)));return L
M={'id_phare':phare,'rp_cuve_gaz':cuve,'nu_distrib':distrib,'vd_citerne':citerne}
def empreinte(B,a): return hashlib.md5(b''.join(lire(B,k,c).tobytes() for co in('near','moyen','far') for k in a['parts'][co] for c in('p','u','c'))+b''.join(rangs(B,k).tobytes() for co in('near','moyen') for k in a['parts'][co])).hexdigest()
def modele(n,fn,j,B,av):
    a=j['assets'][n]
    if any(k['m'].startswith(TV) for k in a['parts']['near']): return print(n,': deja fait')
    e=empreinte(B,a)
    if av is None: return e
    if av.get(n)!=e: raise ValueError('formes changees depuis')
    N,MM,R,F={},{},'',{}
    for co in('near','moyen'):
        O=[]
        for k in a['parts'][co]: v=V(B,k,j['mats'][k['m']],F);v.ecart=1 if co=='near' else 3;L=fn(v);assert sum(o['i'] for o in v.fin())==k['i'],'triangles perdus';v.plaques(L);O+=v.O;MM.update(v.M);R+=' %s %d morceaux, %.0f%% de surface neuve ;'%(co,len(O),100*(1-v.ar[v.libre].sum()/v.ar.sum()))
        N[co]=O
        if n=='id_phare' and co=='near':      # ses versions moyenne et lointaine avaient des trous dans la lanterne : murs, ponts et vitres du pres (1 200 triangles), balustrades de la version moyenne ; de loin une seule matiere, la vieille image sans son metal (elle rendait la pierre noire)
            fin=TV+'ph0';loin=[morceau(B,k,(q:=~np.isin(np.arange(len(v.I)),v.R['ph0'])),v.w[q],TV+'loin')];gros=[o for o in O if o['m']!=fin]
    if n=='id_phare': N['moyen']=gros+[o for o in N['moyen'] if o['m']==fin];N['far']=loin+[morceau(B,k,q:=np.isin(np.arange(len(v.I)),v.R['ph0']),v.w[q],TV+'loin')];MM[TV+'loin']=dict(PEINT,couleur=j['mats'][k['m']]['couleur'],rugosite=.9)
    a['parts'].update(N);j['mats'].update(MM);print(n,':',R);return 1
def pose(note):
    pq=json.load(open(P+'m2_paquets.json'));av={} if note else json.load(open(ICI+'avant.json'))
    if not note:
        for f in sorted(glob.glob(ICI+'images/f6_*.webp')):
            b=open(f,'rb').read();g=P+os.path.basename(f)
            if not os.path.exists(g) or open(g,'rb').read()!=b: ecris(g,b)
    for n,fn in M.items():
        try:
            f=P+pq[n][0];j=json.load(open(f+'.json'));B=bytearray(open(f+'.bin','rb').read());r=modele(n,fn,j,B,None if note else av)
            if note: av[n]=r
            elif r: ecris(f+'.bin',bytes(B));ecris(f+'.json',json.dumps(j,ensure_ascii=False,separators=(',',':')).encode())
        except Exception as e: print('REFUS',n,':',type(e).__name__,e)
    if note: json.dump(av,open(ICI+'avant.json','w'));print(av)
if __name__=='__main__': pose('--empreintes' in sys.argv)
