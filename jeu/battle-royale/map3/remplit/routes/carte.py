"""carte.py : carte.jpg, la map vue du ciel avec ce que pose_routes.py ajoute (essai/ moins base/) + controles"""
import sys;sys.path.insert(0,'..')
from outil import *
from collections import Counter
from PIL import Image,ImageDraw,ImageFont
A,B=(json.load(open(d+'/m2_carte.json')) for d in('base','essai/pret'));H=np.load(S+'serre/sol_neuf.npz')['H'];E=np.load(S+'voies/base.npz')['eau'];L=np.load('lieu.npz')['L']
x0,y0=165-830,70+830;k=1.3;q=lambda x,y:((x-x0)*k,(y0-y)*k);sl=lambda F:F[1280-y0:1280-y0+1660,x0+1280:x0+1280+1660];h=sl(H);gy,gx=np.gradient(h);o=np.clip(150+(gx+gy)*130,60,215)[...,None]*np.array([.86,.96,.74]);m=sl(L);o[m]=o[m]*.75+np.array([200,190,175])*.25;w=(sl(E)>h+.02)|(h<.5);o[w]=(90,130,165)
I=Image.fromarray(o.clip(0,255).astype('u1')).resize((int(1660*k),)*2);d=ImageDraw.Draw(I)
for v in json.load(open('base/m2_reseau.json'))['W']: d.line([q(a,-b) for a,b in v['P']],fill=(60,50,50) if v['rail'] else (238,236,228),width=max(2,int(v['l']*k)))
for b in A['bat']: X,Y=q(b['x'],b['y']);d.rectangle((X-5,Y-5,X+5,Y+5),fill=(120,105,95))
C=[(('mo_reverbere','mo_globes','mo_potence'),(255,220,0),5),(('mo_feu',),(255,0,160),5),(('mo_stop','mo_s_','mo_dir'),(230,20,20),4),(('mo_borne',),(255,90,0),4),(('ca_panneau',),(0,0,0),7),(('ca_abribus',),(0,60,255),7),(('mo_poteau',),(70,40,20),3),(('arbre',),(10,90,20),3),(('dt_mur','dt_pil','ca_muret'),(110,60,160),2),(('ca_cloture','ca_barriere'),(150,90,30),2),(('bo_ble','ca_tour','ca_haricots','ca_choux','ca_salades','botte'),(200,140,0),4),(('',),(0,110,120),2)];n=0;X_=Map('base','base');bas=[];la=[];co=Counter()
for m,l in B['inst'].items():
    for p in l[len(A['inst'].get(m,[])):]:
        n+=1;co[m]+=1;c,r=next((c,r) for t,c,r in C if m.startswith(t));X,Y=q(p[0],p[1]);d.ellipse((X-r,Y-r,X+r,Y+r),fill=c);e=X_.route(p[0],p[1])[0];bas+=[(round(e,2),m)] if e<.6 else []
        if c==(255,220,0): la.append(p[:2])
f=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Bold.otf',17)
for a in json.load(open(S+'final/etat/pret/m2_jeu.json'))['noms']: d.text(q(a[1],a[2]),a[0],fill=(20,20,20),font=f,anchor='mm',stroke_width=2,stroke_fill=(255,255,255))
d.ellipse((*q(165-822,70+822),*q(165+822,70-822)),outline=(200,0,0),width=3);I.resize((1500,1500),Image.LANCZOS).save('carte.jpg',quality=84)
la=np.array(la);D=np.hypot(*(la[:,None]-la[None]).transpose(2,0,1))+np.eye(len(la))*999
print('CARTE',n,'objets ;',len(co),'modeles ; centres a moins de 0,6 m du bord :',len(bas),bas[:4],'; lampadaires',len(la),'plus proches entre eux %.1f m'%D.min(),'; anciens intacts',all(B['inst'][m][:len(l)]==l for m,l in A['inst'].items()),'; fils',len(json.load(open('essai/data/m2_placements.json'))['fils']))
print(co.most_common(16))
