# python3 planche.py <minutes> : the newest pictures of the maps, six to a sheet
import glob,os,sys,time
from PIL import Image,ImageDraw,ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES=True
S='/tmp/claude-0/s/676820219990/scratchpad/v192/';m=float(sys.argv[1])*60;D={}
for f in glob.glob(S+'cartes/*/vues/**/*.jpg',recursive=True)+glob.glob(S+'manche/vues/*.jpg')+glob.glob(S+'pose/vues/*.jpg'):
    if time.time()-os.path.getmtime(f)<m and 'plan' not in os.path.basename(f): D.setdefault(f.replace(S,'').split('/vues')[0],[]).append(f)
L=[]
for k,v in D.items(): L+=sorted(v,key=os.path.getmtime)[-3:]
L=L[:15];o=Image.new('RGB',(1950,370*max(1,-(-len(L)//3))),(20,20,20));q=ImageDraw.Draw(o)
for k,f in enumerate(L):
    i=Image.open(f).convert('RGB');i.thumbnail((646,366));o.paste(i,((k%3)*650,(k//3)*370));q.text(((k%3)*650+6,(k//3)*370+4),f.replace(S,''),(255,255,0))
o.save(S+'oeil.jpg',quality=82);print([f.replace(S,'') for f in L])
