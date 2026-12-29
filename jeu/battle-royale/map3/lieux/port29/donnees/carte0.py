import json,gzip,math,sys,numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/';sys.path.insert(0,S+'equipes/vertige/donnees')
_t=open(S+'equipes/beton/donnees/lieu_bf.py',encoding='utf8').read()
for k in('lis_sol','ecrit_sol'): exec('def '+k+_t.split('def '+k)[1].split('\ndef ')[0])
from scipy import ndimage as nd
N,R_=2561,1280
PR=S+'equipes/final/pret3/';C=json.load(open(PR+'m2_carte.json'));G=json.load(open(PR+'m2_jeu.json'));H,K=lis_sol(PR+'m2_sol.bin.gz',C)
p=[l for l in json.load(open(S+'equipes/terrain3/donnees/plan3.json'))['lieux'] if l['nom']=='PORT-ROUILLE'][0];O=(p['x'],p['y']);T=math.radians(p['tour']);c,s=math.cos(T),math.sin(T)
W=lambda u,v:(O[0]+u*c-v*s,O[1]+u*s+v*c);L=lambda x,y:((x-O[0])*c+(y-O[1])*s,-(x-O[0])*s+(y-O[1])*c)
uu=np.arange(-190,191,1.);vv=np.arange(-170,171,1.);U,V=np.meshgrid(uu,vv);x,y=W(U,V);h=nd.map_coordinates(H,[R_-y,x+R_],order=1)
print('keys G',list(G)[:40]);print('keys C',list(C)[:60]);print('routes',type(G.get('routes')),str(G.get('routes'))[:200]);print('ext',[k for k in G['lieux'][0]] if isinstance(G.get('lieux'),list) else '')
print('profil v (u=0,-100,100):');
for u0 in(-150,-120,-90,-40,0,40,90,120,150): print(u0,[round(float(h[int(v+170),int(u0+190)]),1) for v in range(-130,150,14)])
from PIL import Image,ImageDraw
im=np.zeros(h.shape+(3,),'u1');im[...]=np.clip(120+h[...,None]*6,0,255);im[h<0]=(60,110,170);gx=(np.floor(h)!=np.floor(np.roll(h,1,0)));im[gx&(h>0)]=(90,70,50)
kk=nd.map_coordinates(K[9].astype(float),[R_-y,x+R_],order=1);im[kk>110]=(im[kk>110]*.5+np.array([110,110,120])*.5).astype('u1')
im=Image.fromarray(im[::-1]).resize((381*3,341*3));d=ImageDraw.Draw(im);P=lambda u,v:((u+190)*3,(170-v)*3)
q=[P(*L(*a)) for a in p['contour']];d.line(q+q[:1],fill=(220,30,30),width=3);print('contour uv',[tuple(round(k) for k in L(*a)) for a in p['contour']])
cnt={}
for n in C['inst']:
    for o in C['inst'][n]:
        u,v=L(o[0],o[1])
        if abs(u)<185 and abs(v)<165: d.ellipse([P(u,v)[0]-3,P(u,v)[1]-3,P(u,v)[0]+3,P(u,v)[1]+3],fill=(30,140,40) if n.startswith(('arbre','sapin','pin')) else (230,150,20));cnt[n]=cnt.get(n,0)+1
print('inst',sorted(cnt.items(),key=lambda a:-a[1])[:30])
for s_ in G['shops']:
    if math.hypot(s_[0]-O[0],s_[1]-O[1])<220: print('shop',L(s_[0],s_[1]),s_)
print('coffres',sum(math.hypot(q[0]-O[0],q[1]-O[1])<150 for q in C['coffres']),'noms',{q[4] for q in C['coffres'] if math.hypot(q[0]-O[0],q[1]-O[1])<170});print('bots',sum(math.hypot(q[0]-O[0],q[1]-O[1])<150 for q in G['bots']['points']),'panneaux',[q for q in C['panneaux'] if math.hypot(q[1]-O[0],q[2]-O[1])<170][:3]);print('quai',[tuple(round(a,1) for a in L(*q[:2])) for q in json.load(open(PR+'m2_reseau.json')).get('quai',[])[:2]] if 'quai' in json.load(open(PR+'m2_reseau.json')) else 'pas la')
for u0 in range(-180,181,20): d.text(P(u0,-165),str(u0),fill=(255,255,255))
for v0 in range(-160,161,20): d.text(P(-188,v0),str(v0),fill=(255,255,255))
im.save(S+'equipes/port29/essai/carte0.png')
