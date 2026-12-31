"""allege.passe(j, blob, pose) : mêmes fichiers, moins lourds.
a) .bin et .bin.gz : même contenu exact, mieux serré (libdeflate 12 ; même format, la page l'ouvre déjà) ; b) .json envoyés à plat : serrés, drapeau 1 de liste.json (la page l'ouvre déjà) ;
c) images de table.json (images.py) : prises dans neufs/, reconnues par leur empreinte : une image changée depuis n'est pas touchée.
Relançable : un fichier déjà allégé est reconnu (serres.json) et ne bouge plus."""
import gzip,hashlib,json,os,sys,zlib
ICI=os.path.dirname(os.path.abspath(__file__))+'/';sys.path.insert(0,ICI+'lib')
try: import deflate
except Exception: deflate=None
sha=lambda b: hashlib.sha1(b).hexdigest()[:14]
charge=lambda n: json.load(open(ICI+n)) if os.path.exists(ICI+n) else {}
def passe(j,blob,pose,dit=print):
    T=charge('table.json');PT=charge('petits.json');Z=charge('serres.json');fait=set(Z.values());OU={};PB={};nh={};G={}
    for p in j['p']:
        o=0
        for h,t in zip(p[1][::2],p[1][1::2]): OU[h]=(p[0],o,t);o+=t
    def brut(h):
        if h not in OU: return blob(h)
        p,o,t=OU[h]
        if p not in PB: PB[p]=blob(p)
        return PB[p][o:o+t]
    def image(h):
        if h not in T or not os.path.exists(ICI+'neufs/'+h): return None
        if h not in nh: x=open(ICI+'neufs/'+h,'rb').read();nh[h]=(sha(x),x)
        return nh[h]
    def serre(n,h,plie):
        if h in nh: return nh[h]
        if h in fait: return None
        if h in Z:
            try: x=brut(Z[h]);assert sha(x)==Z[h];nh[h]=(Z[h],x);return nh[h]
            except Exception: pass
        b=brut(h)
        if n.endswith('.gz'): r=gzip.decompress(b);x=deflate.gzip_compress(r,12) if deflate else b;ok=lambda: gzip.decompress(x)==r
        else: r=zlib.decompress(b) if plie else b;x=min([zlib.compress(r,9)]+([deflate.zlib_compress(r,12)] if deflate else []),key=len);ok=lambda: zlib.decompress(x)==r
        x=bytes(x)
        if len(x)>=len(b)*(.997 if plie or n.endswith('.gz') else .9): Z[h]=h;fait.add(h);return None
        assert ok(),n;Z[h]=sha(x);nh[h]=(Z[h],x);return nh[h]
    for e in j['f']:
        n,z,plie,h=e[:4];q=n.rsplit('.',1)[-1]
        if q=='webp':
            if len(e)==7 and h in PT:  # publier --liste a ôté la petite version de la première visite : la remettre
                try: assert len(brut(PT[h][1]))==PT[h][0];e[7:]=PT[h]
                except Exception: pass
            for a,b in((1,3),(7,8)):
                if len(e)>b and (r:=image(e[b])): G['images']=G.get('images',0)+e[a]-len(r[1]);e[a]=len(r[1]);e[b]=r[0]
        elif q in('bin','gz') and (plie or q=='gz') and z>4000 or q=='json' and not plie and z>1500:
            r=serre(n,h,plie)
            if r: G[q]=G.get(q,0)+z-len(r[1]);e[1]=len(r[1]);e[3]=r[0];e[2]=1 if q!='gz' else plie
    json.dump(Z,open(ICI+'serres.json','w'))
    S={h for e in j['f'] for h in([e[3]]+([e[8]] if len(e)>8 else []))};neufs={}
    for p in j['p']:
        l=list(zip(p[1][::2],p[1][1::2]));k=[(nh[h][0] if h in nh and h not in S else h,h) for h,_ in l]
        if all(a==b for a,b in k): continue
        t=[(a,nh[b][1] if a!=b else brut(b)) for a,b in k];x=b''.join(v for _,v in t);h='p'+hashlib.sha1(x).hexdigest()[:13];pose('f/'+h,x);neufs[p[0]]=h;p[0]=h;p[1]=[v for a,c in t for v in(a,len(c))]
    dans={h for p in j['p'] for h in p[1][::2]}
    for h,x in nh.values():
        if h in S and h not in dans: pose('f/'+h,x)
    dit('allégé (Mo) :',{k:round(v/1e6,1) for k,v in G.items()},'; paquets refaits',len(neufs));return neufs
