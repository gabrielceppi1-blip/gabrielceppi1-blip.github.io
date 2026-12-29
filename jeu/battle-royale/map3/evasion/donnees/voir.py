"""voir.py SORTIE fichier "objet:x,y,z,a;…" "vues" [col] """
import sys;from planche import *
n,f,m,v=sys.argv[1:5];photos(n,['%s:%s:near,in:%s'%(tuple(q.split(':')) if q.count(':')==2 else (f,*q.split(':'))) for q in m.split(';')],v.split(';'),900,560,int(sys.argv[5]) if len(sys.argv)>5 else 2)
