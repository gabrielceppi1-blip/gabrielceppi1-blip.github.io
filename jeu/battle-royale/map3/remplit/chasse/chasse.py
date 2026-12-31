"""chasse.py <pret> <data> : corrections de la chasse aux defauts (corrections.json, faites par liste.py) sur une map posee. A lancer apres « bouches du metro » et AVANT donnees3. Relancable ; rien n'est supprime (enterre a z=-500), un cousin est ajoute au bout de sa liste.
Ligne : [modele, x,y,z, x2,y2,z2,tour2, modele2, raison]"""
import sys,os,json,math,gzip,struct
ICI=os.path.dirname(os.path.abspath(__file__))+'/';P=sys.argv[1].rstrip('/')+'/';D=sys.argv[2].rstrip('/')+'/'
L=lambda f:json.load(open(f,encoding='utf8'))
def ecris(f,o):
    with open(f+'.tmp','w',encoding='utf8') as h: json.dump(o,h,ensure_ascii=False,separators=(',',':'))
    os.replace(f+'.tmp',f)
A=L(ICI+'corrections.json');C=L(P+'m2_carte.json');PL=L(D+'m2_placements.json');faits=set();neufs=0
pres=lambda q,x,y,z,r=.3:isinstance(q,list) and math.hypot(q[0]-x,q[1]-y)<r and abs(q[2]-z)<.5
ici=lambda q,x,y,z,t:pres(q,x,y,z,.01) and abs(q[2]-z)<.01 and (z<-100 or abs((q[3]-t+180)%360-180)<.05)
for I in(C['inst'],PL.get('inst',{})):
    for i,(n,x,y,z,x2,y2,z2,t2,m,_) in enumerate(A):
        if any(ici(q,x2,y2,z2,t2) for q in I.get(m) or []): faits.add(i);continue      # deja fait
        s=[q for q in I.get(n) or [] if pres(q,x,y,z)]
        if not s: continue
        q=min(s,key=lambda q:math.dist(q[:3],(x,y,z)));faits.add(i)
        if m==n: q[:4]=[x2,y2,z2,t2]
        elif m in I: I[m].append([x2,y2,z2,t2,*q[4:]]);q[2]=-500.;neufs+=1
K=L(ICI+'coffres_corriges.json') if os.path.exists(ICI+'coffres_corriges.json') else [];k=0      # [lieu, x,y,z, x2,y2,z2,angle2] : coffres refuses par coffres_fixes.py
for n,x,y,z,x2,y2,z2,a in K:
    q=[q for q in C['coffres'] if q[4]==n and (math.dist(q[:3],(x,y,z))<.3 or math.dist(q[:3],(x2,y2,z2))<.02)]
    if q: q[0][:4]=[x2,y2,z2,a];k+=1
V=L(ICI+'engins.json') if os.path.exists(ICI+'engins.json') else [];v=set()      # vehicules a conduire : [sorte, x,y,a, [x2,y2,a2], pourquoi]
J=L(P+'m2_jeu.json')
for I in(J,PL):
    for i,(s,x,y,a,p,_) in enumerate(V):
        for l,o in((I.get('vehicules',[]),1),(I.get('quads',[]),0)):
            for q in l:
                if p and (math.hypot(q[o]-x,q[o+1]-y)<.3 or math.hypot(q[o]-p[0],q[o+1]-p[1])<.02) and (o==0 or q[0]==s): q[o:o+3]=p;v.add(i)
ecris(P+'m2_jeu.json',J);print('coffres',k,'sur',len(K),'; vehicules',len(v),'sur',len(V))
ecris(P+'m2_carte.json',C);ecris(D+'m2_placements.json',PL)
print('chasse',len(faits),'sur',len(A),'; cousins poses',neufs//2,'; introuvables',[[a[0],round(a[1]),round(a[2])] for i,a in enumerate(A) if i not in faits][:12])
def rustines():      # les trous du bitume aux raccords des voies (trous.py, rustines.py) : des pieces de chaussee en plus au bout de m2_voies
    f=P+'m2_voies.bin.gz';V=L(P+'m2_voies.json');R=L(ICI+'rustines.json') if os.path.exists(ICI+'rustines.json') else []
    if not R: return
    B=bytearray(gzip.open(f).read());d=[v for v in V if v.get('chasse')]
    if d: del B[min(v['p'] for v in d):];V=[v for v in V if not v.get('chasse')]
    for r in R:
        A=[(v[0],v[2],-v[1]) for v in r['v']];mn=[min(a[k] for a in A) for k in range(3)];sz=[max(max(a[k] for a in A)-mn[k],.001) for k in range(3)];o={'n':r['n'],'m':r['m'],'k':0,'nv':len(A),'ni':len(r['i']),'mn':[round(x,3) for x in mn],'sz':[round(x,4) for x in sz],'chasse':1}
        for c,b in(('p',b''.join(struct.pack('<3H',*(max(0,min(65535,round((a[k]-mn[k])/sz[k]*65535))) for k in range(3))) for a in A)),('q',b'\0\x7f\0\0'*len(A)),('u',b''.join(struct.pack('<2f',a[0]-69,a[2]-298) for a in A)),('b',b''.join(struct.pack('<4h',v[3],100,9900,v[4]) for v in r['v'])),('x',struct.pack('<%dH'%len(r['i']),*r['i']))):
            while len(B)%4: B.append(0)
            o[c]=len(B);B+=b
        V.append(o)
    with gzip.GzipFile(f+'.tmp','wb',6,mtime=0) as h: h.write(bytes(B))
    os.replace(f+'.tmp',f);ecris(P+'m2_voies.json',V);print('rustines de bitume',len(R),'(deja la : %d)'%len(d))
rustines()
