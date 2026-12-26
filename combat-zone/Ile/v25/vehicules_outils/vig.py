import json,urllib.request as U,io,sys,glob
from PIL import Image,ImageDraw
S={}
for f in glob.glob('l?.json'):S.update(json.load(open(f)))
L=sys.argv[2:];n=6;W=Image.new('RGB',(n*316,-(-len(L)//n)*200))
for i,p in enumerate(L):
    u=next((u for u in S if u.startswith(p)),None)
    if not u:print('?',p);continue
    s=S[u]
    try:
        im=Image.open(io.BytesIO(U.urlopen(s['img'],timeout=20).read())).convert('RGB');im=im.resize((316,200));W.paste(im,(i%n*316,i//n*200))
    except Exception as e:print(p,e)
    ImageDraw.Draw(W).text((i%n*316+5,i//n*200+5),p+' '+s['n'][:34]+' '+str(s['f']//1000)+'k',fill=(255,60,0))
W.save(sys.argv[1],quality=85)
