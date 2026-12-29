"""vrais.py : les vrais modeles gratuits (mod/*.npz) poses par nos outils. Avant d'un vehicule vers +x, face d'un stand vers -y, z=0 au sol. Matieres ind_tv_gf_<nom>, images faites par outils/peint_gf.py."""
import os,json,math,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/fete29/';MATT={}
# a : degres a tourner ; b : boite gardee (x),(y),(z) ; k : taille ; m : modele d'origine
T={'arcade_a':dict(a=-90),'cafe':dict(a=-90),'glaces_b':dict(a=-90),'jukebox':dict(a=-90),'snack_c':dict(a=-90),'snack_r':dict(a=-90),'camion_glace':dict(a=-30,k=1.08),'billard':dict(b=(None,None,(-1,1.232)),kz=.84/1.220),
 'caravane_snack':dict(m='caravanes_n',b=((-2.3,.7),None,None)),'caravane_n':dict(m='caravanes_n',b=((.7,9),None,None),a=90),'cheval':dict(a=180,k=.62)}
_Z={}
def lv(n,i):
    if (n,i) in _Z: return _Z[n,i]
    c=T.get(n,{});z=np.load(D+'mod/%s.npz'%c.get('m',n));g=math.radians(c.get('a',0));co,s=math.cos(g),math.sin(g);R=np.array([[co,s,0],[-s,co,0],[0,0,1.]]);O=[]
    for j in range(3):
        A=z['n%d'%j].astype(float);p=A[...,:3].mean(1);w=np.ones(len(A),bool)
        for e,b in enumerate(c.get('b',())):
            if b: w&=(p[:,e]>b[0])&(p[:,e]<b[1])
        A=A[w].copy();A[...,:3]=A[...,:3]@R;A[...,3:6]=A[...,3:6]@R;O.append(A)
    P=O[0][...,:3].reshape(-1,3);a,b=P.min(0),P.max(0);m=np.array([(a[0]+b[0])/2,(a[1]+b[1])/2,a[2]])
    for j,A in enumerate(O): A[...,:3]=(A[...,:3]-m)*c.get('k',1.)*np.array([1,1,c.get('kz',1.)]);_Z[n,j]=A
    return _Z[n,i]
def boite(n): P=lv(n,0)[...,:3].reshape(-1,3);return P.min(0),P.max(0)
def mat(t):
    k='ind_tv_gf_'+t;MATT[k]=dict(couleur='tv_gf_%s_col.webp'%t,rugosite_metal='tv_arm_gf_%s.webp'%t,rugosite=.5,metal=0.,verre=False);return k
def met(B,n,x=0.,y=0.,z=0.,a=0.,niv=None,tex=None,k=1.):
    A=lv(n,(0 if B.pres else 1 if B.moyen else 2) if niv is None else niv);g=math.radians(a);co,s=math.cos(g),math.sin(g);R=np.array([[co,s,0],[-s,co,0],[0,0,1.]])
    B.tri(mat(tex or T.get(n,{}).get('m',n)),((A[...,:3]*k)@R+np.array([x,y,z])).reshape(-1,3),(A[...,3:6]@R).reshape(-1,3),A[...,6:8].reshape(-1,2),0,np.arange(len(A)*3).reshape(-1,3))
def objet(n,col='boite',h=None,dz=0.,tex=None,lampes=(),extra=None):
    """col : 'boite' = une boite jusqu'a h ; 'stand' = comptoir jusqu'a h et toit ; 'voiture' ; ou la liste des boites"""
    from lib_vt import SOL
    def f(B):
        met(B,n,z=dz,tex=tex);extra and extra(B)
        if not B.pres: return
        a,b=boite(n);i=.06;L=col
        if col=='boite': L=[(a[0]+i,b[0]-i,a[1]+i,b[1]-i,0,(h or b[2]-.05)+dz)]
        elif col=='stand': L=[(a[0]+i,b[0]-i,a[1]+i,b[1]-i,0,h),(a[0]+i,b[0]-i,a[1]+i,b[1]-i,b[2]-.32,b[2]-.05)]
        for q in L: B.bloc(SOL,*q)
        for l in lampes: B.lampes.append((*l,(1.9,1.75,1.5),7.,False))
    return f
def cheval(B,x,y,z,a,t,t2=None,k=1.,mat_=True,H=3.2):
    """le vrai cheval de bois, meme signature que l'ancien ; trois couleurs"""
    import lib_vt as LV
    tx={LV.ROUGE:'cheval_r',LV.BLEU:'cheval_b',LV.CIELP:'cheval_b'}.get(t2,'cheval');met(B,'cheval',x,y,z+.25*k,a,tex=tx,k=k)
    if mat_: B.tube([(x,y,z),(x,y,z+H)],.034,LV.PE,7 if B.pres else 4,LV.JAUNE)
def places(B):
    """le marquage du parking : dix places de 2,85 m, une butee de beton au fond de chacune"""
    from lib_vt import SOL,PE,BL_,MB
    n=10;w=2.85;X=[-n*w/2+w*i for i in range(n+1)];q="xXyYZ" if B.pres else "Z"
    for x in X: B.boite(SOL,x-.06,x+.06,-2.7,2.45,-.05,.034,PE,q,BL_)
    B.boite(SOL,X[0]-.06,X[-1]+.06,2.45,2.57,-.05,.034,PE,q,BL_)
    for x in X[:-1]:
        B.loin or B.boite(SOL,x+.5,x+w-.5,2.15,2.32,-.05,.13,MB,"xXyYZ");B.pres and B.bloc(SOL,x+.5,x+w-.5,2.15,2.32,0,.13)
def finit(f):
    """les matieres des vrais modeles dans la liste du paquet"""
    if not MATT: return
    p=D+'pret/'+f+'.json';j=json.load(open(p));us={q['m'] for a in j['assets'].values() for L in a['parts'].values() for q in L};j['mats'].update({m:MATT[m] for m in us if m in MATT});json.dump(j,open(p,'w'),ensure_ascii=False,separators=(',',':'));print(f,'matieres absentes :',[m for m in us if m not in j['mats']])
