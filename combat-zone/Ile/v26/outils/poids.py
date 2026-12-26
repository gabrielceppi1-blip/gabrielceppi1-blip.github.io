import json,os,zlib,gzip,struct,collections
L=json.load(open('f/liste.json'));noms=os.listdir('f');par={}
for n in noms: par.setdefault(n.split('.')[0],n)
def webp(b):
    k=b[12:16]
    if k==b'VP8X': return 1+int.from_bytes(b[24:27],'little'),1+int.from_bytes(b[27:30],'little')
    if k==b'VP8L': v=int.from_bytes(b[21:25],'little'); return 1+(v&0x3fff),1+(v>>14&0x3fff)
    return struct.unpack('<H',b[26:28])[0]&0x3fff,struct.unpack('<H',b[28:30])[0]&0x3fff
def brut(b,n):
    if b[:4]==b'RIFF' and b[8:12]==b'WEBP': w,h=webp(b); return w*h*4,'images'
    if b[:2]==b'\x1f\x8b': return len(gzip.decompress(b)),'modèles et données'
    try: return len(zlib.decompress(b)),'modèles et données'
    except Exception: pass
    try: return len(zlib.decompress(b,-15)),'modèles et données'
    except Exception: pass
    e=n.rsplit('.',1)[-1]; return len(b),('sons et films' if e in('mp3','ogg','opus','m4a','webm','mp4','wav') else 'autres')
for t in('PC','tel'):
    z=r=0;C=collections.Counter();R=collections.Counter();abs_=0
    for x in L:
        if t=='tel' and x[5]: continue
        if t=='PC' and x[0]=='film_tel.webm': continue
        id_=(x[8] if t=='tel' and len(x)>8 and x[8] else x[3]);f=par.get(id_)
        if not f: abs_+=1; continue
        b=open('f/'+f,'rb').read();a,k=brut(b,x[0]);z+=len(b);r+=a;C[k]+=len(b);R[k]+=a
    print(t,'compressé',round(z/1e6),'brut',round(r/1e6),'absents',abs_,{k:(round(C[k]/1e6),round(R[k]/1e6)) for k in C})
print(os.path.getsize('jeu.js')/1e6)
