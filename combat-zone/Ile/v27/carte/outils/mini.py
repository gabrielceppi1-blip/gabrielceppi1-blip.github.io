# mini.py: the small map, from the ground that is built (same colours as the plan) -> pret/m2_mini.webp, 1024 x 1024, north up, from -768 to 768
import gzip,json,numpy as np
from PIL import Image,ImageDraw,ImageFilter
C='/tmp/claude-0/s/676820219990/scratchpad/v27/carte/';N=1537;n=N*N
D=np.frombuffer(gzip.open(C+__import__('os').environ.get('PRET','pret')+'/m2_sol.bin.gz').read(),'u1');v=(D[:n].astype(np.uint16)|(D[n:2*n].astype(np.uint16)<<8)).reshape(N,N);H=np.cumsum(v.astype(np.uint32),1)%65536/65535*166-16
m=lambda k:D[n*k:n*(k+1)].reshape(N,N).astype(float)/255
sable,roc,ton,bois,neige,voie,arbre=m(3),m(4),m(5),m(7),m(8),m(9),m(12)
gx=np.gradient(H,axis=1);gz=np.gradient(H,axis=0);l=1/np.sqrt(1+gx**2+gz**2);om=np.clip((-gx*-.55+-gz*-.45+.75)*l,0.35,1.15)[...,None]
c=np.zeros((N,N,3))+[126,186,74];mix=lambda c,k,q:c*(1-k[...,None])+np.array(q)*k[...,None]
c=c*(.92+.0022*np.clip(H,0,60))[...,None];c=mix(c,np.clip(np.maximum(bois*.55,arbre*.95),0,1),[62,122,52]);c=mix(c,sable,[232,212,150]);c=mix(c,np.clip(roc*1.3,0,1),[150,132,108]);c=mix(c,neige,[240,246,250]);c=c*om*1.02
r=voie>.5;q=np.where(ton[...,None]>.8,[238,232,216],np.where(ton[...,None]>.5,[196,194,186],[214,190,150]));c=np.where(r[...,None],q,c)
J=json.load(open(C+__import__('os').environ.get('PRET','pret')+'/m2_carte.json'));G=json.load(open(C+__import__('os').environ.get('PRET','pret')+'/m2_reseau.json'));F=json.load(open(C+'data/fiches.json'))['fiches']
eau=np.clip(-H/7,0,1)[...,None];sea=np.array([98,196,214])*(1-eau)+np.array([38,124,176])*eau;c=np.where((H<0)[...,None],sea,c)
im=Image.fromarray(np.clip(c,0,255).astype('u1')).resize((2048,2048),Image.LANCZOS);d=ImageDraw.Draw(im);k=2048/1536;p=lambda x,y:((x+768)*k,(768-y)*k)
for a in J['lacs']:
    s=Image.new('L',(2048,2048));ImageDraw.Draw(s).polygon([p(*q) for q in a['contour']],fill=255)
    if not a['gele']: s=Image.fromarray(np.where(np.asarray(Image.fromarray(((H<a['niveau'])*255).astype('u1')).resize((2048,2048)))>127,np.asarray(s),0).astype('u1'))
    im.paste((214,236,246) if a['gele'] else (70,160,204),mask=s)
if J['ile'] if 'ile' in J else False: pass
R=J['riviere']
for a,b in zip(R,R[1:]): d.line([p(a[0],a[1]),p(b[0],b[1])],fill=(86,176,216),width=17)
W=G['W']
for w in W:
    if w['rail']: continue
    L=[p(x,-z) for x,z in w['P']];col=(250,244,228) if w['genre']!='chemin' else (224,200,158);d.line(L,fill=(120,104,80),width=int(w['l']*k)+4,joint='curve')
for w in W:
    if w['rail']: continue
    L=[p(x,-z) for x,z in w['P']];d.line(L,fill=(250,244,228) if w['genre']!='chemin' else (228,204,160),width=max(3,int(w['l']*k)),joint='curve')
w=[w for w in W if w['rail']][0];f=w['f'];L=[p(x,-z) for x,z in w['P']]
for i in range(1,len(L)):
    if f[i]=='2':
        if i//6%2: d.line([L[i-1],L[i]],fill=(60,56,52),width=3)
    else: d.line([L[i-1],L[i]],fill=(48,44,42),width=8)
for i in range(1,len(L)):
    if f[i]!='2' and i//5%2: d.line([L[i-1],L[i]],fill=(240,240,236),width=3)
import math
T={'maison':(206,92,58),'mitoy':(222,132,74),'pavil':(206,92,58),'immeu':(142,150,160),'chate':(120,118,120),'conte':(196,120,60),'gare_':(86,116,150),'stade':(150,150,150)}
for b in J['bat']:
    if b['n'].startswith(('jardin','cour_','parc_','champ','stade_terrain','quai','gare_quais')): continue
    a0,b0,a1,b1=F[b['n']]['pied'];t=math.radians(b['tour']);P=[p(b['x']+u*math.cos(t)-v*math.sin(t),b['y']+u*math.sin(t)+v*math.cos(t)) for u,v in((a0,b0),(a1,b0),(a1,b1),(a0,b1))];d.polygon(P,fill=T.get(b['n'][:6].rstrip('_'),T.get(b['n'][:5],(128,132,138))),outline=(52,44,40))
im.resize((1024,1024),Image.LANCZOS).save(C+__import__('os').environ.get('PRET','pret')+'/m2_mini.webp',quality=88);print('mini-carte',__import__('os').path.getsize(C+__import__('os').environ.get('PRET','pret')+'/m2_mini.webp')//1000,'Ko')
