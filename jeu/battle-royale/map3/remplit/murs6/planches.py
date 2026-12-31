"""planches.py : plusieurs plans cote a cote -> image"""
import sys;from plan import *
def colle(L,larg,f):
    x=y=h=0;pos=[]
    for i in L:
        if x+i.width>larg and x: x=0;y+=h+8;h=0
        pos.append((x,y));x+=i.width+8;h=max(h,i.height)
    I=Image.new('RGB',(larg,y+h),'white');[I.paste(i,p) for i,p in zip(L,pos)];I.save(f);print(f,I.size)
if __name__=='__main__': colle([plan(a.split(':')[0],float(a.split(':')[1]),ech=float(sys.argv[2])) for a in sys.argv[3:]],1700,sys.argv[1])
