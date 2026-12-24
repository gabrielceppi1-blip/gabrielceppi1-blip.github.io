from PIL import Image,ImageDraw
import glob,os,sys
R='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/'
for k,L in enumerate([sys.argv[2:]]):
    S=Image.new('RGB',(len(L)*3*330,2*335),'gray'); dr=ImageDraw.Draw(S)
    for i,n in enumerate(L):
        d=glob.glob(R+'*/'+n+'/Textures')[0]
        for j,(a,b) in enumerate([('body','color'),('head','color'),('opacity','color'),('body','normal'),('body','specular'),('head','specular')]):
            g=[f for f in os.listdir(d) if a in f and b in f]
            if g: m=Image.open(d+'/'+g[0]); print(n,g,m.size,m.mode); m=m.convert('RGB').resize((330,330)); S.paste(m,(i*990+j%3*330,j//3*335))
        dr.text((i*990+4,4),n,fill='yellow')
    S.save(sys.argv[1],quality=85)
