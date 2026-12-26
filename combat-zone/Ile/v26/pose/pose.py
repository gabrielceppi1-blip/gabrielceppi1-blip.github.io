"""python3 pose.py [code=<folder of the game>] [data=<folder of the data>] [seulement=code|data] : puts the six big places of V2.6 in an assembled game (after assemble.py). By default S/v25/Final25 and S/plus25 are NOT touched: the two folders must be named.
Data files are hard links shared by other folders: they are never written in place, always taken off and made anew. Run twice: the second time it says so and changes nothing.
Exit code 1 when something does not fit."""
import json,os,sys,shutil,math,glob
import numpy as np
from PIL import Image,ImageDraw,ImageFilter
S='/tmp/claude-0/s/676820219990/scratchpad/';ICI=S+'v26/pose/';MOD=S+'v26/lieux/modeles/';A=dict(x.split('=',1) for x in sys.argv[1:] if '=' in x);mal=[];J=lambda p:json.load(open(p,encoding='utf8'))
if not A.get('code') and not A.get('data'):sys.exit('pose.py code=<jeu> data=<donnees>')
PL_=J(ICI+'places.json');PI=PL_['pieces'];BEAU=S+'v15/donnees/beau/'
# ---------- code ----------
if A.get('code') and A.get('seulement')!='data':
    O=A['code'].rstrip('/')+'/';n=0;T={}
    for f,a,b in J(ICI+'corr.json'):
        if f not in T:
            if not os.path.exists(O+f):mal.append(f+' absent');continue
            T[f]=open(O+f,encoding='utf8').read()
        k=T[f].count(a)
        if b in T[f]:n+=1  # already there
        elif k==1:T[f]=T[f].replace(a,b);n+=1
        else:mal.append(f'{f} : texte trouvé {k} fois : '+a[:90])
    if not mal:
        for f,t in T.items():os.remove(O+f);open(O+f,'w',encoding='utf8').write(t)
        for f in glob.glob(ICI+'neuf/*.js'):shutil.copy(f,O)
    print(f'code : {n} corrections')
# ---------- data ----------
def donnees(D):
    global mal
    def ecrit(o,n):
        t=D+n+'.n';json.dump(o,open(t,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'));os.replace(t,D+n)
    pl=J(D+'placements_2.json');I=pl['inst']
    if any(p['neuf'] in I for p in PI):print('données : déjà posé');return
    bu,po=J(D+'butin_2.json'),J(D+'portes_2.json');F={}
    for p in PI:
        n=p['neuf'];j=J(MOD+n+'.json');F[n]=j['assets'][n]
        for k,d in j['mats'].items():
            if k.startswith('kit_') and k!='kit_vitre':d.update(couleur=k+'_col.webp',relief=k+'_nor.webp',rugosite_metal=k+'_arm.webp')
            for c in('couleur','relief','rugosite_metal'):
                if d.get(c) and not os.path.exists(D+d[c]) and not os.path.exists(BEAU+d[c]):mal.append(f'image absente : {d[c]} ({k}, {n})')
        bu.update(j.get('butin') or {});L=bu.get(n,[])
        for x,y,z,z1 in p.get('butin',[]):
            q=[v for v in L if v[:3]==[x,y,z]]
            if len(q)!=1:mal.append(f'{n} : butin {x}, {y} absent')
            for v in q:v[2]=z1
        po[n]=p['portes'];ecrit(j,'plus_'+n+'.json');t=D+'plus_'+n+'.bin'
        if os.path.exists(t):os.remove(t)
        shutil.copy(MOD+n+'.bin',t)
    # what stands in the way
    for p in PI:
        for k,x,y in p['oter']:
            L=I.get(k,[]);q=[v for v in L if math.hypot(v[0]-x,v[1]-y)>.3]
            if len(q)!=len(L)-1:mal.append(f"{p['neuf']} : {k} vers {x}, {y} : {len(L)-len(q)} trouvé")
            I[k]=q
        for k,x,y,u,w in p.get('pousser',[]):
            q=[v for v in I.get(k,[]) if math.hypot(v[0]-x,v[1]-y)<.3];g=math.radians(p['tour'])
            if len(q)!=1:mal.append(f"{p['neuf']} : {k} vers {x}, {y} absent")
            for v in q:v[0]=round(v[0]+u*math.cos(g)-w*math.sin(g),2);v[1]=round(v[1]+u*math.sin(g)+w*math.cos(g),2)
        for x,y,dx,dy in p.get('quads',[]):
            q=[v for v in pl['quads'] if math.hypot(v[0]-x,v[1]-y)<.3]
            if len(q)!=1:mal.append(f'quad vers {x}, {y} absent')
            for v in q:v[0]=round(v[0]+dx,2);v[1]=round(v[1]+dy,2)
    # ---------- the ground ----------
    N=897;b0,h0=pl['bas'],pl['haut'];H=np.frombuffer(open(D+'hauteur_2.bin','rb').read(),'<u2').reshape(N,N).astype(float)/65535*(h0-b0)+b0;H1=H.copy()
    ii,jj=np.mgrid[0:N,0:N];X=jj-448.;Y=448.-ii;s_=lambda t:(lambda u:u*u*(3-2*u))(np.clip(t,0,1))
    loc=lambda p,x,y:((x-p['x'])*math.cos(math.radians(p['tour']))+(y-p['y'])*math.sin(math.radians(p['tour'])),-(x-p['x'])*math.sin(math.radians(p['tour']))+(y-p['y'])*math.cos(math.radians(p['tour'])))
    pied={}
    for f in glob.glob(D+'plus_*.json'):
        try:
            for k,a in J(f)['assets'].items():
                if a.get('pied') and k in I:pied[k]=a['pied']
        except Exception:pass
    def hors(x,y,r):
        """How far from the houses that stay (up to r)."""
        m=np.full(np.shape(x),float(r))
        for k,b in pied.items():
            for v in I[k]:
                g=math.radians(v[3]);dx,dy=x-v[0],y-v[1];u,w=dx*math.cos(g)+dy*math.sin(g),-dx*math.sin(g)+dy*math.cos(g);e=v[4]
                m=np.minimum(m,np.hypot(np.maximum(0,np.maximum(b[0]*e-u,u-b[2]*e)),np.maximum(0,np.maximum(b[1]*e-w,w-b[3]*e))))
        return m
    plats=[]
    for p in PI:
        q=p.get('aplanir')
        if not q:continue
        i0,j0=int(448-p['y']),int(p['x']+448);c=np.s_[i0-30:i0+31,j0-30:j0+31];x,y=X[c],Y[c];f=lambda x,y,p=p,q=q:(lambda uv:np.hypot(np.maximum(0,np.abs(uv[0])-q['demi'][0]),np.maximum(0,np.abs(uv[1])-q['demi'][1])))(loc(p,x,y))
        d=f(x,y);t=s_(1-d/q['fondu'])*np.where(d<=.01,1,s_((hors(x,y,9)-.8)/q['garde']));H1[c]+=(p['z']-H1[c])*t;plats.append((p,f));print(f"{p['neuf']} : sol de {H[c][d==0].min():.2f} à {H[c][d==0].max():.2f}, mis à {p['z']}")
        for k in list(I):
            if k.startswith(('sapin','arbre','buisson','souche','rocher','bois_mort')):
                a=len(I[k]);I[k]=[v for v in I[k] if f(v[0],v[1])>1.5];
                if len(I[k])<a:print('  ôté',k,a-len(I[k]))
    # the lake: a hollow dug at the foot of the dam, in its own axes
    q=PL_['lac'];B=next(p for p in PI if p['neuf']=='barrage_malrive');u,v=loc(B,X,Y)
    def rive(u,v):
        """Metres inside the shore, soft where two rounds meet, a little uneven."""
        e=np.zeros(np.shape(u))
        for a,b,r in q['bords']:e=e+np.exp((r+3-np.hypot(u-a,v-b))/3.2)
        return 3.2*np.log(np.maximum(e,1e-9))+.7*np.sin(u*.31+v*.17)+.5*np.sin(v*.53-u*.21)
    r=rive(u,v);t=s_((r+1.5)/q['rive']);H1=np.where(H1>q['fond'],H1-(H1-q['fond'])*t,H1);eau=(H1<q['z'])&(r>-4);print(f"lac : {int(eau.sum())} m², {q['z']-H1[eau].min():.1f} m au plus profond, niveau {q['z']}")
    # nothing else may lie under that height in the box of the lake
    U,V=u[eau],v[eau];bo=[float(U.min()-2.5),float(V.min()-2.5),float(U.max()+2.5),float(V.max()+2.5)];autre=(H1<q['z'])&(r<=-4)&(u>bo[0])&(u<bo[2])&(v>bo[1])&(v<bo[3])
    if autre.any():mal.append(f'lac : {int(autre.sum())} m² plus bas que lui sans être à lui')
    h=lambda Z,x,y:(lambda i,j,a,b:(Z[i,j]*(1-b)+Z[i,j+1]*b)*(1-a)+(Z[i+1,j]*(1-b)+Z[i+1,j+1]*b)*a)(int(448-y),int(x+448),448-y-int(448-y),x+448-int(x+448))
    # under the quay of the ship the earth lay 0.6 to 2.5 m below the slab: the bots took the whole quay for a wall (iles.js feels at the height of the earth)
    quais=[]
    for p in PI:
        if not p.get('quai'):continue
        k,x,y,z=p['quai'];L=[v for v in I.get(k,[]) if math.hypot(v[0]-x,v[1]-y)<.3]
        if len(L)!=1:mal.append(f'{k} vers {x}, {y} absent');continue
        v=L[0];b=pied[k];qa=dict(x=v[0],y=v[1],tour=v[3]);dans=lambda x,y,m,qa=qa,b=b:(lambda uv:(uv[0]>b[0]+m)&(uv[0]<b[2]-m)&(uv[1]>b[1]+m)&(uv[1]<b[3]-m))(loc(qa,x,y))
        quais.append(dans);M_=dans(X,Y,1.6);H1=np.where(M_,np.maximum(H1,z),H1);print(f"{k} : {int(M_.sum())} m² de terre relevés à {z}");a=0
        for n in list(I):
            if n.startswith(('rocher','buisson','souche','bois_mort')):c=len(I[n]);I[n]=[w for w in I[n] if not dans(w[0],w[1],.6)];a+=c-len(I[n])
        print('  pierres et buissons cachés dans la dalle, ôtés :',a)
    # what stood there follows the ground, what is under the water goes
    ot=[];su=0
    for k in list(I):
        L=[]
        for w in I[k]:
            if max(abs(w[0]),abs(w[1]))<445:
                a,b=h(H,w[0],w[1]),h(H1,w[0],w[1])
                if abs(a-b)>.01 and (w[2]<2.95 and abs(w[2]-a)<.35 if any(d_(w[0],w[1],0) for d_ in quais) else abs(w[2]-a)<2.5):
                    if b<q['z']+.25 and rive(*loc(B,w[0],w[1]))>-3 and not any(f(w[0],w[1])<9 for _,f in plats):ot.append(k);continue
                    w[2]=round(w[2]+b-a,3);su+=1
            L.append(w)
        I[k]=L
    print('  lac : ôtés',ot,'| suivent le sol',su)
    z=np.clip(np.round((H1-b0)/(h0-b0)*65535),0,65535).astype('<u2');open(D+'h.n','wb').write(z.tobytes());os.replace(D+'h.n',D+'hauteur_2.bin')
    m=[(bo[0]+bo[2])/2,(bo[1]+bo[3])/2];g=math.radians(B['tour']);eb=F['barrage_malrive']['eau'][0]['bande']
    pl['lac']=dict(x=round(B['x']+m[0]*math.cos(g)-m[1]*math.sin(g),2),y=round(B['y']+m[0]*math.sin(g)+m[1]*math.cos(g),2),z=q['z'],tour=B['tour'],b=[round(bo[0]-m[0],2),round(bo[1]-m[1],2),round(bo[2]-m[0],2),round(bo[3]-m[1],2)],filet=[[round(w,3) for w in e] for e in eb],base=[B['x'],B['y'],B['z'],B['tour']])
    # ---------- the pieces, their names, the ends of the zone ----------
    for p in PI:I.setdefault(p['neuf'],[]).append([p['x'],p['y'],p['z'],p['tour'],1,0])
    pl['noms']+=[p['nom'] for p in PI if p.get('nom')];pl['fins']=[p['fin'] for p in PI]
    for k in [k for k in I if not I[k]]:del I[k]
    # ---------- pictures: what the ground is made of, the map ----------
    def image(n,f,q_):
        im=f(Image.open(D+n).convert('RGB'));im.save(D+n+'.n','WEBP',quality=q_,method=5);os.replace(D+n+'.n',D+n)
    def sol(im):
        a=np.asarray(im).astype(float)
        def met(R,c):
            nonlocal a;R=np.asarray(Image.fromarray((np.clip(R,0,1)*255).astype(np.uint8)).resize(im.size,Image.BICUBIC)).astype(float)[...,None]/255;a=a*(1-R)+np.array(c,float)*R
        met(s_((r+2.6)/2.6)*(H1<q['z']+1.1),(150,120,20))
        for p,f in plats:met(s_(1-f(X,Y)/1.6)*.85,(205,20,20))
        return Image.fromarray(a.round().clip(0,255).astype(np.uint8))
    image('sol_2.webp',sol,91)
    def carte(im):
        c=np.asarray(im).astype(float);k=im.size[0]/N;up=lambda R:np.asarray(Image.fromarray((np.clip(R,0,1)*255).astype(np.uint8)).resize(im.size,Image.BICUBIC)).astype(float)[...,None]/255
        p_=np.clip((q['z']-H1)/3.3,0,1)[...,None];W=np.asarray(Image.fromarray((np.array([96,196,190])*(1-p_)+np.array([26,112,132])*p_).astype(np.uint8)).resize(im.size,Image.BICUBIC)).astype(float)
        a=up(s_((r+3.4)/2.2)*(np.abs(H1-H)>.05)*(r>-3));c=c*(1-a*.8)+np.array([196,178,128])*a*.8;a=up(eau.astype(float));c=c*(1-a)+W*a
        im=Image.fromarray(c.round().clip(0,255).astype(np.uint8)).resize((3072,3072),Image.LANCZOS);d=ImageDraw.Draw(im);k*=3
        def poly(p,P,**o):
            g=math.radians(p['tour']);Q=[((p['x']+a*math.cos(g)-b*math.sin(g)+448.5)*k,(448.5-p['y']-a*math.sin(g)-b*math.cos(g))*k) for a,b in P];d.polygon(Q,**o);return Q
        rec=lambda a,b,c,e:[(a,b),(c,b),(c,e),(a,e)];TR=(40,34,30)
        for p in PI:
            n=p['neuf']
            if n.startswith('chantier'):
                w=F[n]['pied'];poly(p,rec(*w),fill=(186,160,120),outline=TR,width=4)
                if n=='chantier_3':
                    for a in(-11,-3,5):poly(p,rec(a,2.6,a+6.6,7.2),fill=(150,146,138),outline=TR,width=3)
                else:poly(p,rec(-6.9 if n[-1]=='2' else -3.9,-2.7,6.9 if n[-1]=='2' else 5.9,5.4),fill=(196,98,72),outline=TR,width=4)
            elif n=='navire_quai':
                poly(p,[(-7.2,-22),(-5,-29),(0,-33.6),(5,-29),(7.2,-22),(7.2,31),(5.6,33),(-5.6,33),(-7.2,31)],fill=(128,62,48),outline=TR,width=4);poly(p,rec(-4.8,-18,4.8,-5),fill=(96,102,104),outline=TR,width=3);poly(p,rec(-4.8,-2,4.8,10),fill=(96,102,104),outline=TR,width=3);poly(p,rec(-5.6,12.5,5.6,28),fill=(226,222,210),outline=TR,width=3)
                for b in(10.6,-16.9):poly(p,rec(-11.6,b-.8,-7,b+.8),fill=(226,196,96),outline=TR,width=2)
            elif n=='mat_radio':
                poly(dict(x=236.,y=334.,tour=0),rec(-3.4,-1.6,3.4,1.6),fill=(158,157,154))
                poly(p,rec(*F[n]['pied']),fill=(170,168,162),outline=TR,width=4);poly(p,rec(1.4,-6.5,7.2,-1.9),fill=(196,98,72),outline=TR,width=3);Q=poly(p,rec(-7,-1.6,-2,3.6),fill=(214,60,44),outline=(250,250,246),width=5);d.line([Q[0],Q[2]],fill=(250,250,246),width=4);d.line([Q[1],Q[3]],fill=(250,250,246),width=4)
            else:
                poly(p,rec(-46,-4.4,46,4.8),fill=(172,168,158),outline=TR,width=4);poly(p,rec(-46,-.4,46,.4),fill=(120,118,112))
                for a in(-7.4,12.8):poly(p,rec(a,4.8,a+6.4,11.2),fill=(196,98,72),outline=TR,width=4)
                poly(p,rec(1.2,-20,9.8,-4.4),fill=(148,190,194),outline=TR,width=3)
        return im.resize((1024,1024),Image.LANCZOS)
    if not mal:
        image('carte_2.webp',carte,88);ecrit(pl,'placements_2.json');ecrit(bu,'butin_2.json');ecrit(po,'portes_2.json')
    print('données :',len(PI),'lieux posés |',pl['lac'])
if A.get('data') and A.get('seulement')!='code':donnees(A['data'].rstrip('/')+'/')
print('RIEN À REPRENDRE' if not mal else 'À REPRENDRE :\n  '+'\n  '.join(mal));sys.exit(1 if mal else 0)
