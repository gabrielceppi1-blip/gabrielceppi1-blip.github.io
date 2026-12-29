import sys;sys.path.insert(0,'.')
from lieu_tf import *
from PIL import Image,ImageDraw
def vue(P,f,inst=None,extra=None):
    C=json.load(open(P+'m2_carte.json'));H,S=lis_sol(P+'m2_sol.bin.gz',C)
    uu,vv=np.meshgrid(np.arange(-80,80,.25),np.arange(-70,70,.25));x,y=W(uu,vv);T=lit(H,x,y)-DZ
    i,j=np.round(R_-y).astype(int),np.round(x+R_).astype(int)
    im=np.zeros((*uu.shape,3));t=np.clip((T-3)/10,0,1);im[...,0]=60+150*t;im[...,1]=90+110*t;im[...,2]=60+60*t;vo=S[9][i,j]>128;im[vo]=im[vo]*.5+60
    for n,u0,v0,z,(a,b,c,d) in SOLS:
        m=(uu>u0+a)&(uu<u0+c)&(vv>v0+b)&(vv<v0+d);e=T-(z+.03);im[m&(e>0)]=[255,40,40];im[m&(e<=0)&(e>-.15)]=[200,200,200];im[m&(e<=-.15)]=[60,110,255]
    im=Image.fromarray(im[::-1].astype('u1')).resize((1280,1120));d=ImageDraw.Draw(im);p=lambda u,v:((u+80)*8,(70-v)*8)
    for n,u,v,z,a in inst or PL.INST:
        try: l,w,h=PL.emprise(n)
        except StopIteration: l,w,h=5,2,2;print('?',n,u,v)
        g=math.radians(a);d.polygon([p(u+a_*math.cos(g)-b_*math.sin(g),v+a_*math.sin(g)+b_*math.cos(g)) for a_,b_ in((-l/2,-w/2),(l/2,-w/2),(l/2,w/2),(-l/2,w/2))],outline=(0,0,0),fill=(230,150,40) if 'cont' in n else None)
    for n,(l,w) in dict(entrepot_tf_a=(28,18),entrepot_tf_b=(26,16),entrepot_tf_atelier=(16,11),entrepot_tf_dalle=(10,24.4)).items(): b=next(b for b in PL.BAT if b[0]==n);d.rectangle([p(b[1]-l/2,b[2]+w/2),p(b[1]+l/2,b[2]-w/2)],outline=(255,255,0),width=2)
    for g in range(-80,81,10): d.text(p(g,69),str(g),fill=(255,255,255));d.text(p(-79,g),str(g),fill=(255,255,255))
    im.save(f);return H,S
if __name__=='__main__':
    H,S=vue(D+'base/pret3/',D+'essai/plan.png')
    J=json.load(open(D+'base/pret3/m2_voies.json'));import collections;print(collections.Counter((f['n'],f['m'],f.get('lieu')) for f in J).most_common(12))
    for a in range(-60,61,10): print(a,[round(float(lit(H,*W(a,v))-DZ),1) for v in range(-60,61,6)])
