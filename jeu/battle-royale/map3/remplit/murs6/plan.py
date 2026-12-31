"""plan.py SORTIE.png modele:z[,z2] … : plan coupe du modele a z m (repere du modele). noir = mur dessine, gris = matiere molle ou vitre, bleu clair = seuil du dessus de porte (dessine entre 2,1 et 3 m au-dessus du sol), rouge = solide, vert = chemin de bot, magenta = chemin barre dans BARRE (marche json)."""
import sys,os;W=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path[:0]=[W+'../chasse3']
from marche import *;from PIL import Image,ImageDraw,ImageFont
def tranche(T,h):
    if not len(T): return np.zeros((0,2,2)),np.zeros(0,int)
    k=np.where((T[...,2].min(1)<h)&(T[...,2].max(1)>h))[0];O=[];Q=[]
    for i in k:
        p=[]
        for e in range(3):
            a,b=T[i,e],T[i,(e+1)%3]
            if (a[2]>h)!=(b[2]>h): f=(h-a[2])/(b[2]-a[2]);p.append(a[:2]+(b[:2]-a[:2])*f)
        if len(p)==2: O.append(p);Q.append(i)
    return np.array(O).reshape(-1,2,2),np.array(Q,int)
def plan(n,z,ech=22,boite=None,barre=(),larg=1500,rt=None):
    v,M=vis(n);s=col(n) if rt is None else rt;q=INST[n][0];t=boite or KIT[n][1]['assets'][n]['taille'];t=[t[0],t[1],t[3],t[4]] if len(t)==6 else t
    x0,y0,x1,y1=t[0]-1.5,t[1]-1.5,t[2]+1.5,t[3]+1.5;ech=min(ech,larg/(x1-x0));I=Image.new('RGB',(int((x1-x0)*ech),int((y1-y0)*ech)+24),'white');d=ImageDraw.Draw(I);P=lambda p:((p[0]-x0)*ech,(y1-p[1])*ech+24)
    for g in range(int(x0),int(x1)+1): d.line([P((g,y0)),P((g,y1))],fill=(205,205,205) if g%5==0 else (240,240,240)); g%5 or d.text(P((g,y1)),str(g),fill=(120,120,120))
    for g in range(int(y0),int(y1)+1): d.line([P((x0,g)),P((x1,g))],fill=(205,205,205) if g%5==0 else (240,240,240)); g%5 or d.text(P((x0,g)),str(g),fill=(120,120,120))
    for a,b in tranche(s,z)[0]: d.line([P(a),P(b)],fill=(255,120,120),width=max(4,int(ech*.28)))
    for a,b in tranche(v,z+1.5)[0]: d.line([P(a),P(b)],fill=(150,200,255),width=2)
    e,k=tranche(v,z)
    for (a,b),i in zip(e,k): d.line([P(a),P(b)],fill=(150,150,150) if MOL.search(str(M[i])) else (0,0,0),width=2)
    B=PL['bots'];pt=np.array([p[:3] for p in B['points']],float);L_=np.array([l[:2] for l in B['liens']],int);loc,_=local(pt,q);m=(abs(loc[:,:2]-[(x0+x1)/2,(y0+y1)/2])<[(x1-x0)/2,(y1-y0)/2]).all(1)
    for i,(a,b) in enumerate(L_):
        if (m[a] or m[b]) and (abs(loc[a,2]+1-z)<1.2 or abs(loc[b,2]+1-z)<1.2): d.line([P(loc[a]),P(loc[b])],fill=(220,0,220) if i in barre else (60,190,90),width=3 if i in barre else 1)
    d.text((4,4),f'{n} z={z}  pose {[round(u,1) for u in q[:4]]}',fill=(0,0,0));return I
if __name__=='__main__':
    ba=set()
    if os.environ.get('BARRE'): ba={l[5] for l in json.load(open(os.environ['BARRE']))['liens_barres']}
    L=[plan(a.split(':')[0],float(z),barre=ba,boite=(list(map(float,a.split(':')[2].split(','))) if a.count(':')>1 else None)) for a in sys.argv[2:] for z in a.split(':')[1].split(',')]
    I=Image.new('RGB',(max(i.width for i in L),sum(i.height+6 for i in L)),'white');y=0
    for i in L: I.paste(i,(0,y));y+=i.height+6
    I.save(sys.argv[1]);print(I.size)
