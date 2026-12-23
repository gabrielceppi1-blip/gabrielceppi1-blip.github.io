# python3 dessin.py in.json out.jpg id id … : the small maps seen from above, to scale, with the names of the big things
import json,sys,math
from PIL import Image,ImageDraw,ImageFont
J=json.load(open(sys.argv[1]));ids=sys.argv[3:];W=940;E=float(__import__('os').environ.get('ETENDUE','66'));k=W/(2*E)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',10);G=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',17)
col=2 if len(ids)>1 else 1;S=Image.new('RGB',(col*W+(col-1)*6,((len(ids)+col-1)//col)*(W+6)),(20,20,20))
NAT=('arbre','sapin','buisson','rocher','herbe','bois_mort')
for n,i in enumerate(ids):
    m=J[i];im=Image.new('RGB',(W,W),(214,208,190));d=ImageDraw.Draw(im);P=lambda x,y:((x+E)*k,(E-y)*k)
    for g in range(-60,61,10):
        d.line([P(g,-E),P(g,E)],fill=(196,190,172));d.line([P(-E,g),P(E,g)],fill=(196,190,172));d.text((P(g,0)[0]+1,1),str(g),font=F,fill=(120,110,90));d.text((1,P(0,g)[1]),str(g),font=F,fill=(120,110,90))
    for t in m['dalles']:
        x,y,w,h=t[1:5];a=math.radians(t[5] if len(t)>5 else 0);c,s=math.cos(a),math.sin(a);d.polygon([P(x+u*c-v*s,y+u*s+v*c) for u,v in((-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2))],fill=(190,188,184))
    for r in m['routes']: d.line([P(*p[:2]) for p in r],fill=(150,148,146),width=int(5*k))
    d.polygon([P(*p) for p in m['lim']],outline=(200,30,30));lab=[]
    for K,x,y,z,a,s,x0,y0,x1,y1,h in m['L']:
        a=math.radians(a);c,q=math.cos(a)*s,math.sin(a)*s;nat=K.startswith(NAT);f=(108,140,80) if nat else (92,110,140) if x1-x0>4.5 and y1-y0>4.5 else (170,110,60)
        if nat: r=.5 if 'buisson' in K else 1;d.ellipse([P(x-r,y+r),P(x+r,y-r)],fill=f);continue
        d.polygon([P(x+u*c-v*q,y+u*q+v*c) for u,v in((x0,y0),(x1,y0),(x1,y1),(x0,y1))],fill=f,outline=(40,40,40))
        if max(x1-x0,y1-y0)>2.6 and not K.startswith(('muret','grillage','cloture','palissade')) : lab.append((x,y,K))
        # its front
        d.line([P(x,y),P(x+(y0*q)*1,y-(-y0*c)*1)],fill=(250,240,60))
    for x,y,K in lab: d.text((P(x,y)[0]-len(K)*2.6,P(x,y)[1]-5),K,font=F,fill=(0,0,0),stroke_width=1,stroke_fill=(235,232,220))
    for q,t in((m['A'],'A'),(m['B'],'B'),*((s,'site') for s in m['sites'])):
        if q: d.ellipse([P(q[0]-2,q[1]+2),P(q[0]+2,q[1]-2)],outline=(220,0,220),width=3);d.text((P(*q[:2])[0]+8,P(*q[:2])[1]-14),t,font=G,fill=(200,0,200))
    d.text((40,W-30),f"{i} · {m['t']}",font=G,fill=(160,0,0));S.paste(im,((n%col)*(W+6),(n//col)*(W+6)))
S.save(sys.argv[2],quality=84);print(S.size)
