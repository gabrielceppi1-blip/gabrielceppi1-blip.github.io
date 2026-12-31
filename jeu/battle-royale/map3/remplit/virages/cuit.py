"""cuit.py <pret> [poser] : les masques cuits de rues/ et rues3/ (et leurs copies de geantes3/) portent la chaussee : autour des virages retraces, on la repeint avec les formes de <pret> (code de rues/cuire_rues.py). Ecrit virages/cuit/ ; « poser » garde l'ancien dans avant/ et met le neuf."""
import sys,json,gzip,os,glob,shutil,numpy as np
from PIL import Image,ImageDraw
import arrondi as A
D=A.D;S=D+'../../';P=sys.argv[1].rstrip('/')+'/';K=4;J=json.load(open(P+'m2_voies.json'));B=gzip.open(P+'m2_voies.bin.gz').read();AV=json.load(open(S+'final/etat/pret/m2_reseau.json'))['W']
Z_=[]      # la ou une route a bouge : les courbes neuves (40 premiers metres), et les bouts de rue coupes
W=A.vieilles() if not sys.path.insert(0,S+'serre') else 0
for c in json.load(open(D+'choix.json')):
    if c['route']=='p2': continue      # elle ne fait que s'affiner
    Z_.append(np.array(c['pts'])[:42]);Z_+=[W[n][1][a:b+1] for n,a,b in c['coupe']]
Z_=np.concatenate(Z_)
for f in sorted(glob.glob(S+'remplit/rues/cuit/*.npz')+glob.glob(S+'remplit/rues3/cuit/*.npz')+glob.glob(S+'remplit/geantes3/cuit/*.npz')):
    z=dict(np.load(f))
    if 'vo' not in z: continue
    cx,cy,R=map(float,z['c']);q=Z_[(np.abs(Z_-[cx,cy])<R+9).all(1)]
    if not len(q): continue
    w=len(z['vo']);v=Image.new('L',(w,w));m=Image.new('L',(w,w));d=ImageDraw.Draw(v);e=ImageDraw.Draw(m);px=lambda t:np.stack([(t[...,0]-cx+R)*K,(cy+R-t[...,1])*K],-1);r=8*K;[e.ellipse((a-r,b-r,a+r,b+r),fill=1) for a,b in px(q)];V=[]
    for g in J:
        c=3 if g['n'] in('bordure','ballast') else 1 if g['n'].startswith('chaussee') else 2 if g['n'].startswith('dalle') else 0
        if not c or g['mn'][0]>cx+R or g['mn'][0]+g['sz'][0]<cx-R or -g['mn'][2]<cy-R or -g['mn'][2]-g['sz'][2]>cy+R: continue
        p=np.frombuffer(B,'<u2',g['nv']*3,g['p']).reshape(-1,3)/65535*np.array(g['sz'])+np.array(g['mn']);V.append((c,np.stack([p[:,0],-p[:,2]],1)[np.frombuffer(B,'<u4' if g['nv']>65535 else '<u2',g['ni'],g['x']).reshape(-1,3)]))
    for c,t in sorted(V,key=lambda e:{1:0,2:1,3:2}[e[0]]):
        for p in px(t[(np.abs(t.mean(1)-[cx,cy])<R).all(1)]): d.polygon([tuple(a) for a in p],fill=c)
    m=np.array(m)>0;n=np.where(m,np.array(v),z['vo']).astype(z['vo'].dtype);ch=int((n!=z['vo']).sum()/K/K);hors=int((np.array(v)!=z['vo'])[~m].sum()/K/K);z['vo']=n;o=f.split('remplit/')[-1];os.makedirs(os.path.dirname(D+'cuit/'+o),exist_ok=True);np.savez_compressed(D+'cuit/'+o,**z);print(o,'chaussee changee',ch,'m2 ; ecart ailleurs (temoin)',hors,'m2')
    if 'poser' in sys.argv: os.makedirs(os.path.dirname(D+'avant/'+o),exist_ok=True);os.path.exists(D+'avant/'+o) or shutil.copy(f,D+'avant/'+o);shutil.copy(D+'cuit/'+o,f)
