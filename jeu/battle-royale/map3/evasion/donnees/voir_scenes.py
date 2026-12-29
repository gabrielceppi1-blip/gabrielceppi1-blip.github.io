"""voir_scenes.py SCENE SORTIE "vues" [col] : la scene posee, sur son vrai sol ; hauteurs au-dessus du z de la scene"""
import sys,json;from planche import *
s,n,v=sys.argv[1:4];Z=30.;up=lambda q:','.join(str(round(float(k)+Z,3)) if i==2 else k for i,k in enumerate(q.split(',')));O=json.load(open(D+'essai/scenes.json'))[s];M=['ev_sol:sol_%s:near:0,0,%s,0'%(s,Z)]+['%s:%s:near,in:%s,%s,%s,%s'%(k,m,u,w,round(z+Z,3),a) for k,m,u,w,z,a in O]
photos(n,M,['>'.join(up(p) for p in q.split('>')) for q in v.split(';')],900,560,int(sys.argv[4]) if len(sys.argv)>4 else 2)
