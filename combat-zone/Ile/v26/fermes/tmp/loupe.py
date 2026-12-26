import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v26/fermes/outils')
from monde import *
from PIL import Image,ImageDraw,ImageFont
pl,H,A=lire();I=pl['inst'];sol=np.asarray(Image.open(S+'plus26/sol_2.webp').convert('RGB'))[:,:,0]
F=ImageFont.load_default(11)
def vue(cx,cy,r=45,K=7,poly=()):
    i,j=int((448.5-cy)*2),int((cx+448.5)*2);R=r*2;im=Image.fromarray(np.stack([sol]*3,2)[i-R:i+R,j-R:j+R]//2+60).resize((2*r*K,2*r*K));d=ImageDraw.Draw(im);P=lambda x,y:((x-cx+r)*K,(cy+r-y)*K)
    h=H[int(448-cy-r):int(448-cy+r)+1,int(cx-r+448):int(cx+r+448)+1];n=h.shape[0]
    for a in range(0,n,10):
        for b in range(0,n,10):d.text((b*K,a*K),f'{h[a,b]:.1f}',fill=(255,220,120),font=F)
    for ro in pl['routes']:d.line([P(*p[:2]) for p in ro],fill=(255,255,0),width=6)
    d.line([P(*p[:2]) for p in pl['rail']['voie']],fill=(255,0,0),width=4)
    for f in pl['fils']:d.line([P(f[0][0],f[0][1]),P(f[1][0],f[1][1])],fill=(120,200,255),width=1)
    for k,L in I.items():
        a=A.get(k);b=boite(a) if a else None
        for v in L:
            if abs(v[0]-cx)>r+10 or abs(v[1]-cy)>r+10:continue
            if k.startswith(('sapin','arbre')):x,y=P(*v[:2]);d.ellipse([x-5,y-5,x+5,y+5],outline=(0,255,0));continue
            if k.startswith(('buisson','rocher')):x,y=P(*v[:2]);d.point([x,y],fill=(0,255,0));continue
            if b:
                g=math.radians(v[3]);e=v[4];d.polygon([P(v[0]+(u*math.cos(g)-w*math.sin(g))*e,v[1]+(u*math.sin(g)+w*math.cos(g))*e) for u,w in((b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3]))],outline=(90,160,255))
            d.text(P(v[0],v[1]),k[:14],fill=(255,255,255),font=F)
    for q in poly:d.polygon([P(*p) for p in q],outline=(255,0,255))
    d.text((4,4),f'{cx},{cy}',fill=(255,0,0),font=ImageFont.load_default(20));return im
if __name__=='__main__':
    L=[tuple(float(v) for v in a.split(',')) for a in sys.argv[2:]];w=min(3,len(L));ims=[vue(*l) for l in L];s=ims[0].size[0]
    o=Image.new('RGB',(w*s,-(-len(L)//w)*s))
    for i,m in enumerate(ims):o.paste(m,(i%w*s,i//w*s))
    o.save(sys.argv[1],quality=85);print(o.size)
