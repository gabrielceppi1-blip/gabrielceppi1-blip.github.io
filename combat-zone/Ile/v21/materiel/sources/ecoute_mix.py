# Are the words understood in the whole mix?
import sys,os,re,json,soundfile as sf
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));from base2 import *
sys.path.insert(0,MAT+'voix/src');import ecoute as E;from textes2 import T
a,sr=sf.read(MAT+'sons/f/film2_son.wav')
for k in DIT:
    for v,q in DIT[k]:
        s=DEB[k]+q;d=len(lit('fin2_'+v))/SR;f=MAT+'sons/f/_x.wav';sf.write(f,a[int(max(0,s-.25)*sr):int((s+d+.3)*sr)],sr);t,l=E.entend(f);print(v,round(E.ecart(T[v][1],t),2),round(l,2),'|',T[v][1],'|',t,flush=True)
