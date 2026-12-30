"""meubles tournes vers le mur : pour chaque objet 'piece'/'quai' de mis.json, distance du devant (-y local ou +y) au mur ; leger"""
import sys;sys.path[:0]=['.','..'];from terrasses4 import *;import pose_gares4 as G
E=S+'remplit/gares4/';D={**json.load(open(S+'plein/dims.json'))};import glob
for f in glob.glob(S+'remplit/*/dims_*.json')+glob.glob(S+'remplit/*/kit/dims_*.json'): D.update(json.load(open(f)))
P=json.load(open('essai/mis.json'))['P'];g='CLAIR-ALLÉE';b=next(p for p in P if p[0]=='g4_gare_b');a=math.radians(b[4]);C_,S_=math.cos(a),math.sin(a);W=12.4
for p in P:
    if p[5]!='piece' or math.dist(p[1:3],b[1:3])>12: continue
    dx,dy=p[1]-b[1],p[2]-b[2];u,v=dx*C_+dy*S_,-dx*S_+dy*C_;t=(p[4]-b[4])%360;d=D[p[0]];print(p[0],'u',round(u,1),'y',round(v,1),'tour',round(t),'boite',[round(w,2) for w in d[0]+d[1]],'z',round(p[3]-b[3],2))
