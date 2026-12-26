# leve.py <id> g s f [q=82]: lifts only the dark end of the cooked light (picture + corners). Reads juge/avant/<id> (what the builder handed in), writes sortie/ at once.
import sys,os,json,numpy as np
from PIL import Image
i=sys.argv[1];g,s,f=map(float,sys.argv[2:5]);Q=int(sys.argv[5]) if len(sys.argv)>5 else 82;V='/tmp/claude-0/s/676820219990/scratchpad/v192/';A=V+f'juge/avant/{i}/';O=V+f'cartes/{i}/sortie/'
J=json.load(open(O+f'plus_esc_{i}.json'));K=J['carte'];M=K['lum']['max'];b=bytearray(open(A+f'plus_esc_{i}.bin','rb').read());t=np.array([1.,.96,.90])
def lift(c):                       # c: 0..255 codes, sqrt(l/max)
    l=(c/255.)**2*M;L=l.mean(-1,keepdims=True);B=l*(1+g*np.exp(-L/s))+f*t*np.exp(-L/s);return np.clip(np.round(np.sqrt(B/M)*255),0,255).astype(np.uint8)
im=np.asarray(Image.open(A+K['lum']['f']).convert('RGBA')).copy();vide=im[...,:3].max(-1)==0;n=lift(im[...,:3].astype(np.float64));n[vide]=0;im[...,:3]=n;p=O+K['lum']['f'];Image.fromarray(im,'RGBA').save(p+'.n','WEBP',quality=Q,method=4,alpha_quality=70,exact=True)
for q in J['parts']:
    if 'k' in q: a=np.frombuffer(bytes(b[q['k']:q['k']+q['n']*4]),np.uint8).reshape(-1,4).copy();a[:,:3]=lift(a[:,:3].astype(np.float64));b[q['k']:q['k']+q['n']*4]=a.tobytes()
open(O+f'plus_esc_{i}.bin.n','wb').write(b);os.rename(p+'.n',p);os.rename(O+f'plus_esc_{i}.bin.n',O+f'plus_esc_{i}.bin');print(i,'relevé',g,s,f,'lumière',os.path.getsize(p)//1000,'ko (avant',os.path.getsize(A+K['lum']['f'])//1000,'ko)')
