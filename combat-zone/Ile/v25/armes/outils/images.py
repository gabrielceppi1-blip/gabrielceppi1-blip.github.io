import json,struct,sys,os,io
from PIL import Image,ImageDraw
D='/tmp/claude-0/s/676820219990/scratchpad/v25/armes/';T=[]
for u in sys.argv[2:]:
    b=open(f'{D}dl/{u}/m.glb','rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);B=b[28+n:];o=f'{D}dl/{u}/t';os.makedirs(o,exist_ok=True)
    def img(t):
        if t is None:return None
        i=J['images'][J['textures'][t['index']].get('source',J['textures'][t['index']].get('extensions',{}).get('EXT_texture_webp',{}).get('source'))];v=J['bufferViews'][i['bufferView']];a=v.get('byteOffset',0);return Image.open(io.BytesIO(B[a:a+v['byteLength']])).convert('RGB')
    for m in J['materials']:
        p=m.get('pbrMetallicRoughness',{});N=m['name'].replace('/','_').replace(' ','_')
        for k,t in(('col',p.get('baseColorTexture')),('nor',m.get('normalTexture')),('arm',p.get('metallicRoughnessTexture'))):
            i=img(t)
            if i:i.save(f'{o}/{N}_{k}.png');(k=='col' and T.append((u+' '+N,i)))
        print(u,N,p.get('baseColorFactor'),p.get('metallicFactor'),p.get('roughnessFactor'),[k for k in('col','nor','arm') if os.path.exists(f'{o}/{N}_{k}.png')],os.path.exists(f'{o}/{N}_col.png') and Image.open(f'{o}/{N}_col.png').size)
C=4;w=480;s=Image.new('RGB',(C*w,-(-len(T)//C)*(w+14)));d=ImageDraw.Draw(s)
for k,(n,i) in enumerate(T):s.paste(i.resize((w,w)),(k%C*w,k//C*(w+14)));d.text((k%C*w+3,k//C*(w+14)+w+1),n,fill=(255,255,0))
s.save(D+'log/'+sys.argv[1]+'.jpg',quality=82)
