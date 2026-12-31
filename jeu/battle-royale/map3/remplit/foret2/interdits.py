"""interdits.py : distance (m, par case de 1 m, nord en haut) aux cours et acces des autres equipes, aux cables et aux points utiles (coffres, vehicules, tireurs)."""
import json,glob,os,numpy as np
from PIL import Image,ImageDraw
from scipy.ndimage import distance_transform_edt as edt
ICI=os.path.dirname(os.path.abspath(__file__));TYRO=[((-501.1,406.8),(-476.,330.))]      # descente du camping : absente de PL['tyroliennes'] de final/etat
def interdit(Z,X=None):
    x0,x1,y0,y1=Z;I=Image.new('L',(x1-x0+1,y1-y0+1));d=ImageDraw.Draw(I);p=lambda P:[(q[0]-x0,y1-q[1]) for q in P]
    for f in sorted(glob.glob(ICI+'/../*/cours.json')): [d.polygon(p(q['pts']),fill=1,outline=1) for q in json.load(open(f))]
    for f in sorted(glob.glob(ICI+'/../*/acces.json')): [d.line(p(q['pts']),fill=1,width=max(1,round(q.get('l',4.5)))) for q in json.load(open(f))]
    if X:
        for t in [(t['de'],t['a']) for t in X.PL['tyroliennes']]+TYRO: d.line(p(t),fill=1,width=7)
        for q in [c[:2] for c in X.C['coffres']]+[v[1:3] for v in X.PL['vehicules']]+[v[:2] for v in X.PL['quads']]+[v[:2] for v in X.PL['snipers']]+[v[:2] for v in X.PL['helis']]: a,b=p([q])[0];d.ellipse((a-1,b-1,a+1,b+1),fill=1)
    m=np.array(I)>0;return edt(~m) if m.any() else np.full(m.shape,99.)
