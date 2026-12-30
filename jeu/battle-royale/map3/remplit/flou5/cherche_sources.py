"""cherche_sources.py : pour chaque image floue du jeu, une source plus grande gardee sur le disque ? (vignettes 48x48 comparees, corr >= .97) -> sources.json"""
import os,json,sys;import numpy as np;from PIL import Image;Image.MAX_IMAGE_PIXELS=None
E='/tmp/claude-0/s/676820219990/scratchpad/equipes/';P=E+'final/etat/pret/';R=[x for x in json.load(open(E+'remplit/flou5/m_essai/images.json')) if x[1]=='floue'];pq=json.load(open(P+'m2_paquets.json'));J={};V={}
for x in R:
    f=pq[x[2]][0];J.setdefault(f,None) or J.__setitem__(f,json.load(open(P+f+'.json'))['mats']);q=J[f][x[3]]['couleur'];V[q]=V.get(q,0)+x[0]
def vig(f):
    im=Image.open(f);W=im.size
    if im.format=='JPEG': im.draft('RGB',(96,96))
    a=np.asarray(im.convert('RGB').resize((48,48),Image.BOX)).astype(float).ravel();a-=a.mean();return W,a/(np.linalg.norm(a)+1e-9)
S=[]
for d,ds,fs in os.walk(E):
    if any(k in d for k in('/final','/essai','/avant','node_modules','/remplit/flou5','/pret')): continue
    for f in fs:
        if f.lower().endswith(('.png','.jpg','.jpeg','.webp')) and os.path.getsize(d+'/'+f)>60000: S.append(d+'/'+f)
print(len(S),'candidats',len(V),'images floues');C=[]
import multiprocessing as mp
def un(f):
    try:
        W,_=0,0;im=Image.open(f);W=im.size
        return (f,W,vig(f)[1]) if min(W)>=1024 else None
    except Exception: return None
if __name__=='__main__':
    with mp.Pool(3) as p: C=[c for c in p.imap_unordered(un,S,16) if c]
    M=np.stack([c[2] for c in C]);O={}
    for q,m in sorted(V.items(),key=lambda a:-a[1]):
        if not os.path.exists(P+q): continue
        W,v=vig(P+q);c=M@v;k=[i for i in np.argsort(-c)[:12] if c[i]>.97 and C[i][1][0]*C[i][1][1]>W[0]*W[1]*1.5]
        if k: b=max(k,key=lambda i:C[i][1][0]*C[i][1][1]);O[q]=[round(m),W,C[b][1],round(float(c[b]),3),C[b][0]]
    json.dump(O,open(E+'remplit/flou5/sources.json','w'),indent=0);print(len(C),'grandes',len(O),'trouvees',sum(o[0] for o in O.values()),'m2 sur',round(sum(V.values())))
    for q,o in O.items(): print(o[0],q,o[1],o[2],o[3],o[4].replace(E,'')[-70:])
