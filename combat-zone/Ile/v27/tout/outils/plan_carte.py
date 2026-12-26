"""python3 plan_carte.py : data/m2_plan.webp, the drawn map in the game: 1024 points for 1537 m (x -768.5..768.5, north at the top), from essai/plan_nu/sans.png (PLAN.jpg without its words, its signs and its little trains)."""
from PIL import Image,ImageFilter
J='/tmp/claude-0/s/676820219990/scratchpad/v27/jeu/';im=Image.open(J+'essai/plan_nu/sans.png').convert('RGB')
XG,YH,S=-752,688,2000/1520;N=2048;H=768.5
# the sheet stops at x -752 and +768: the sea beyond takes the colour of its edge
x0=(-H-XG)*S;y0=(YH-H)*S;x1=(H-XG)*S;y1=(YH+H)*S;W,Ht=im.size
q=Image.new('RGB',(round(x1-x0),round(y1-y0)));ox,oy=round(-x0),round(-y0)
q.paste(im.crop((0,0,1,Ht)).resize((q.width,Ht)),(0,oy));q.paste(im.crop((W-1,0,W,Ht)).resize((max(1,q.width-ox-W+1),Ht)),(ox+W-1,oy));q.paste(im,(ox,oy))
if oy>0: q.paste(q.crop((0,oy,q.width,oy+1)).resize((q.width,oy)),(0,0))
if oy>0: q.paste(q.crop((0,0,q.width,oy+60)).filter(ImageFilter.GaussianBlur(45)).crop((0,0,q.width,oy+8)),(0,0))
q=q.resize((1024*2,1024*2),Image.LANCZOS)
q.save(J+'data/m2_plan.webp',quality=86,method=6);q.resize((900,900)).save(J+'essai/plan_vue.jpg',quality=80);print(q.size)
