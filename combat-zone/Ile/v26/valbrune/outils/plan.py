import re,sys
from PIL import Image,ImageDraw,ImageFont
D='/tmp/claude-0/s/676820219990/scratchpad/v26/valbrune/log/';s=open(D+'plan_valbrune.svg').read()
vb=list(map(float,re.search(r'viewBox="([^"]+)"',s).group(1).split()));k=1150/vb[2]
im=Image.new('RGB',(1150,int(vb[3]*k)),'#dfe3d8');d=ImageDraw.Draw(im);P=lambda x,y:((x-vb[0])*k,(y-vb[1])*k)
f=ImageFont.load_default(13)
for m in re.finditer(r'<(\w+) ([^>]*)>([^<]*)',s):
    a=dict(re.findall(r'([\w-]+)="([^"]*)"',m.group(2)));t=m.group(1)
    if t=='polygon':d.polygon([P(*map(float,p.split(','))) for p in a['points'].split()],fill=a['fill'])
    if t=='polyline':d.line([P(*map(float,p.split(','))) for p in a['points'].split()],fill=a['stroke'],width=max(1,int(float(a['stroke-width'])*k)),joint='curve')
    if t=='text':d.text(P(float(a['x']),float(a['y'])),m.group(3),fill='#fff',font=f,anchor='mm')
    if t=='circle':x,y=P(float(a['cx']),float(a['cy']));q=float(a['r'])*k;d.ellipse([x-q,y-q,x+q,y+q],fill=a['fill'])
im.save(D+'plan.png')
