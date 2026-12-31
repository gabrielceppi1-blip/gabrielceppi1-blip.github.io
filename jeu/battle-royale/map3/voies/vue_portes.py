"""vue_portes.py [dossier pret] [liste d'indices] : chaque porte de ville vue de dessus, avec les vraies formes des routes -> vue_portes_1.png …"""
from bases import *
import gzip
from PIL import Image,ImageDraw
exec('def lis_sol'+open(S+'beton/donnees/lieu_bf.py',encoding='utf8').read().split('def lis_sol')[1].split('PIED=')[0])
A=(os.environ.get('PRET') or S+'final/etat/pret').rstrip('/')+'/'
C=json.load(open(A+'m2_carte.json'));_,K=lis_sol(A+'m2_sol.bin.gz',C);H=np.load(S+'serre/sol_neuf.npz')['H']
PO=json.load(open('portes.json'));IX=[int(a) for a in sys.argv[1].split(',')] if len(sys.argv)>1 and sys.argv[1]!='tout' else range(len(PO));Z,R,L=5,34,340
J=json.load(open(A+'m2_voies.json'));B=gzip.open(A+'m2_voies.bin.gz').read();T_=[]
P0=np.array([[p['x'],p['y']] for p in PO]);co=lambda f:{'chaussee':(96,98,104),'bordure':(205,205,200),'ballast':(120,96,76),'rail_loin':(40,36,36),'platelage':(150,110,70)}.get(f['n'].split()[0])
for f in J:
    c=co(f)
    if c is None and not f.get('lieu'): continue
    mn,sz=f['mn'],f['sz'];
    if (np.hypot(np.clip(P0[:,0],mn[0],mn[0]+sz[0])-P0[:,0],np.clip(-P0[:,1],mn[2],mn[2]+sz[2])+P0[:,1])>48).all(): continue
    w=4 if f['nv']>65535 else 2;V=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(sz)+np.array(mn);X=np.frombuffer(B,'<u%d'%w,f['ni'],f['x']).reshape(-1,3)
    if c is None: c={'sol_asphalte':(78,80,92),'sol_paves':(170,150,130)}.get(f['m'],(188,184,176))
    c2=c if f['ni'] else c;T_.append((V[:,[0,2]]*[1,-1],V[:,1],X,c,bool(f.get('lieu')) or None))
O=[]
g=np.gradient(H);sh=np.clip(1+(-g[1]+g[0])*.8,.5,1.4);k=K[7][...,None]/255.;im=((np.array([120,145,85])*(1-k)+np.array([176,168,150])*k)*sh[...,None]).clip(0,255).astype('u1');G=Image.fromarray(im)
for i in IX:
    p=PO[i];x0,y0=p['x'],p['y'];a,b=x0+1280,1280-y0;I=G.crop((int(a-R),int(b-R),int(a+R),int(b+R))).resize((L,L));d=ImageDraw.Draw(I)
    for V,hh,X,c,li in T_:
        q=V[X].mean(1);m=(np.abs(q[:,0]-x0)<R+3)&(np.abs(q[:,1]-y0)<R+3)
        for t in X[m]: d.polygon([((V[v,0]-x0+R)*Z,(y0+R-V[v,1])*Z) for v in t],fill=c)
    d.ellipse((L/2-4,L/2-4,L/2+4,L/2+4),outline=(255,0,0),width=2);d.text((5,4),'%d %s %s'%(i,p['lieu'],p['voie']),fill=(255,255,0));O.append(I)
for z in range(0,len(O),20):
    s=O[z:z+20];W_=Image.new('RGB',(5*(L+4),((len(s)+4)//5)*(L+4)));[W_.paste(I,((j%5)*(L+4),(j//5)*(L+4))) for j,I in enumerate(s)];W_.save('vue_portes_%d.png'%(z//20+1))
print(len(O))
