"""paquet_skins.py : the six bodies for the matches in one file, their pictures, their bodies for the menus: objets/skins/data/ (nothing of P2 is touched)"""
import json,os,sys
from PIL import Image
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/';O='/tmp/claude-0/s/676820219990/scratchpad/v25/objets/skins/data/';b=bytearray();G={};L=['braise2_h','braise2_f','croc_h','croc_f','ermite_h','ermite_f']
import numpy as np
G_={'braise2_h':.72,'braise2_f':.72,'croc_h':.77,'croc_f':.75,'ermite_h':.84,'ermite_f':.80}
def clair(im,n,part=1.):
    """the client hates black cloth: the dark tones go up, the light ones and the embers stay"""
    a=np.asarray(im.convert('RGB')).astype('f4')/255;y=(a@np.array([.3,.59,.11],'f4'))[...,None];g=1-(1-G_[n])*part;t=np.clip((y-.35)/.45,0,1);t=t*t*(3-2*t);k=np.maximum(y,.012)**((g+(1-g)*t)-1);
    if n.startswith('braise'): k[:1024,2048:3072]=k[:1024,2048:3072]**.62 # the red faces keep their wrinkles
    return Image.fromarray(np.clip(a*k*255+.5,0,255).astype('u1'))
def loin(q,r,f):
    a=np.frombuffer(q,'u1',r['nv']*r['S'],r['v']).reshape(-1,r['S']).copy();y=a[:,:6].copy().view('<i2')[:,1]/32767;a[:,12:15]=np.clip(f(a[:,12:15].astype('f4'),y/y.max()),0,255);q[r['v']:r['v']+a.size]=a.tobytes()
def sable(c,y): # Garrigue from afar: sand cloth and helmet, chestnut vest, the face as it is
    l=(c@np.array([.3,.59,.11],'f4'))[:,None];vert=(c[:,1]>=c[:,0]*.985)[:,None];tete=(y>.86)[:,None];bas=(y<.075)[:,None];s_=255*(l/255)**.86*np.array([1.24,1.,.67],'f4');b_=l*.85*np.array([1.24,.90,.64],'f4');return np.where(bas|(tete&~vert),c,np.where(vert,s_,b_))
def ecrit(p,d): open(p+'.tmp','wb').write(d);os.replace(p+'.tmp',p)
for n in L:
    j=json.load(open(C+f'jeu/sortie/corps_{n}.json'));q=open(C+f'jeu/sortie/corps_{n}.bin','rb').read()
    while len(b)%8: b+=b'\0'
    q=bytearray(q)
    for r in j['lod']: # the closed far shapes carry their colour in their points: the same lightening as the pictures
        if r.get('teint'): loin(q,r,lambda c,y:np.asarray(clair(Image.fromarray(c[None].astype('u1')),n)).astype('f4')[0])
    o=len(b);b+=q
    for r in j['lod']: r['v']+=o;r['i']+=o
    j.pop('relief',None);G[n]=j
    for a,t,k in((f'page_{n}.png',f'p_{n}.webp',88),(f'relief_{n}.png',f'p_{n}_n.webp',90)): (clair(Image.open(C+'jeu/sortie/'+a),n) if k==88 else Image.open(C+'jeu/sortie/'+a).convert('RGB')).save(O+t+'.tmp','WEBP',quality=k,method=3);os.replace(O+t+'.tmp',O+t)
j=json.load(open(C+'jeu/data/perso_corps25.json'))['gens']['garde_vert'];q=open(C+'jeu/data/perso_corps25.bin','rb').read();L_=[]
for r in j['lod']:
    if not r.get('teint'): continue
    while len(b)%8: b+=b'\0'
    v=bytearray(q[r['v']:r['v']+r['nv']*r['S']]);t={**r,'v':0};loin(v,t,sable);t['v']=len(b);b+=v
    while len(b)%8: b+=b'\0'
    t['i']=len(b);b+=q[r['i']:r['i']+r['ni']*(4 if r.get('big') else 2)];L_.append(t)
ecrit(O+'perso_skins25.json',json.dumps(dict(gens=G,sable=L_),separators=(',',':')).encode());ecrit(O+'perso_skins25.bin',bytes(b))
src=open(C+'outils/menu25.py').read();a="O=C+'jeu/data/'";assert src.count(a)==1;sys.argv=['menu25.py']+(L if '--menu' in sys.argv else []);m="c=Image.open(I+f'page_{n}.png').convert('RGB')";assert src.count(m)==1;exec(src.replace(a,f"O='{O}'").replace(m,"c=clair(Image.open(I+f'page_{n}.png'),n,1.)"))
print('total',round(sum(os.path.getsize(O+f) for f in os.listdir(O))/1e6,1),'Mo',len(os.listdir(O)),'fichiers')
