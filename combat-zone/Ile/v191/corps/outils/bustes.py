"""The portraits of vues/buste_*.png -> f/heros_buste_<id>.webp (300 x 380, nothing behind); and a sheet."""
from PIL import Image; import glob,os,sys
D='/tmp/claude-0/s/676820219990/scratchpad/v191/corps/'; L=sorted(os.path.basename(f)[6:-4] for f in glob.glob(D+'vues/buste_*.png')); c=9; S=Image.new('RGB',(200*c,254*(-(-len(L)//c))),(70,74,78)); T=0
for i,n in enumerate(L):
    im=Image.open(D+f'vues/buste_{n}.png').convert('RGBA').resize((300,380),Image.LANCZOS); o=D+f'f/heros_buste_{n}.webp'; im.save(o+'.x.webp',quality=86,method=6); os.replace(o+'.x.webp',o); T+=os.path.getsize(o); q=im.resize((200,254),Image.LANCZOS); S.paste(q,(i%c*200,i//c*254),q)
S.save(D+'vues/bustes1.jpg',quality=90); print(len(L),'portraits',T//1000,'ko',L)
