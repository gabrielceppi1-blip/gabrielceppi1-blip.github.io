"""plan.py <sortie> <cx> <cy> <cap> <demi> [pret data] : vue du dessus (repere u,v ; u vers la droite)"""
import sys;sys.path[:0]=['..','../rues'];from outil import *
from PIL import Image,ImageDraw
out,cx,cy,cap,R=sys.argv[1],*map(float,sys.argv[2:6]);X=Map(*(sys.argv[6:8] or ('essai/pret','essai/data')));K=1000/(2*R);c,s=math.cos(math.radians(cap)),math.sin(math.radians(cap))
f=lambda x,y:((((x-cx)*c+(y-cy)*s)+R)*K,(R-(-(x-cx)*s+(y-cy)*c))*K)
im=Image.new('RGB',(1000,1000),(200,215,180));d=ImageDraw.Draw(im);T=lambda p,t,col=(0,0,0):d.text(p,t,fill=col)
for w in X.W:
    p=[f(a,-b) for a,b in w['P']];d.line(p,fill=(150,150,150),width=int(w['l']*K))
def box(n,x,y,t,e,col):
    a,b=X.DI[n][:2];g=math.radians(t);C,S_=math.cos(g)*e,math.sin(g)*e;d.polygon([f(x+i*C-j*S_,y+i*S_+j*C) for i,j in((a[0],a[1]),(b[0],a[1]),(b[0],b[1]),(a[0],b[1]))],outline=(0,0,0),fill=col)
if 'entrepot_gt_sol' in X.C['inst'] and math.hypot(cx-382,cy+72)<90:
    for bx in((-13.8,-13,17.8,13),(8.6,-32,17.8,32),(17,-14.3,20.5,14.3),(20,8.6,31.5,14.3)):
        g=math.radians(38);P=[(382.6+u*math.cos(g)-v*math.sin(g),-72.1+u*math.sin(g)+v*math.cos(g)) for u,v in((bx[0],bx[1]),(bx[2],bx[1]),(bx[2],bx[3]),(bx[0],bx[3]))];d.polygon([f(*p) for p in P],fill=(225,205,185))
for b in X.C['bat']:
    if math.hypot(b['x']-cx,b['y']-cy)<R*2: box(b['n'],b['x'],b['y'],b['tour'],1,(170,120,110))
L=[(n,q) for n,l in X.C['inst'].items() for q in l if q[2]>-100 and math.hypot(q[0]-cx,q[1]-cy)<R*1.45 and n!='entrepot_gt_sol']
for n,q in L:
    p=f(*q[:2])
    if n.startswith(('arbre','sapin')): r=1.8*K;d.ellipse((p[0]-r,p[1]-r,p[0]+r,p[1]+r),fill=(70,130,60))
    elif n in X.DI and not n.startswith('entrepot'): box(n,q[0],q[1],q[3],(q[4] if len(q)>4 else 1) or 1,(120,150,90) if n.startswith('buisson') else (140,140,140) if n.startswith(('rocher','souche')) else (250,200,60) if len(n)<99 else 0);n.startswith(('buisson','rocher','souche')) or T(p,n[:13])
for x,y,*_ in X.PL['bots']['points']:
    p=f(x,y);d.ellipse((p[0]-2,p[1]-2,p[0]+2,p[1]+2),fill=(200,0,0))
for u in range(int(-R),int(R),10):
    for v in range(int(-R),int(R),10): T(((u+R)*K,(R-v)*K),'%.1f'%X.sol(cx+u*c-v*s,cy+u*s+v*c),(0,0,160))
    T(((u+R)*K,2),str(u),(255,0,0));T((2,(R-u)*K),str(u),(255,0,0))
im.save(out,quality=80)
