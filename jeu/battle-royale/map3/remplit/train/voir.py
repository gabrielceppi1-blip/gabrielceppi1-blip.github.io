"""voir.py <sortie.jpg> : le sol d'essai en relief, vu de dessus, aux endroits delicats ; rouge = voie, orange = routes, blanc = murs, noir = cases ouvertes"""
import json,sys,numpy as np;from PIL import Image,ImageDraw
Z=[('tunnel 1 ouest',770),('tunnel 1 est',940),('tunnel 2 ouest',2140),('tunnel 2 est',2258),('pont nord',2661),('p76',2499),('p8',2775),('fin FORT-SILENCE',3385),('BONNE-AFFAIRE',1010),('TOLE',1900)]
H=np.load('../serre/sol_neuf.npz' if '--vrai' in sys.argv else 'sol_essai.npz')['H'];C=json.load(open('essai/pret/m2_carte.json'));W=json.load(open('essai/pret/m2_reseau.json'))['W'];P=np.array(W[0]['P'])*[1,-1];h=W[0]['h'];R=1280;k=10;r=32;o=Image.new('RGB',(5*k*2*r//2,2*(k*r+16)))
for n,(nom,m) in enumerate(Z):
    x,y=P[m].round().astype(int);i,j=R-y,x+R;b=H[i-r:i+r+1,j-r:j+r+1];gy,gx=np.gradient(b);l=(1/np.sqrt(1+gx*gx+gy*gy)*(.55*gx+.55*gy+.63)).clip(0,1);z=((b-h[m])/14).clip(-.6,1);c=np.stack([l*(150+60*z),l*(170+40*z),l*(120-40*z)],-1).clip(0,255).astype('u1');s=2*r+1;I=Image.fromarray(c).resize((k*r,k*r),Image.BICUBIC);d=ImageDraw.Draw(I);e=k*r/(2*r);f=lambda u,v:((u-x+r)*e,(y-v+r)*e)
    for w in W:
        q=np.array(w['P'])*[1,-1];t=np.flatnonzero(np.abs(q-[x,y]).max(1)<r+5)
        for a in t[:-1]:
            if a+1<len(q): d.line([f(*q[a]),f(*q[a+1])],fill=((255,60,60) if w['f'][a]!='2' else (120,20,120)) if w['nom']=='RAIL' else (150,90,60) if w['rail'] else (255,170,40) if w['f'][a]=='0' else (90,200,255),width=5 if w['nom']=='RAIL' else 3)
    for a in C['soutiens']:
        if abs(a[0]-x)<r and abs(a[1]-y)<r: d.line([f(*a[:2]),f(*a[2:4])],fill=(255,255,255),width=2)
    for q in json.load(open('trous.json')): u,v=q%2561-R+.5,R-q//2561-.5;abs(u-x)<r and abs(v-y)<r and d.point(f(u,v),fill=0) or abs(u-x)<r and abs(v-y)<r and d.rectangle([*f(u-.5,v+.5),*f(u+.5,v-.5)],fill=(0,0,0))
    o.paste(I,(n%5*k*r,n//5*(k*r+16)+16));ImageDraw.Draw(o).text((n%5*k*r+4,n//5*(k*r+16)+2),'%s (metre %d)'%(nom,m),fill=(255,255,255))
o.save(sys.argv[1],quality=88);print(o.size)
