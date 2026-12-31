"""plan_bouches.py <pret> <sortie.png> <bouche> [demi=26] : vue de dessus d'une bouche (voies dessinees, batiments, objets)."""
import sys,json,math,numpy as np,plan_mt as P
from PIL import Image,ImageDraw
from mesure_bouches import *
A,out,n=sys.argv[1:4];D=float(sys.argv[4]) if len(sys.argv)>4 else 26.;K=900/(2*D);b=P.bouche(n);c=b['P']((b['lo']+b['L'])/2,0);im=Image.new('RGB',(900,900),(120,150,90));d=ImageDraw.Draw(im)
px=lambda x,y:((x-c[0]+D)*K,(c[1]+D-y)*K);J,O=lis(A);C=json.load(open(A+'/m2_carte.json'));DI=json.load(open(P.S+'plein/dims.json'));import glob
for f in glob.glob(P.S+'remplit/*/dims_*.json')+glob.glob(P.S+'remplit/*/kit/dims_*.json'): DI.update(json.load(open(f)))
col=dict(sol_asphalte=(70,70,76),sol_trottoir=(190,180,160),sol_bordure=(225,225,215),sol_paves=(150,130,110),sol_paves_place=(170,140,120),rt_marques=(255,255,255),sol_gravier=(200,190,130))
for f in sorted(J,key=lambda f:(f['n']=='marquage')*2+(f['n']=='bordure')):
    if f['mn'][0]>c[0]+D or f['mn'][0]+f['sz'][0]<c[0]-D or -f['mn'][2]<c[1]-D or -f['mn'][2]-f['sz'][2]>c[1]+D: continue
    V=pts(f,O);X=np.frombuffer(O,'<u2',f['ni'],f['x']).reshape(-1,3)
    for t in V[X]: 
        if np.hypot(*(t[0,:2]-c))<D*1.6: d.polygon([px(*p[:2]) for p in t],fill=col.get(f['m'],(255,0,255)))
def boite(n_,q,co,t):
    if n_ not in DI: return
    (a,e,_),(g,h,_)=DI[n_][:2];s=q[4] if len(q)>4 and q[4] else 1;d.polygon([px(*P.monde(q[:2],q[3],u*s,v*s)) for u,v in((a,e),(g,e),(g,h),(a,h))],outline=co);t and d.text(px(*q[:2]),n_[:16],fill=co)
for q in C['bat']:
    if math.hypot(q['x']-c[0],q['y']-c[1])<D*2: boite(q['n'],(q['x'],q['y'],0,q['tour']),(200,30,30),1)
for m,L in C['inst'].items():
    for q in L:
        if q[2]>P.ZR+4 and math.hypot(q[0]-c[0],q[1]-c[1])<D*1.3 and not m.startswith('mt_'): boite(m,q,(20,40,200),1)
for m in P.BOU:
    b=P.bouche(m);g=b['lg']
    for r,co in(((b['lo'],b['L'],g),(255,220,0)),((b['lo']-.3,b['L'],g+.3),(255,120,0)),((0,b['lo'],g),(0,200,220))): d.polygon([px(*b['P'](l,t)) for l,t in((r[0],-r[2]),(r[1],-r[2]),(r[1],r[2]),(r[0],r[2]))],outline=co,width=2)
for s,co in((P.A,(0,200,220)),(P.Bc,(0,200,220))): d.polygon([px(*P.monde(s,P.AX,u,v)) for u,v in((-20,-7.3),(20,-7.3),(20,7.3),(-20,7.3))],outline=co)
d.line([px(c[0]-D+2,c[1]-D+2),px(c[0]-D+12,c[1]-D+2)],fill=(0,0,0),width=4);im.save(out)
