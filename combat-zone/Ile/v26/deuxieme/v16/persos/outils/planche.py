import json,sys,io,urllib.request as U,os,re
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor as X
B='/tmp/claude-0/s/676820219990/scratchpad/v16/persos/'; Image.MAX_IMAGE_PIXELS=20000000
kd,deb,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fm=int(sys.argv[4]) if len(sys.argv)>4 else 4000
bad=re.compile(r'low.?poly style|voxel|minecraft|roblox|fortnite|\bcs.?go\b|cs2|counter.?strike|valorant|call of duty|warzone|\bcod\b|pubg|half.?life|stalker|s\.t\.a\.l\.k|warhammer|halo\b|metal gear|resident evil|star wars|fallout|gta|overwatch|the last of us|left 4 dead|destiny|tarkov|battlefield|cyberpunk|apex legends|rainbow six|standoff|free fire|mass effect|gears of war|ripped',re.I)
L=[s for s in json.load(open(B+f'outils/l_{kd}.json')) if s['f'] and s['f']>=fm and not bad.search(s['n']+' '+s['d']+' '+' '.join(s['tags']))]
print(len(L)); L=L[deb:deb+n]
def g(s):
    try: return Image.open(io.BytesIO(U.urlopen(U.Request(s['img'],headers={'User-Agent':'Mozilla/5.0'}),timeout=25).read())).convert('RGB')
    except Exception as e: return Image.new('RGB',(200,113))
with X(8) as x: I=list(x.map(g,L))
c=8; w,h=240,150; S=Image.new('RGB',(c*w,-(-len(L)//c)*(h+14)),'black'); d=ImageDraw.Draw(S)
for i,(s,im) in enumerate(zip(L,I)):
    im=im.resize((w,int(im.height*w/im.width))); x,y=i%c*w,i//c*(h+14); S.paste(im.crop((0,0,w,h)),(x,y)); d.text((x+2,y+h),f"{deb+i} {s['f']//1000}k L{s['l']} {s['n']}"[:42],fill='yellow')
S.save(B+f'pl/{kd}_{deb}.jpg',quality=82)
