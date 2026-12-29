"""planche29.py : 6 vues -> ../planche.jpg"""
import subprocess;from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';E=D+'essai/'
V=['4,-108,80>4,4,0,58','47,-12,1.75>66,10,3.4,72','-66,-7,1.75>-34,16,5.5,66','-24.5,17,1.75>-36,34,2.6,66','70,7.5,1.75>63.5,4.4,2.6,70','74,19.5,1.75>57,27,2.4,76','64.5,4.7,2.85>64.0,-6,2.3,78','6,-52,1.75>-14,0,3.,72','-89,-3,1.75>-106,16,4.2,66','36,41,1.75>70,31,3.6,72']
import sys;V=sys.argv[1].split(';') if len(sys.argv)>1 else V
print(subprocess.run(['python3',D+'donnees/vue29.py',E+'p.jpg',';'.join(V)],capture_output=True,text=True).stdout[-700:])
W,H=1000,500;o=Image.new('RGB',(2*W+8,((len(V)+1)//2)*(H+8)-8),(255,255,255));[o.paste(Image.open(E+'p_%d.jpg'%i).resize((W,H),Image.LANCZOS),(i%2*(W+8),i//2*(H+8))) for i in range(len(V))];o.save(D+'planche.jpg',quality=88)
