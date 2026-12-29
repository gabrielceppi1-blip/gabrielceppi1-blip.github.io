"""planche29.py : 6 vues -> ../planche.jpg"""
import subprocess;from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';E=D+'essai/'
V=['4,-112,84>4,-2,0,58']+['-66,-7,1.75>-34,16,5.5,66','43,-4,1.75>63,18,5,68','17,3,1.75>33,21,11,72','-36,43.5,1.75>-33,14,3.6,74']
import sys;V=sys.argv[1].split(';') if len(sys.argv)>1 else V+['74,19.5,1.75>57,27,2.6,76','121,-6,1.75>112,20,4.5,80','-88,0,1.75>-108,16,5.5,68','27.6,19.4,18.45>-35,4,3,72','92,42,1.75>60,30,5,72']
print(subprocess.run(['python3',D+'donnees/vue29.py',E+'p.jpg',';'.join(V)],capture_output=True,text=True).stdout[-700:])
W,H=1000,500;o=Image.new('RGB',(2*W+8,((len(V)+1)//2)*(H+8)-8),(255,255,255));[o.paste(Image.open(E+'p_%d.jpg'%i).resize((W,H),Image.LANCZOS),(i%2*(W+8),i//2*(H+8))) for i in range(len(V))];o.save(D+'planche.jpg',quality=88)
