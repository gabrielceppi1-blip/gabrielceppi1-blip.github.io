"""plan_net.py <pret> <data> : sur la carte nue (m2_plan.webp, m2_mini.webp), efface le dessin des lieux supprimes le 29 dec. (de l'herbe et des arbres pris juste a cote). A appeler au DEBUT de pose_lieux.py, avant les poses."""
import sys,json,math,re,numpy as np
from PIL import Image,ImageDraw,ImageFilter
P=sys.argv[1].rstrip('/')+'/';D=sys.argv[2].rstrip('/')+'/';S='/tmp/claude-0/s/676820219990/scratchpad/equipes/'
t=open(S+'reduit/applique.py',encoding='utf8').read();GARDE=set((re.search(r'GRANDS="(.+?)"',t)[1]+','+re.search(r'PETITS="(.+?)"',t)[1]).split(','))
PL=json.load(open(D+'m2_placements.json'));T=[(k,q) for k in('quartiers','petits') for q in PL[k] if len(q.get('contour') or [])>2]
OTE=[q for k,q in T if q['nom'] not in GARDE];RESTE=[q for k,q in T if q['nom'] in GARDE]
for f in(P+'m2_mini.webp',D+'m2_plan.webp'):
    im=Image.open(f).convert('RGB');W=im.width;k=W/2560;p=lambda a:((a[0]+1280)*k,(1280-a[1])*k)
    def masque(L,plus):
        m=Image.new('L',im.size);d=ImageDraw.Draw(m)
        for q in L: c=[p(a) for a in q['contour']];d.polygon(c,fill=255);d.line(c+c[:1],fill=255,width=max(1,int(plus*2)),joint='curve');[d.ellipse((x-plus,y-plus,x+plus,y+plus),fill=255) for x,y in c]
        return m
    A=np.asarray(im,float);pris=np.asarray(masque(T and [q for _,q in T],7*W/1024))>0
    def rail_routes(l1,l2):
        r_=Image.new('L',im.size);d=ImageDraw.Draw(r_)
        for r in PL['routes']: d.line([p(a) for a in r],fill=255,width=max(3,int(l1*W/1024)),joint='curve')
        d.line([p(a) for a in PL['rail']['voie']],fill=255,width=max(3,int(l2*W/1024)));return np.asarray(r_)>0
    routes=rail_routes(9,8);larges=rail_routes(17,12)
    vert=(A[...,1]>A[...,2]+8)&(A.mean(-1)<190);bon=vert&~pris&~larges;n=0
    for q in OTE:
        m=np.asarray(masque([q],6*W/1024).filter(ImageFilter.GaussianBlur(1.4*W/1024)),float)/255;m=np.where(routes&(m<.97),0,m)
        for tour in range(4):
            ys,xs=np.nonzero(m>.01)
            if not len(ys): break
            y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;M=m[y0:y1,x0:x1];h,w=M.shape;b=None
            for e in np.linspace(1.05,3.6,11):
                for a in np.arange(0,2*math.pi,.13):
                    u,v=int(round(math.cos(a)*e*max(w,24))),int(round(math.sin(a)*e*max(h,24)));Y,X=y0+v,x0+u
                    if Y<0 or X<0 or Y+h>W or X+w>W: continue
                    g=(~bon[Y:Y+h,X:X+w]&(M>.05)).sum()/max(1,(M>.05).sum());s=g*900+e*8
                    if b is None or s<b[0]: b=(s,Y,X,g)
            s,Y,X,g=b;ko=~bon[Y:Y+h,X:X+w];N=np.where(ko,0,M)[...,None];A[y0:y1,x0:x1]=A[y0:y1,x0:x1]*(1-N)+A[Y:Y+h,X:X+w].copy()*N;m=np.where(m>0,0,m);m[y0:y1,x0:x1]=np.where(ko,M,0)
        n+=1;print(q['nom'],'%d points restants'%(m>.05).sum(),end=' ; ')
    Image.fromarray(A.clip(0,255).astype('u1')).save(f,quality=88);print(f.split('/')[-1],n,'lieux effaces')
