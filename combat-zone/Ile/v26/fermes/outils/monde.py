"""Common reading of the big map: ground, roads, rails, footprints."""
import json,math,glob,os,re
import numpy as np
S='/tmp/claude-0/s/676820219990/scratchpad/'
def lire(D=S+'plus26/'):
    J=lambda p:json.load(open(p,encoding='utf8'))
    pl=J(D+'placements_2.json');b0,h0=pl['bas'],pl['haut'];H=np.frombuffer(open(D+'hauteur_2.bin','rb').read(),'<u2').reshape(897,897).astype(float)/65535*(h0-b0)+b0
    A={}
    for f in glob.glob(D+'*.json')+glob.glob(S+'v15/donnees/beau/*.json'):
        if open(f,'rb').read(10)!=b'{"assets":':continue
        j=J(f)
        for k,a in j['assets'].items():
            if k not in A:A[k]={'pied':a.get('pied'),'taille':a.get('taille'),'tri':{n:sum((p.get('i') or 0) for p in P)//3 for n,P in a['parts'].items() if isinstance(P,list)},'f':os.path.basename(f),'nb':{n:len(P) for n,P in a['parts'].items() if isinstance(P,list)}}
    return pl,H,A
def boite(a):
    """Box of a model on the ground, in its own axes [x0,y0,x1,y1] or None"""
    if a.get('taille'):t=a['taille'];return [t[0],t[1],t[3],t[4]] if len(t)==6 else None
    return a.get('pied')
