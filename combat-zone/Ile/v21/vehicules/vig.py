import json,urllib.request as U,io,sys,glob
from PIL import Image,ImageDraw
S={}
for f in glob.glob('l?.json'):S.update(json.load(open(f)))
L=sys.argv[2:];n=5;W=Image.new('RGB',(n*380,-(-len(L)//n)*230))
for i,p in enumerate(L):
    u=next((u for u in S if u.startswith(p)),None)
    if not u:print('?',p);continue
    s=S[u]
    try:
        im=Image.open(io.BytesIO(U.urlopen(s['img'],timeout=20).read())).convert('RGB');im=im.resize((380,230));W.paste(im,(i%n*380,i//n*230))
    except Exception as e:print(p,e)
    ImageDraw.Draw(W).text((i%n*380+5,i//n*230+5),p+' '+s['n'][:34]+' '+str(s['f']//1000)+'k',fill=(255,60,0))
W.save(sys.argv[1],quality=85)
