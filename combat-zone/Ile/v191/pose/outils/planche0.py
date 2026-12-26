from PIL import Image,ImageDraw
import glob,os
R='/home/user/microsoft/microsoft-rocketbox/Assets/Avatars/'
L=[d for d in sorted(glob.glob(R+'Adults/*'))+sorted(glob.glob(R+'Professions/*')) if not any(k in d for k in('Military','Police','Security'))]
fs=[(d,glob.glob(d+'/*.png')) for d in L]; fs=[(os.path.basename(d),g[0]) for d,g in fs if g]; print(len(fs)); im=Image.open(fs[0][1]); print(im.size)
for part in range(0,len(fs),30):
    S=Image.new('RGB',(5*384,6*230),'gray'); dr=ImageDraw.Draw(S)
    for i,(n,f) in enumerate(fs[part:part+30]):
        m=Image.open(f).convert('RGB'); m=m.crop((0,0,400,720)) if 0 else m; m.thumbnail((380,214)); S.paste(m,(i%5*384,i//5*230)); dr.text((i%5*384+2,i//5*230+216),n[-22:],fill='white')
    S.save(f'vues/base{part//30}.jpg',quality=85)
