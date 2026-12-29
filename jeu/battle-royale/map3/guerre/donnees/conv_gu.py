"""conv_gu.py [noms] : modeles libres -> ../mod/<nom>.npz (3 niveaux) et ../pret/gu_<nom>_col|arm|nor.webp, avec transport/outils/convertit.py. bash py.sh -I conv_gu.py [noms]"""
import sys,os,re,math,json,numpy as np
S_='/tmp/claude-0/s/676820219990/scratchpad/equipes/';D=S_+'guerre/';PO={};HI={}
def src_(n): return next(p for p in(D+'sk/%s/scene.gltf'%n,S_+'libres/sk/%s/scene.gltf'%n) if os.path.exists(p))
def tourne(A,p,axe,t):
    A=A.copy();c,s=math.cos(t),math.sin(t);R=np.array([[c,-s,0],[s,c,0],[0,0,1]]) if axe=='z' else np.array([[c,0,s],[0,1,0],[-s,0,c]]);A[...,:3]=(A[...,:3]-p)@R.T+p;A[...,3:6]=A[...,3:6]@R.T;return A
def porte(o,A,c):
    P=A[...,:3].reshape(-1,3);a,b=P.min(0),P.max(0)
    if re.search('Glass_Driver|Glass_driver',o.name): PO[c['src']]=(a.copy(),b.copy())
    if re.search('[Tt]runk_?door',o.name) and c.get('malle'):
        h=HI.setdefault(c['src'],np.array([b[0],0,b[2]-.02]));A=tourne(A,h,'y',math.radians(c['malle']))
    q=c.get('porte')
    if q and re.search(q[0],o.name): h=HI.setdefault(c['src'],np.array([a[0] if q[1]=='g' else b[0],(a[1]+b[1])/2,0]) if q[3]=='x' else np.array([(a[0]+b[0])/2,a[1] if q[1]=='g' else b[1],0]));A=tourne(A,h,'z',math.radians(q[2]))
    return A
def note(nom,c,a,b,e,z0):
    if c['src'] in PO: f=D+'donnees/vitres.json';J=json.load(open(f)) if os.path.exists(f) else {};o=np.array([(a[0]+b[0])/2,(a[1]+b[1])/2,z0]);J[nom]=[((q-o)*e).round(3).tolist() for q in PO[c['src']]];json.dump(J,open(f,'w'))
V=(3100,1250,280);AU='SUSPENSION|[Ss]uspension|BOTTOM_UCB|Bottom_UCB|[Ii]nner_|Numberplate|Badges'
def a_(src,**k): return dict(dict(src=src,L=4.4,tour=0,n=V,cote=512,vu=0,bas=1,sauf=AU,sans='adge|umberplate'),**k)
M=dict(avion=dict(src='avion',L=23.5,tour=90,n=(9500,3200,650),cote=64,vu=0,bas=1),
 tentemed=dict(src='tentemed',L=4.0,tour=0,n=(3600,1200,200),cote=1024,nor=1,vu=0,bas=1),
 guerite=dict(src='guerite',L=3.35,tour=0,n=(3000,1000,160),cote=1024,vu=0,bas=1,porte=('^Door|Handle','d',-100,'y')),
 sacs_l=dict(src='sacs_l',L=2.1,tour=0,n=(1176,420,90),cote=512,vu=0,bas=1),sacs_c=dict(src='sacs_c',L=1.38,tour=0,n=(1176,420,90),cote=512,vu=0,bas=1),
 caisse_m=dict(src='caisse_m',L=1.15,tour=0,n=(340,150,36),cote=512,vu=0,bas=1),caisse_v=dict(src='caisse_v',L=1.55,tour=90,n=(420,180,40),cote=512,vu=0,bas=1),caisse_f=dict(src='caisse_f',L=1.4,tour=90,n=(340,150,36),cote=512,vu=0,bas=1),
 baches=dict(src='baches',L=2.5,tour=0,n=(3200,1000,160),cote=1024,vu=0,bas=1),
 para=dict(src='para',L=7.6,tour=0,n=(1900,800,200),cote=512,vu=0,bas=1),largage=dict(src='largage',L=1.7,tour=0,n=(1500,700,160),cote=512,vu=0,bas=1),
 radio=dict(src='radio',L=1.7,tour=90,n=(2400,800,140),cote=1024,vu=0,bas=1),antenne=dict(src='antenne',L=1.3,tour=0,n=(1700,600,140),cote=256,vu=0,bas=1),
 helico=dict(src='helico',L=12.6,tour=90,n=(3700,1500,360),cote=1024,vu=0,bas=1),char=dict(src='char',L=4.7,tour=90,n=(4300,1500,400),cote=1024,vu=0,bas=1,sauf='^Object_[34]$'),
 camion_a=dict(src='citerne4',boite=((-4.35,-9,-9),(-1.6,9,9)),L=6.4,tour=90,n=(3900,1500,300),cote=1024,vu=0,bas=1),
 valise_a=dict(src='valise_a',L=.78,tour=0,n=(340,150,36),cote=256,vu=0,bas=1),valise_b=dict(src='valise_b',L=.66,tour=0,n=(340,150,36),cote=256,vu=0,bas=1),
 jerry=dict(src='jerry',L=.35,tour=0,n=(260,120,30),cote=256,vu=0,bas=1),groupe=dict(src='groupe',L=1.0,tour=0,n=(1500,600,140),cote=512,vu=0,bas=1),secours=dict(src='secours',L=.45,tour=0,n=(340,150,36),cote=256,vu=0,bas=1),
 auto_a=a_('voiture5',L=4.55),auto_b=a_('voiture2',malle=62),auto_c=a_('voiture3',malle=62),auto_d=a_('voiture4',L=4.35),auto_e=a_('camionnette1',L=5.0))
t=open(S_+'transport/outils/convertit.py',encoding='utf8').read().split("if __name__=='__main__'")[0]
t=t.replace('from table import M','').replace("D=Q+'transport/'","D=Q+'guerre/'").replace("filepath=Q+'libres/sk/'+c['src']+'/scene.gltf'","filepath=src_(c['src'])").replace('        if not len(A): continue\n','        if not len(A): continue\n        A=porte(o,A,c)\n',1)
t=t.replace("    A=A.copy();A[...,:3]=((A[...,:3]@R)","    note(nom,c,a,b,e,z0)\n    A=A.copy();A[...,:3]=((A[...,:3]@R)",1);exec(t)
lu=lambda c:c@np.array([.3,.59,.11]);T3=lambda *c:np.array(c,float)/255
def teinte(n,c):
    c=c.astype(float)/255;l=lu(c)[...,None];b=np.asarray(Image.fromarray((SAL*255).astype('u1')).resize(c.shape[:2][::-1]),float)[...,None]/255
    if n=='tentemed': c=c*.45+np.clip(l*2.3,0,1)*T3(178,170,128)*.75
    if n=='guerite': c=c*T3(196,188,148)
    if n=='char': c=np.clip(l*1.55+.05,0,1)*(T3(168,104,66)*b+T3(142,136,104)*(1-b))
    if n=='secours': w=(c[...,:1]>.36)&(c[...,1:2]<c[...,:1]*.42);c=np.where(w,l*T3(60,190,95)*1.7,c)
    if n in('baches','para'): c=np.clip(c*1.45,0,1)*T3(250,240,205)
    if n=='camion_a': c=c*.30+np.clip(l*2.6+.06,0,1)*T3(164,156,112)*.80
    if n in('sacs_l','sacs_c'): c=np.clip(l*2.3+.04,0,1)*T3(214,196,150)
    if n=='antenne': c=(.42+.25*b)*np.ones_like(c)*T3(235,236,232)
    if n=='auto_e':
        for k,(x,y,s) in json.load(open(D+'mod/auto_e.pos.json')).items():
            if 'bodym' in k: q=c[y:y+s,x:x+s];w=lu(q)[...,None];c[y:y+s,x:x+s]=np.where(w<.30,(.62+w)*T3(196,182,146),q)
    if n in('caisse_v','jerry'): c=np.clip(c*1.25,0,1)
    return (np.clip(c,0,1)*255).astype('u1')
def images(n):
    z=np.load(D+'mod/%s_img.npz'%n);c=M[n]['cote'];w=lambda a,s,k,q:Image.fromarray(a).resize((k,k),Image.LANCZOS).save(D+'pret/gu_%s_%s.webp'%(n,s),quality=q,method=6)
    w(teinte(n,z['co']),'col',c,78);w(z['ar'],'arm',max(128,c//2),66)
    if z['no'].ndim==3: w(z['no'],'nor',max(256,c//2),74)
if __name__=='__main__':
    os.makedirs(D+'mod',exist_ok=True)
    for n in([a for a in sys.argv[1:] if a in M] or list(M)):
        try: cree(n);n=='avion' or images(n)
        except Exception as e: import traceback;traceback.print_exc(limit=3);print('RATE',n,e,flush=True)
    print('images %.2f Mo'%(sum(os.path.getsize(D+'pret/'+f) for f in os.listdir(D+'pret'))/1e6))
