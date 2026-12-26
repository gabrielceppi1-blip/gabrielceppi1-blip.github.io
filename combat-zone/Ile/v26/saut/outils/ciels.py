"""python -I ciels.py : true skies (Poly Haven, CC0) from dawn to night, one at a time: the .hdr is read, its sun found, the half above the ground kept in gamma 2 (value*value*8), then thrown away."""
import sys,json,subprocess,os
import numpy as np
from PIL import Image
S='/tmp/claude-0/s/676820219990/scratchpad/v26/saut/';UA='sky-builder/1.0'
def get(u,o=None): return subprocess.run(['curl','-s','-m','240','-A',UA,*(['-o',o] if o else []),u],capture_output=True).stdout
def hdr(f):
    b=open(f,'rb').read();i=b.index(b'\n\n')+2;j=b.index(b'\n',i);p=b[i:j].split();H,W=int(p[1]),int(p[3]);d=np.frombuffer(b,np.uint8,offset=j+1);o=np.zeros((H,W,4),np.uint8);k=0
    for y in range(H):
        assert d[k]==2 and d[k+1]==2;k+=4
        for c in range(4):
            x=0
            while x<W:
                n=int(d[k]);k+=1
                if n>128: o[y,x:x+n-128,c]=d[k];k+=1;x+=n-128
                else: o[y,x:x+n,c]=d[k:k+n];k+=n;x+=n
    e=o[...,3].astype(np.float32);return o[...,:3].astype(np.float32)*np.exp2(e-136)[...,None]
L=dict(aube='qwantani_dawn_puresky',lever='qwantani_sunrise_puresky',matin='qwantani_morning_puresky',matinee='qwantani_mid_morning_puresky',midi='qwantani_noon_puresky',apresmidi='qwantani_afternoon_puresky',tard='qwantani_late_afternoon_puresky',coucher='qwantani_sunset_puresky',soir='qwantani_dusk_1_puresky',brune='qwantani_dusk_2_puresky',nuit='qwantani_night_puresky',couvert='kloofendal_overcast_puresky',cumulus='kloofendal_48d_partly_cloudy_puresky')
if "nuages" in sys.argv: L=dict(c_leger="kloofendal_48d_partly_cloudy_puresky",c_gros="wasteland_clouds_puresky",c_haut="evening_road_01_puresky",c_moyen="mpumalanga_veld_puresky",c_plein="kloofendal_overcast_puresky")
F=S+'data/ciels26.json';R=json.load(open(F)) if os.path.exists(F) else {}
for n,s in L.items():
    if n in R or len(sys.argv)>1 and "nuages" not in sys.argv and n not in sys.argv[1:]: continue
    q=json.loads(get('https://api.polyhaven.com/files/'+s));u=q['hdri']['4k']['hdr']['url'];f=S+'brut/ciel.hdr';get(u,f)
    try: a=hdr(f)
    except Exception as e: print(n,'RATE',e,os.path.getsize(f));continue
    H,W=a.shape[:2];l=a@np.array([.25,.6,.15],np.float32);b=np.asarray(Image.fromarray(l).resize((W//8,H//8),Image.BOX));y,x=np.unravel_index(b[:b.shape[0]*55//100].argmax(),b.shape);el=90-(y+.5)/b.shape[0]*180;az=(x+.5)/b.shape[1]
    haut=a[:round(H*95.625/180)];ph=np.sin(np.pi*(np.arange(haut.shape[0])+.5)/H)[:,None];m=float((np.minimum(l[:haut.shape[0]],np.percentile(l,99.5))[:H//2]*ph[:H//2]).sum()/(ph[:H//2].sum()*W));k=.55/m;c=np.sqrt(np.clip(haut*k/8,0,1));im=Image.fromarray((c*255+.5+np.random.default_rng(1).uniform(-.5,.5,c.shape)).clip(0,255).astype(np.uint8));im.save(S+f'data/ciel26_{n}.webp',quality=93,method=5);im.resize((1024,272),Image.LANCZOS).save(S+f'data/ciel26_{n}_p.webp',quality=88)
    R[n]=dict(slug=s,soleil=[round(float(az),4),round(float(el),2)],echelle=round(k,4),pic=round(float(b.max()*k),1));json.dump(R,open(F,'w'));print(n,R[n],os.path.getsize(S+f'data/ciel26_{n}.webp')//1024,'Ko',flush=True);os.remove(f)
