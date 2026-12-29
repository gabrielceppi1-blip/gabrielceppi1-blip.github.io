"""Inventaire des images : taille, sorte de compression, pixels."""
import struct,collections,re,pickle
from base import *
R_=[]
par=sorted((e for e in J['f'] if e[0].endswith('.webp')),key=lambda e:OU.get(e[3],('',0))[0])
def tete(b):
    k=b[12:16];c=[];o=12
    while o+8<=len(b):
        t=b[o:o+4];z=struct.unpack('<I',b[o+4:o+8])[0];c.append(t.decode('latin1'));
        if t==b'VP8 ': w,h=struct.unpack('<HH',b[o+14:o+18]);return 'lossy'+('+A' if 'ALPH' in c else ''),w&16383,h&16383
        if t==b'VP8L': v=struct.unpack('<I',b[o+9:o+13])[0];return 'lossless',(v&16383)+1,((v>>14)&16383)+1
        o+=8+z+(z&1)
    return '?',0,0
seuls=[e for e in par if e[3] not in OU]
# lit les têtes par lot avec git cat-file
p=subprocess.Popen(['git','-C',R,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
for e in par:
    if e[3] in OU: b=brut(e[3])
    else:
        p.stdin.write((C+':combat/f/'+e[3]+'\n').encode());p.stdin.flush();h=p.stdout.readline().split();b=p.stdout.read(int(h[2]));p.stdout.read(1)
    s,w,h=tete(b);R_.append((e[0],e[1],s,w,h,e[7] if len(e)>8 else 0))
pickle.dump(R_,open(D+'inv.pkl','wb'))
