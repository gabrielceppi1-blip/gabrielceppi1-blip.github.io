"""matieres_dehors.py : ardoise gris chaud et tuile passee, tirees de nos images d'avant (avant_dehors/, fs_tuile du fort). py.sh matieres_dehors.py"""
from PIL import Image;import numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/equipes/';A=S+'manoir/avant_dehors/';O=S+'manoir/pret/'
def lis(f): return np.asarray(Image.open(f).convert('RGB'),'f4')
def sort(a,f,q=82): Image.fromarray(np.clip(a,0,255).astype('u1')).save(O+f,quality=q,method=5)
def passe(a,ton,contraste,garde):
    l=a@np.array([.3,.59,.11],'f4');k=(l/l.mean())**contraste;c=a-l[...,None];c-=c.mean((0,1));return k[...,None]*np.array(ton,'f4')+garde*c
sort(passe(lis(A+'ml_ardoise_col.webp'),(106,105,102),1.3,.3),'ml_ardoise_col.webp')
r=lis(A+'ml_ardoise_arm.webp');r[...,1]=np.clip(r[...,1]*.35+165,0,255);sort(r,'ml_ardoise_arm.webp',80)
sort(passe(lis(S+'fort/pret/fs_tuile_col.webp'),(146,96,72),1.05,.6),'ml_tuile_col.webp')
sort(passe(lis(S+'vertige/pret/vt_dalle_col.webp'),(206,190,158),.6,.4),'ml_dalle_col.webp')
print('ok')
