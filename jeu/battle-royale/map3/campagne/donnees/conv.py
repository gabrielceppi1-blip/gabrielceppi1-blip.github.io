"""conv.py [noms] : modeles libres (sk/) -> mod/<nom>.npz (3 niveaux) et pret/ca_<nom>_col|arm|nor.webp, avec transport/outils/convertit.py ; portes ouvertes, cotes a nous. bash ../../petits3/donnees/py.sh conv.py [noms]"""
import sys,os,re,math,numpy as np
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/campagne/';os.makedirs(D+'mod',exist_ok=True)
CA=(4600,1500,320)
HI={};PO={}
def note(nom,c,a,b,e,z0):
    if c['src'] in PO: q=PO[c['src']];f=D+'donnees/portes.json';J=json.load(open(f)) if os.path.exists(f) else {};J[nom]=[round(float((q[0]-(a[0]+b[0])/2)*e),3),round(float((q[1]-(a[1]+b[1])/2)*e),3),round(float(q[2]*e),2)];json.dump(J,open(f,'w'))
def porte(o,A,c):
    """opens the door leaf: c['porte']=(name, hinge side 'g' or 'd', degrees) ; the first piece met gives the hinge to the others"""
    q=c.get('porte')
    if not q or not re.search(q[0],o.name): return A
    P=A[...,:3].reshape(-1,3);a,b=P.min(0),P.max(0);PO.setdefault(c['src'],((a[0]+b[0])/2,(a[1]+b[1])/2,b[0]-a[0]));h=HI.setdefault(c['src'],np.array([a[0] if q[1]=='g' else b[0],(a[1]+b[1])/2,0]));t=math.radians(-q[2] if q[1]=='g' else q[2]);R=np.array([[math.cos(t),math.sin(t),0],[-math.sin(t),math.cos(t),0],[0,0,1]]);A=A.copy();A[...,:3]=(A[...,:3]-h)@R+h;A[...,3:6]=A[...,3:6]@R;return A
def panneau(A,K,mats):
    """billboard: narrower (two posters side by side), and its post half as high"""
    A=A.copy();z0=A[...,2].min();z=A[...,2]-z0;A[...,1]*=.50;c=7.2;A[...,2]=np.where(z<c,z*.42,z-c+c*.42)+z0;return A,K
M=dict(cabanon4=dict(src='cabanon4',L=3.42,porte=('^Object_5[123]$','d',105),tour=0,n=CA,cote=1024,nor=1,vu=0,bas=1),
 cabanon1=dict(src='cabanon1',L=7.6,tour=0,n=CA,cote=1024,nor=1,vu=0,bas=1,porte=('^Door','g',100)),
 cabane3=dict(src='cabane3',L=4.4,tour=0,n=CA,cote=1024,nor=1,vu=0,bas=1,porte=('^Door','d',105)),
 cabane4=dict(src='cabane4',L=6.83,tour=0,n=CA,cote=1024,nor=1,vu=0,bas=1,porte=('^Door','d',105)),
 niche=dict(src='cabane2',L=.92,tour=0,n=(1200,400,90),cote=512,vu=0,bas=1),
 cloture_a=dict(src='cloture5',L=4.0,tour=0,n=(700,240,60),cote=512,garde='Cube_1',vu=0,bas=1),
 cloture_b=dict(src='cloture6',L=2.6,tour=90,n=(1500,420,80),cote=512,garde='Fence2|Post',vu=0,bas=1),
 brouette=dict(src='brouette4',L=1.65,tour=90,n=(1274,420,90),cote=512,vu=0),
 arrosoir=dict(src='brouette2',L=.52,tour=0,n=(700,220,60),cote=256,garde='watering',vu=0,bas=1),
 beche=dict(src='brouette2',L=1.05,tour=0,n=(420,160,40),cote=256,garde='shovel2',vu=0,bas=1),
 panneau=dict(src='affiche5',L=5.45,tour=90,n=(1665,800,160),cote=1024,vu=0,bas=1,avant=panneau),
 vendre=dict(src='affiche_b4',L=1.9,tour=0,n=(1026,420,60),cote=512,vu=0,bas=1),
 gasoline=dict(src='motel3',L=2.8,tour=0,n=(1370,500,90),cote=1024,vu=0,bas=1),
 pompes=dict(src='station1',L=5.05,tour=90,n=(4200,1300,260),cote=1024,sauf='zzz',sans='Atributs|Bilding',bas=1),
 tablepique=dict(src='tablepique4',L=1.8,tour=0,n=(1300,420,90),cote=512,vu=0,bas=1),
 abribus=dict(src='abribus5',L=3.9,tour=0,n=(1038,420,90),cote=1024,vu=0,bas=1))
t=open(D+'../transport/outils/convertit.py',encoding='utf8').read().split("if __name__=='__main__'")[0]
t=t.replace('from table import M','').replace("D=Q+'transport/'","D=Q+'campagne/'").replace("Q+'libres/sk/'","Q+'campagne/sk/'").replace('        if not len(A): continue\n','        if not len(A): continue\n        A=porte(o,A,c)\n',1)
t=t.replace("    A=A.copy();A[...,:3]=((A[...,:3]@R)","    note(nom,c,a,b,e,z0)\n    A=A.copy();A[...,:3]=((A[...,:3]@R)",1)
exec(t)
from PIL import Image
def images(n):
    z=np.load(D+'mod/%s_img.npz'%n);c=M[n]['cote'];w=lambda a,s,k,q:Image.fromarray(a).resize((k,k),Image.LANCZOS).save(D+'pret/ca_%s_%s.webp'%(n,s),quality=q,method=6)
    w(z['co'],'col',c,80);w(z['ar'],'arm',max(256,c//2),70)
    if z['no'].ndim==3: w(z['no'],'nor',max(256,c//2),78)
if __name__=='__main__':
    L=[a for a in sys.argv[1:] if a in M] or list(M)
    if 'cabanon4' in L:
        bpy.ops.wm.read_factory_settings(use_empty=True);bpy.ops.import_scene.gltf(filepath=D+'sk/cabanon4/scene.gltf');bpy.context.view_layer.update()
        for o in bpy.context.scene.objects:
            if o.type=='MESH': A,_=lit(o);P=A[...,:3].reshape(-1,3);print('   c4',o.name,len(A),P.min(0).round(2).tolist(),P.max(0).round(2).tolist())
    for n in L:
        try: cree(n);images(n)
        except Exception as e: import traceback;traceback.print_exc(limit=3);print('RATE',n,e,flush=True)
    print('images %.2f Mo'%(sum(os.path.getsize(D+'pret/'+f) for f in os.listdir(D+'pret'))/1e6))
