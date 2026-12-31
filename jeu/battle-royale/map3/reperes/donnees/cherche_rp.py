"""cherche_rp.py : ou la map est vide ; vallon pour l'aqueduc, sommet pour l'observatoire, pente douce pour le cinema"""
import sys,json,math,re,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';sys.path.insert(0,S+'geantes/donnees')
import lieu_gt as LB
from scipy import ndimage as nd
from PIL import Image,ImageDraw
P=S+'final/vite/tout32/pret/';C=json.load(open(P+'m2_carte.json'));G=json.load(open(P+'m2_jeu.json'));H,SS=LB.lis_sol(P+'m2_sol.bin.gz',C);R=LB.R_
PL=json.load(open(P+'../data/m2_placements.json'))
print({k:(type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in PL.items()});print({k:(type(v).__name__,len(v) if hasattr(v,'__len__') else v) for k,v in G.items()});print(H.shape,R)
print('petits',[ (q['nom'],q['centre'][:2]) for q in G['petits']]);print('noms',len(G['noms']))
N=H.shape[0]
def carte(f): im=Image.new('L',(N,N),0);f(ImageDraw.Draw(im));return np.array(im)>0
px=lambda x,y:(x+R,R-y)
ra=open(S+'reduit/applique.py',encoding='utf8').read();garde=set(re.search(r'GRANDS="(.*?)"',ra)[1].split(',')+re.search(r'PETITS="(.*?)"',ra)[1].split(','))|{'LE LAC','LES GÉANTES'}
print('rail',{k:str(v)[:80] for k,v in G['rail'].items()},'C',{k:str(v)[:60] for k,v in C.items() if k not in('inst',)})
occ=np.zeros((N,N),bool);d=[]
def lieux(dr):
    for q in PL['quartiers']+PL['petits']:
        n=q.get('nom')
        if n not in garde: d.append(n);continue
        c=q.get('contour');
        if c: dr.polygon([px(*p[:2]) for p in c],fill=255)
    for q in G['petits']:
        if q.get('contour') and q['nom'] in garde: dr.polygon([px(*p[:2]) for p in q['contour']],fill=255)
ML=carte(lieux);print('ne comptent pas',d)
pts=[];
for f in('campagne/donnees/places.json','guerre/donnees/places.json'):
    pts+=[(q['x'],q['y'],q['nom']) for q in json.load(open(S+f))]
pts+=[(q[0],q[1],'quete') for q in json.load(open(S+'quetes/reserve.json'))]
def scenes(dr):
    for x,y,_ in pts: dr.ellipse([x+R-1,R-y-1,x+R+1,R-y+1],fill=255)
MS=carte(scenes)
def voies(dr):
    for r in G['routes']: dr.line([px(*p[:2]) for p in r],fill=255,width=7)
    for k in('rail','rails','riviere','chemins'):
        v=G.get(k) or C.get(k)
        if v is None: print('pas de',k);continue
        if isinstance(v,dict): v=next(q for q in v.values() if isinstance(q,list) and len(q)>5)
        for r in (v if isinstance(v[0][0],(list,tuple)) else [v]):
            dr.line([px(*p[:2]) for p in r],fill=255,width=26 if k=='riviere' else 8)
MV=carte(voies)
E=lambda M:nd.distance_transform_edt(~M)
dl,ds,dv=E(ML),E(MS),E(MV)
yy,xx=np.mgrid[0:N,0:N];X=xx-R;Y=R-yy;cer=np.hypot(X-120,Y-50)
np.savez_compressed('../essai/libre.npz',dl=dl.astype('f4'),ds=ds.astype('f4'),dv=dv.astype('f4'),H=H.astype('f4'))
base=(cer<940)&(dl>60)&(ds>70)&(H>2)&(np.hypot(X-394,Y+78)>110)&(np.hypot(X-290,Y-330)>150)
# carte
g=np.gradient(nd.gaussian_filter(H,1.5));sh=np.clip(.62+(g[1]-g[0])*.9,.1,1)
im=np.stack([sh*200]*3,-1);im[base]=im[base]*[.7,1.15,.7];im[ML]=im[ML]*[1.2,.7,.7];im[MV]=[240,220,120];im[H<=0]=[90,140,190];im[ds<4]=[255,60,60]
im=Image.fromarray(np.clip(im,0,255).astype('u1'));dr=ImageDraw.Draw(im)
for n,x,y in [(q[0],q[1],q[2]) for q in G['noms']]: dr.text((x+R,R-y),n,fill=(0,0,0))
x0,y0=R+120-960,R-50-960;im=im.crop((int(x0),int(y0),int(x0)+1920,int(y0)+1920));dr=ImageDraw.Draw(im)
for k in range(-800,1100,100):
    dr.line([(k-120+960,0),(k-120+960,8)],fill=(0,0,0));dr.text((k-120+962,8),str(k),fill=(0,0,0));dr.text((2,50-k+960),str(k),fill=(0,0,0));dr.line([(0,50-k+960),(8,50-k+960)],fill=(0,0,0))
im.save('../essai/libre.jpg',quality=85)
