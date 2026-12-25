"""zip_loin.py : reads a zip on a server piece by piece (only what is asked). python -I zip_loin.py list | get <folder> <name>…"""
import sys,io,zipfile,urllib.request as U,os
URL='https://zenodo.org/api/records/8127870/files/100STYLE.zip/content'
class Loin(io.RawIOBase):
    def __init__(s,u): s.u=u;s.p=0;r=U.urlopen(U.Request(u,headers={'Range':'bytes=0-0'}),timeout=60);s.n=int(r.headers['Content-Range'].split('/')[1]);s.c={}
    def seekable(s): return True
    def readable(s): return True
    def seek(s,o,w=0): s.p={0:o,1:s.p+o,2:s.n+o}[w];return s.p
    def tell(s): return s.p
    def read(s,n=-1):
        if n<0: n=s.n-s.p
        n=min(n,s.n-s.p);B=1<<20;o=bytearray()
        while n>0:
            k=s.p//B
            if k not in s.c:
                if len(s.c)>40: s.c.pop(next(iter(s.c)))
                for t in range(4):
                    try: s.c[k]=U.urlopen(U.Request(s.u,headers={'Range':f'bytes={k*B}-{min(s.n,(k+1)*B)-1}'}),timeout=60).read();break
                    except Exception as e: err=e
                else: raise err
            a=s.p-k*B;q=s.c[k][a:a+n];o+=q;s.p+=len(q);n-=len(q)
        return bytes(o)
    def readinto(s,b): d=s.read(len(b));b[:len(d)]=d;return len(d)
z=zipfile.ZipFile(io.BufferedReader(Loin(URL),1<<16))
if sys.argv[1]=='list':
    for i in z.infolist(): print(i.file_size,i.filename)
else:
    out=os.path.realpath(sys.argv[2])
    for n in sys.argv[3:]:
        p=os.path.realpath(os.path.join(out,os.path.basename(n)));assert p.startswith(out+os.sep);open(p,'wb').write(z.read(n));print(p,os.path.getsize(p),flush=True)
