"""dedans29.py : 12 vues de controle (interieurs, avion, portail) -> ../essai/dedans.jpg"""
import subprocess;from PIL import Image
D='/tmp/claude-0/s/676820219990/scratchpad/equipes/aerodrome/';E=D+'essai/'
V=['70,7.5,1.75>63.5,4.4,2.6,70','3,-50,1.9>5,-40,1.4,78','-27,21,1.75>-35,30,1.6,66','78,5,1.75>83,12,1.2,72','-95,16.5,1.75>-115,22,2,78','-84,16,1.75>-70,32,2.5,78','18,16,1.75>4,32,2.5,78','94,16.5,1.75>112,30,2.5,78','122.5,20.5,1.95>136,26,2,78','64,21.4,6.35>50,28,6,78','84,19,6.3>66,2,2,72','-64,14,1.75>-61,26,1.4,70']
subprocess.run(['python3',D+'donnees/vue29.py',E+'d.jpg',';'.join(V)],capture_output=True);W,H=660,330;o=Image.new('RGB',(3*W,4*H))
for i in range(12): o.paste(Image.open(E+'d_%d.jpg'%i).resize((W,H),Image.LANCZOS),(i%3*W,i//3*H))
o.save(E+'dedans.jpg',quality=86)
