import urllib.request,json,sys,io
from PIL import Image,ImageDraw
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/beton29/'
U='''f9088f1cfaa74165a0a913afde00e2a3 84cd8adb9d104010b10f3fa89e5f6a70 3ed31d7a62204f758d7c8bbf519ac4e5 a4e3c92df5a6433e91f50d9e73d4d784 3ee4f4ffb57e4a66a968dd3491e48711 4c4997c1570f40fd98c0d38d689fc9bf 48c77f54fa4d4b8c97749532a9d0fb52 bdd68dcc73be430dbffff61017c95fb8 599fe76d3fde40068653d187e98490bd a294549f416149ad823dddf804f69610 2d756fd676bc43dfb77f5dc22313bbad 8d1d88a5955f4e7da13562bb7bec146f 8c343b1ce4724631b4623e9ef7778163 935fab212d504279af8b63b0b6d78030 482fc2ec1008460c9b890b5c4b7b881f feb675a8779a45bba90071334e25d9e5 b602588359c34d3f8d3bea3f5734182c 49851dc7a51b43bda6aea06856c26a85 b473c900833648ee937646989f4e00a4 744cd75cc35444c6bd7015b6a9db3e6f'''.split()
g=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'curl/8'}),timeout=40).read()
P=Image.new('RGB',(5*380,4*235));d=ImageDraw.Draw(P)
for i,u in enumerate(U):
    try:
        m=json.loads(g('https://api.sketchfab.com/v3/models/'+u));t=min(m['thumbnails']['images'],key=lambda q:abs(q['width']-480))['url'];I=Image.open(io.BytesIO(g(t))).convert('RGB').resize((380,214));P.paste(I,((i%5)*380,(i//5)*235));d.text(((i%5)*380+4,(i//5)*235+216),'%d %s'%(i,m['name'][:44]),fill=(255,255,255));print(i,u,m['name'],'|',m['user']['displayName'],'|',m['license'].get('label'))
    except Exception as e: print(i,u,'ERR',e)
P.save(D+'sk/vignettes.jpg',quality=85)
