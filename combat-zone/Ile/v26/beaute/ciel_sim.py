# the sky rule tried on the pictures themselves, without a page: before | after, as printed
import numpy as np
from PIL import Image
P='/tmp/claude-0/s/676820219990/scratchpad/plus26/ciel_';ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def pr(c,ex):
    c=np.maximum(c*ex,0);A=np.array([[.59719,.35458,.04823],[.076,.90834,.01566],[.0284,.13383,.83777]]);B=np.array([[1.60475,-.53108,-.07367],[-.10208,1.10813,-.00605],[-.00327,-.07276,1.07602]]);k=c@A.T;k=(k*(k+.0245786)-.000090537)/(k*(.983729*k+.432951)+.238081);c=np.clip(k@B.T,0,1);return np.where(c<.0031308,c*12.92,1.055*c**(1/2.4)-.055)
def roll(a,dx,dy): return np.roll(np.roll(a,dy,0),dx,1)
def regle(c,te):
    p=(c+sum(roll(c,i,j) for i in(-1,1) for j in(-1,1)))/5*np.array(te);l=p.mean(-1,keepdims=True)
    p=p*(1+1.25/(1+(l/.17)**2));d=np.maximum(p[...,2:]-p[...,:1],0);return p+d*np.array([.0,.095,.05])
R=[]
for n,te,f,x,y in(('kloofendal_48d_partly_cloudy',(1.1,1.04,.94),1.28,None,330),('evening_road_01',(1.18,1.14,1.02),1,None,330),('belfast_sunset',(1.05,.88,.80),1,None,330),('kloppenheim_07',(1.18,1.14,1.02),1,None,330)):
    im=np.asarray(Image.open(P+n+'.webp').convert('RGB'),float)/255;x=(900,1500,1200,2400)[len(R)];im=im[y:y+460,x:x+980];c=im*im*8*f;R.append(np.hstack([pr(c*np.array(te),.95),pr(regle(c,np.array(te)),.95)]))
Image.fromarray((np.vstack(R)*255).astype('uint8')).resize((1470,1380),Image.LANCZOS).save('/tmp/claude-0/s/676820219990/scratchpad/v26/beaute/vues/_ciel.jpg',quality=90)
