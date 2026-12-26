# our own SVG (rects, circles, lines, text) -> PNG
import re,math,sys
from PIL import Image,ImageDraw,ImageFont
for f in sys.argv[1:]:
    s=open(f).read();W,H=[int(float(x)) for x in re.search(r'width="([\d.]+)" height="([\d.]+)"',s).groups()]
    im=Image.new('RGB',(W,H),'#e9e3d6');d=ImageDraw.Draw(im,'RGBA')
    try: F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
    except Exception: F=ImageFont.load_default()
    for tag,att,txt in re.findall(r'<(rect|circle|line|text)\b([^>]*?)(?:/>|>([^<]*)</text>)',s):
        a=dict(re.findall(r'([\w-]+)="([^"]*)"',att));n=lambda k:float(a.get(k,0))
        if tag=='rect':
            if a.get('width')=='100%':continue
            x,y,w,h=n('x'),n('y'),n('width'),n('height');P=[(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
            if 'transform' in a:
                g,cx,cy=[float(v) for v in re.findall(r'-?[\d.]+',a['transform'])];c,sn=math.cos(math.radians(g)),math.sin(math.radians(g))
                P=[(cx+(px-cx)*c-(py-cy)*sn,cy+(px-cx)*sn+(py-cy)*c) for px,py in P]
            col=a.get('fill','#000');d.polygon(P,fill=col+format(int(255*float(a.get('fill-opacity',1))),'02x') if len(col)==7 else col)
        elif tag=='circle':
            box=[n('cx')-n('r'),n('cy')-n('r'),n('cx')+n('r'),n('cy')+n('r')]
            if a.get('fill')=='none': d.ellipse(box,outline=a['stroke'],width=3)
            else: d.ellipse(box,fill=a['fill'])
        elif tag=='line': d.line([n('x1'),n('y1'),n('x2'),n('y2')],fill=a['stroke'],width=2)
        else: d.text((n('x'),n('y')-13),txt,fill=a.get('fill','#000'),font=F)
    im.thumbnail((1000,1000));im.save(f[:-4].replace('vues/','vues/plan_')+'.png',optimize=True)
