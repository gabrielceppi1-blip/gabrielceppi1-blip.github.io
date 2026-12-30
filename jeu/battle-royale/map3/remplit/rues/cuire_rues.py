"""cuire_rues.py <debut> <fin> : cuit/<k>.npz par lieu (22 quartiers puis 9 shops), axes de la map, 4 cases par metre : mur (hauteur d'homme), toit (rien a poser dessous), ap (epaisseur des dalles de batiments), vo (1 chaussee, 2 trottoir ou place, 3 bordure et reste), dz (hauteur du trottoir au-dessus du sol)."""
import sys,os,gzip;sys.path.insert(0,'..');A=sys.argv[:]
from outil import *
from PIL import Image,ImageDraw
P,DD='avant/pret','avant/data';SRC=open(S+'final/flotte.py').read().split('\nout=[]')[0].split('\nIN=[')[0];sys.argv=['f',P,'126,766','20'];g={'__name__':'x'};exec(compile(SRC,'f','exec'),g)
X=Map(P,DD);J=json.load(open(P+'/m2_voies.json'));B=gzip.open(P+'/m2_voies.bin.gz').read();K=4
def ctx():
    for q in X.PL['quartiers']:
        c=q['centre'];r=max(math.hypot(a-c[0],b-c[1]) for a,b in q['contour']);yield q['nom'],c[0],c[1],min(150,int(r)+10)
    for i,s in enumerate(X.PL['shops']): yield 'SHOP%d'%i,s[0],s[1],55
def sols(e): return X.H[np.clip(np.rint(R_-e[:,1]),0,2560).astype(int),np.clip(np.rint(e[:,0]+R_),0,2560).astype(int)]
if __name__=='__main__':
    os.makedirs('cuit',exist_ok=True)
    for k,(nom,cx,cy,R) in enumerate(ctx()):
        if not int(A[1])<=k<int(A[2]): continue
        w=2*R*K;I={n:Image.new('F' if n in('ap','dz') else 'L',(w,w),0) for n in('mur','toit','ap','vo','dz')};D={n:ImageDraw.Draw(i) for n,i in I.items()};px=lambda t:np.stack([(t[...,0]-cx+R)*K,(cy+R-t[...,1])*K],-1);L=[]
        for n,l in X.C['inst'].items():
            if n not in g['KIT'] or not n.startswith(('entrepot','immeuble','cheminee','ch_','gm_couvert','gu_bunker','gu_cave','gu_passage')): continue
            for q in l:
                if q[2]<-100 or math.hypot(q[0]-cx,q[1]-cy)>R*1.42+30: continue
                t=g['tourne'](g['col'](n),q)
                if not len(t): continue
                m=(t[:,:,0].max(1)>cx-R)&(t[:,:,0].min(1)<cx+R)&(t[:,:,1].max(1)>cy-R)&(t[:,:,1].min(1)<cy+R);t=t[m]
                if not len(t): continue
                z=sols(t.mean(1));no=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);pl=np.abs(no[:,2])>.7*np.linalg.norm(no,axis=1);L.append((t[:,:,2].max(1)-z,t[:,:,2].min(1)-z,pl,px(t)))
        if L:
            h,b,f,p=(np.concatenate([q[i] for q in L]) for i in range(4))
            for i in np.argsort(h):
                v=[tuple(e) for e in p[i]]
                if f[i] and -.1<h[i]<.45: D['ap'].polygon(v,fill=float(max(0,(h[i]+b[i])/2)))
                elif h[i]>=.35 and b[i]<=2.3: D['mur'].polygon(v,fill=1);D['mur'].line(v+v[:1],fill=1)
                if b[i]>1.9: D['toit'].polygon(v,fill=1)
        V=[]
        for f in J:
            c=3 if f['n']=='bordure' or f['n']=='ballast' else 1 if f['n'].startswith('chaussee') else 2 if f['n'].startswith('dalle') else 0
            if not c or f['mn'][0]>cx+R or f['mn'][0]+f['sz'][0]<cx-R or -f['mn'][2]<cy-R or -f['mn'][2]-f['sz'][2]>cy+R: continue
            v=np.frombuffer(B,'<u2',f['nv']*3,f['p']).reshape(-1,3)/65535*np.array(f['sz'])+np.array(f['mn']);t=np.stack([v[:,0],-v[:,2],v[:,1]],1)[np.frombuffer(B,'<u2',f['ni'],f['x']).reshape(-1,3)];V.append((c,t))
        for c,t in sorted(V,key=lambda e:{1:0,2:1,3:2}[e[0]]):
            e=t.mean(1);m=(np.abs(e[:,0]-cx)<R)&(np.abs(e[:,1]-cy)<R)
            if not m.any(): continue
            t,e=t[m],e[m];o=np.array([X.sol(*q[:2]) for q in e]) if c==2 else np.zeros(len(t))
            for v,dz in zip(px(t),e[:,2]-o):
                v=[tuple(q) for q in v];D['vo'].polygon(v,fill=c)
                if c==2 and -.1<dz<.5: D['dz'].polygon(v,fill=float(dz))
        Z={n:np.array(i,'f2' if n in('ap','dz') else 'u1') for n,i in I.items()};np.savez_compressed('cuit/%d.npz'%k,c=[cx,cy,R],**Z);d=Z['dz'][Z['vo']==2]
        print(k,nom,R,'mur',int(Z['mur'].sum()/16),'toit',int(Z['toit'].sum()/16),'chaussee',int((Z['vo']==1).sum()/16),'trottoir',len(d)//16,'dz',np.round(np.percentile(d,[5,50,95]),2) if len(d) else '')
