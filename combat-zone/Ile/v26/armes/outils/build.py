import sys,os,pickle,json,struct,io;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from armurier import *
import armurier as AM
from dix import U
S='/tmp/claude-0/s/676820219990/scratchpad/v26/armes';os.makedirs(S+'/data',exist_ok=True)
R_=lambda a,b:list(range(a,b+1))
# fwd/up in the axes of the source file; L: true length; trig: island(s), or ('s',fraction) / ('y',value)
C=dict(
 ks=dict(a='ks7',f=(0,1,0),L=.665,trig=[16],barrel=[7,8],drop=[18],pump=[6,10,17],budget=14600),
 sp=dict(a='spas',f=(0,1,0),L=1.04,trig=[19],barrel=[13],drop=[11,24,25,26],stock=[3,6,9,10],budget=18000),
 sg=dict(a='saiga',f=(1,0,0),L=1.00,trig=('s',.40),barrel=[2],dropm=['lamp','skope','kronshteyn'],mag=[66],stockm=['butt'],budget=20000),
 fs=dict(a='fn57',f=(0,1,0),L=.208,trig=[24],barrel=[0],slide=[22,13,14,20,23],mag=[18]+R_(1,12),budget=15000),
 us=dict(a='usp45',f='tilt',L=.196,trig=[8],barrel=[0],slide=[13,12,14,10,11],mag=[2,3],budget=9000),
 mq=dict(a='m14',f=(0,-1,0),L=1.118,trig=[28],barrel=[17],mag=[1],budget=13600),
 vs=dict(a='vss',f=(-1,0,0),L=.894,trig=('s',.595),barrel=[0],mag=[10],optic=[2,4,6,9,3],stock=('after',.66,.75),budget=21000),
 mg=dict(a='mg42',penche=9.75,f=(0,-1,0),L=1.22,trig=('y',.625,.06),barrel=[49],drop=[50]+R_(14,38),droplow=.02,mag=R_(0,13)+R_(39,48),bolt=[74],budget=23000),
 to=dict(a='tommy',f=(0,1,0),L=.86,trig=[23],barrel=[11],mag=[0,1,15],bolt=[13],stock=[12],budget=12148),
 ak=dict(a='aks',f=(0,-1,0),L=.52,trig=('s',.80),barrel=[46],mag=[85,86],bolt=[89,1,3],budget=23000))
def textures(uid):
    b=open(f'{S}/dl/{uid}/m.glb','rb').read();n=struct.unpack('<I',b[12:16])[0];J=json.loads(b[20:20+n]);B=b[28+n:];o=f'{S}/dl/{uid}/t';os.makedirs(o,exist_ok=True)
    def img(t):
        if t is None:return None
        T=J['textures'][t['index']];i=J['images'][T.get('source',T.get('extensions',{}).get('EXT_texture_webp',{}).get('source'))];v=J['bufferViews'][i['bufferView']];a=v.get('byteOffset',0);return Image.open(io.BytesIO(B[a:a+v['byteLength']])).convert('RGB')
    out={}
    for m in J['materials']:
        p=m.get('pbrMetallicRoughness',{});g=m.get('extensions',{}).get('KHR_materials_pbrSpecularGlossiness',{})
        col=img(p.get('baseColorTexture') or g.get('diffuseTexture'))
        if col is None:
            f=p.get('baseColorFactor') or g.get('diffuseFactor') or [.2,.2,.2,1];col=Image.new('RGB',(16,16),tuple(int(255*v**(1/2.2)) for v in f[:3]))
        nor=img(m.get('normalTexture'));arm=img(p.get('metallicRoughnessTexture'))
        if arm is None:arm=Image.new('RGB',(16,16),(255,int(255*p.get('roughnessFactor',.5)),int(255*p.get('metallicFactor',.5))))
        out[m.get('name','?')]=(col,nor,arm)
    return out
GAIN=dict(vs=1.1,ks=1.15,sg=1.1,ak=1.05)
def atlas(k,T,L,keep):
    """One picture for all the materials of a weapon: fewer drawings. Returns the pieces with their new places in it."""
    used={}
    for i in keep:used[L[i][3]]=used.get(L[i][3],0)+float(np.linalg.norm(np.cross(L[i][0][1::3]-L[i][0][0::3],L[i][0][2::3]-L[i][0][0::3]),axis=1).sum())
    if len(used)<=3:return L,T,used
    order=sorted(used,key=lambda m:-used[m]);sizes=[1024]*(2 if len(order)<=22 else 1)+[512]*4;sizes+=[256]*(len(order)-len(sizes));cells=[];free=[(0,0,2048)]
    for s in sizes[:len(order)]:
        j=min((i for i,f in enumerate(free) if f[2]>=s),key=lambda i:(free[i][2],free[i][1],free[i][0]));x,y,z=free.pop(j)
        while z>s:z//=2;free+=[(x+z,y,z),(x,y+z,z),(x+z,y+z,z)]
        cells.append((x,y,s))
    pics=[Image.new('RGB',(2048,2048),(60,60,60)),Image.new('RGB',(2048,2048),(128,128,255)),Image.new('RGB',(2048,2048),(255,128,128))]
    for m,(x,y,s) in zip(order,cells):
        for q,(pic,im) in enumerate(zip(pics,T.get(m) or list(T.values())[0])):
            if im is not None:pic.paste(im.resize((s,s),Image.LANCZOS),(x,y))
    at=dict(zip(order,cells));out=list(L)
    for i in keep:
        P,N,Uv,m=L[i];x,y,s=at[m];u=Uv.reshape(-1,3,2);u=u-np.floor(u.min(1,keepdims=True)+1e-4);u=np.clip(u,.002,.998).reshape(-1,2)
        out[i]=(P,N,np.stack([(x+u[:,0]*s)/2048,1-(y+(1-u[:,1])*s)/2048],1).astype(np.float32),'tout')
    return out,{'tout':tuple(pics)},{'tout':1}
DATA={}
# writings and marks of real makers: boxes (x0,y0,x1,y1) of the finished picture, filled with what is around them. c: colour (and wear), n: relief
MOTS={'ks7 material':dict(c=[(.340,.548,.388,.630)],n=[(.230,.440,.262,.497),(.230,.522,.262,.640),(.628,.345,.660,.458),(.628,.485,.660,.538),(.150,.598,.178,.640),(.424,.626,.452,.660),(.815,.424,.845,.456),(.536,.784,.562,.816)]),
 'saiga':dict(c=[(.030,.236,.114,.284)],n=[(.030,.236,.114,.284)]),
 'usp45 Material_33':dict(c=[(.190,.912,.312,.948),(.930,.274,.962,.294),(.030,.594,.078,.616)],n=[(.190,.912,.312,.948),(.046,.940,.136,.972),(.585,.348,.635,.388)]),
 'fn57':dict(c=[(.226,.070,.274,.116),(.342,.080,.390,.128),(.690,.190,.822,.224),(.690,.326,.824,.358),(.424,.316,.458,.380),(.100,.712,.134,.734),(.360,.533,.388,.560),(.419,.538,.447,.566)],n=[(.226,.070,.274,.116),(.342,.080,.390,.128),(.690,.190,.822,.224),(.690,.326,.824,.358),(.424,.316,.458,.380),(.100,.712,.134,.734),(.360,.533,.388,.560),(.419,.538,.447,.566)])}
def efface(i,B,q):
    a=np.asarray(i).astype(np.float32).copy();h,w=a.shape[:2]
    for x0,y0,x1,y1 in B:
        x0,x1,y0,y1=int(x0*w),int(x1*w),int(y0*h),int(y1*h);g=max(2,w//170);R=np.concatenate([a[max(0,y0-g):y0,x0:x1].reshape(-1,3),a[y1:y1+g,x0:x1].reshape(-1,3),a[y0:y1,max(0,x0-g):x0].reshape(-1,3),a[y0:y1,x1:x1+g].reshape(-1,3)]);a[y0:y1,x0:x1]=np.percentile(R,q,axis=0)+np.random.default_rng(3).normal(0,1.2,(y1-y0,x1-x0,1))
    return Image.fromarray(np.clip(a,0,255).astype(np.uint8))
def tons(k,m,c):
    """The pictures that were too bright or of a wrong hue: steel darker, varnished wood browner."""
    a=np.asarray(c).astype(np.float32)/255;mx,mn=a.max(2,keepdims=True),a.min(2,keepdims=True);s=(mx-mn)/np.maximum(mx,.02);chaud=np.clip((s-.16)/.14,0,1)*(a[...,:1]>=a[...,2:3])
    if k=='vs':g=a.mean(2,keepdims=True);acier=(g**1.35*.62+.035)*np.array([1.,.985,.96]);a=acier*(1-chaud)+a*chaud
    if k=='sg':g=a.mean(2,keepdims=True);a=a*.15+g*np.array([1.,.99,.96])*.85
    if k=='sg':h,w=a.shape[:2];q=a[h//2:h*3//4,:w//4];a[h//2:h*3//4,:w//4]=np.where(q>.30,.30+(q-.30)*.12,q)
    if k=='mq':bleu=np.clip((a[...,2:3]-a[...,:1])*8,0,1);a=a*(1-bleu)+.40*bleu
    if k in('mq','mg','to','vs'):  # walnut, not mahogany
        g=a.mean(2,keepdims=True)**(1.25 if k=='vs' else 1.);a=a*(1-chaud)+np.clip((g*np.array([1.30,.97,.62])*.85+a*.15)*dict(vs=.72,to=1.75,mg=1.55,mq=1.25)[k],0,.62)*chaud
    if k=='to':a=a*chaud+(.13+a*.80)*(1-chaud)  # the back of the drum looked like a hole
    if k=='fs':a=np.where(a>.30,.30+(a-.30)*.10,a)
    if k=='ak' and m=='Krinkov':g=a.mean(2,keepdims=True);a=a*(1-chaud)+np.clip(g*np.array([3.6,1.95,1.35]),0,.5)*chaud
    if m=='Null_001':a=a*0+.17
    return Image.fromarray(np.clip(a*255,0,255).astype(np.uint8))
def usure(k,m,c,arm):
    """Wood is not metal, whatever the file says; the pale plates of the pistol neither."""
    if k not in('mq','mg','to','vs','fs') and (k,m)!=('ak','Krinkov') or arm.size[0]<64:return arm
    r=np.asarray(arm).astype(np.float32).copy();a=np.asarray(c.resize(arm.size,Image.LANCZOS)).astype(np.float32)/255;mx,mn=a.max(2),a.min(2);w=np.clip(((mx-mn)/np.maximum(mx,.02)-.16)/.14,0,1)*(a[...,0]>=a[...,2]) if k!='fs' else np.clip((mx-.30)*12,0,1)
    r[...,2]*=(1-w)*(.72 if k=='to' else 1);r[...,1]=r[...,1]*(1-w)+np.clip(r[...,1],105,190)*w;return Image.fromarray(np.clip(r,0,255).astype(np.uint8))
def mat(k,uid,T,m,used):
    name=(f'Arme {C[k]["a"]}' if m=='tout' else f'Arme {C[k]["a"]} {m}').replace('.','_').replace('#','')
    if name in MATS:return name
    col,nor,arm=T.get(m) or list(T.values())[0];arm=usure(k,m,col,arm);col=tons(k,m,col);W_=MOTS.get(name[5:])
    if W_:col=efface(col,W_['c'],55 if k=='ks' else 38);nor=efface(nor,W_['n'],50) if nor is not None else None;arm=efface(arm,W_['c'],50) if arm.size[0]>64 else arm
    size=2048 if m=='tout' else 1024 if used>2500 else 512 if used>500 else 256
    f=f'plus_armes_v26_{name.replace(" ","")}'
    def save(i,s,suf,q):
        s=min(s,i.size[0]) ;i=i.resize((s,s),Image.LANCZOS);i.save(f'{S}/data/{f}_{suf}.webp','WEBP',quality=q);return f'{f}_{suf}.webp'
    c=Image.fromarray(np.clip(np.asarray(col).astype(np.float32)*GAIN.get(k,1.),0,255).astype(np.uint8))
    e=dict(couleur=save(c,size,'col',84),rugosite=.5,metal=1.,verre=False)
    if nor is not None:e['relief']=save(nor,size//2 if size>256 else size,'nor',86)
    # « _arm_ »: the game reads the metal of the picture only under that name
    e['rugosite_metal']=save(arm,size//2,'arm_',82);MATS[name]=e;return name
def dense(parts,n=60000):
    T=np.concatenate([p[0] for p in parts]).reshape(-1,3,3);a=np.linalg.norm(np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]),axis=1);r=np.random.default_rng(1);i=r.choice(len(T),n,p=a/a.sum());u=r.random((n,2));u[u.sum(1)>1]=1-u[u.sum(1)>1];t=T[i];return np.concatenate([t[:,0]+(t[:,1]-t[:,0])*u[:,:1]+(t[:,2]-t[:,0])*u[:,1:],T.reshape(-1,3)])
for k,c in C.items():
    uid=U[k];L=pickle.load(open(f'{AM.OUT}/{k}.pkl','rb'));T=textures(uid);a=c['a']
    allP=np.concatenate([x[0] for x in L])
    if c['f']=='tilt':
        P=L[c['barrel'][0]][0];w,v=np.linalg.eigh(np.cov((P-P.mean(0)).T));f=v[:,2];f=f if f[0]<0 else -f;up=np.array([0,0,1.]);up-=f*(up@f);up/=np.linalg.norm(up)
    else:f=np.array(c['f'],float);up=np.array([0,0,1.])
    if k=='us':  # the file shows it rolled aside: the grip goes straight down again
        ct=P.mean(0);Q=dense(L);Q=Q[~np.isnan(Q).any(1)]-ct;Q-=np.outer(Q@f,f);h=Q@up;b=Q[h<h.min()*.55].mean(0);n=-b/np.linalg.norm(b);print('roulis',round(float(np.degrees(np.arccos(np.clip(n@up,-1,1)))),2));up=n-f*(n@f);up/=np.linalg.norm(up)
    if 'penche' in c:  # the file shows it leaning on its legs: the barrel is laid flat again
        w=math.radians(c['penche']);f,up=f*math.cos(w)+up*math.sin(w),up*math.cos(w)-f*math.sin(w)
    r=np.cross(f,up);M=np.stack([r,f,up])
    if k=='mq':L=[(P,N,Uv*np.array([2,1],np.float32) if m=='material' else Uv,m) for P,N,Uv,m in L]  # KHR_texture_transform of the file
    drop=set(c.get('drop',[]))|{i for i,x in enumerate(L) if x[3] in c.get('dropm',[])}
    if 'droplow' in c:
        zl=allP[:,2].min();drop|={i for i,x in enumerate(L) if x[0][:,2].max()<zl+c['droplow']}
    keep=[i for i in range(len(L)) if i not in drop]
    if k=='mg':  # what is left of the legs under the muzzle, then the true end of the barrel
        Q={i:L[i][0]@M.T for i in keep};av=max(q[:,1].max() for q in Q.values());ce=np.concatenate([q[q[:,1]>av-.03] for q in Q.values()]);zc=(ce[:,2].min()+ce[:,2].max())/2;fork=[i for i in keep if Q[i][:,1].min()>av-.40 and Q[i][:,2].min()<zc-.052];print('pattes',fork,'axe',zc);keep=[i for i in keep if i not in fork];c['barrel']=[i for i in keep if Q[i][:,1].max()>av-.03]
    A=np.concatenate([L[i][0] for i in keep])@M.T;sc=c['L']/np.ptp(A[:,1])
    if k in('mg','sg'):  # the belt and the parts taken off do not count in the length
        A2=np.concatenate([L[i][0] for i in keep if i not in c.get('mag',[])])@M.T;sc=c['L']/np.ptp(A2[:,1])
    B=np.concatenate([L[i][0] for i in c['barrel']])@M.T;front=B[B[:,1]>B[:,1].max()-.04/sc]
    ax=(front.min(0)+front.max(0))/2
    if k=='mg':ax[0]=(front[:,0].min()+front[:,0].max())/2
    t=c['trig']
    if t[0]=='s':ty=A[:,1].min()+t[1]*np.ptp(A[:,1]) if k not in('vs',) else None
    if t[0]=='s' and k in('vs','ak'):ty=A[:,1].max()-t[1]*np.ptp(A[:,1])  # picture fraction counted from the muzzle
    elif t[0]=='y':ty=(np.array([0,t[1],t[2]])@M.T)[1]
    elif t[0]!='s':Q=np.concatenate([L[i][0] for i in t])@M.T;ty=(Q[:,1].min()+Q[:,1].max())/2
    off=np.array([ax[0],ty,ax[2]])
    def pl(ids):
        o=[]
        for i in ids:
            P,N,Uv,m=L[i];o.append((((P@M.T)-off)*sc,N@M.T,Uv,m))
        return o
    body=set(keep);groups={}
    st=c.get('stock');
    if isinstance(st,tuple):
        st=[i for i in keep if (lambda Q:(Q[:,1].max()<off[1]-.0 and True))((L[i][0]@M.T))and False]
        y0,y1=A[:,1].min(),A[:,1].max()
        for i in keep:
            Q=L[i][0]@M.T;s=(y1-Q[:,1].max())/(y1-y0)
            if s>c['stock'][1]:st.append(i)
    if 'stockm' in c:st=[i for i,x in enumerate(L) if x[3] in c['stockm']]
    mag=list(c.get('mag',[]))
    if k=='sg':
        Q=L[66][0];lo,hi=Q.min(0),Q.max(0);mag+=[i for i in keep if i!=66 and (L[i][0].min(0)>=lo-1).all() and (L[i][0].max(0)<=hi+1).all()]
    for g,ids in(('mag',mag),('slide',c.get('slide')),('bolt',c.get('bolt')),('pump',c.get('pump')),('stock',st),('optic',c.get('optic'))):
        if ids:groups[g]=[i for i in ids if i in body];body-=set(groups[g])
    bx={i:(lambda Q:(Q.min(0),Q.max(0)))(((L[i][0]@M.T)-off)*sc) for i in keep};mi={i:(b[0]+b[1])/2 for i,b in bx.items()}
    if k=='vs':  # every bit of the scope goes with the scope (its eyepiece, its screws)
        perdu=[i for i in body if abs(mi[i]-np.array([-.0222,.0996,.0091])).max()<.003 and len(L[i][0])//3<200];body-=set(perdu);keep=[i for i in keep if i not in perdu];print('ôté',perdu);plus_=[i for i in list(body)+groups['stock'] if mi[i][2]>.052 and mi[i][1]<.25];groups['optic']+=plus_;body-=set(plus_);groups['stock']=[i for i in groups['stock'] if i not in plus_];print('lunette',[(i,len(L[i][0])//3,mi[i].round(3).tolist()) for i in plus_])
    if k=='ak':
        plus_=[i for i in body if mi[i][2]<-.12 and mi[i][1]>.08];groups['mag']+=plus_;body-=set(plus_);print('chargeur',plus_)
    if k=='mg':  # the hanging part of the belt touches the round before it
        for i in range(3,14):P,N,Uv,m=L[i];L[i]=(P+(np.array([.0080,0,.0072])/sc)@M,N,Uv,m)
    if k=='mg' and 0:print('bande',[(i,len(L[i][0])//3,(bx[i][0]*1000).round().tolist(),(bx[i][1]*1000).round().tolist()) for i in groups['mag']])
    L,T,_=atlas(k,T,L,keep)
    used={}
    for i in keep:used[L[i][3]]=used.get(L[i][3],0)+len(L[i][0])//3
    names={m:mat(k,uid,T,m,n) for m,n in used.items()}
    tot=sum(used.values());ratio=min(1,c['budget']/tot)
    SUF=dict(mag='_chargeur',slide='_culasse',bolt='_culasse',pump='_garde',stock='_crosse',optic='_lunette')
    ob={'body':pl(sorted(body))};ob.update({g:pl(v) for g,v in groups.items()})
    for g,parts in ob.items():
        n=sum(len(p[0])//3 for p in parts)
        objet(a+SUF.get(g,''),parts,names,max(60,int(n*ratio)),1300 if g=='body' else 900 if k=='mg' and g=='mag' else 200)
    if k=='mg':  # the round box of the belt, under the feed
        Q=dense(ob['mag']);zz=Q[:,2].min();xx=np.median(Q[Q[:,2]<zz+.03][:,0]);yy=(Q[:,1].min()+Q[:,1].max())/2
        col=Image.new('RGB',(64,64),(78,82,62));col.save(f'{S}/data/plus_armes_v26_mg42tambour_col.webp');MATS['Arme mg42 tambour']=dict(couleur='plus_armes_v26_mg42tambour_col.webp',rugosite=.55,metal=.6,verre=False)
        P,N,Uu,m=tour([(-.050,.001),(-.050,.018),(-.053,.021),(-.053,.030),(-.049,.033),(-.049,.054),(-.046,.060),(-.040,.064),(-.032,.064),(-.030,.0605),(-.012,.0605),(-.010,.0625),(.010,.0625),(.012,.0605),(.030,.0605),(.032,.064),(.040,.064),(.046,.060),(.049,.054),(.049,.033),(.053,.030),(.053,.021),(.050,.018),(.050,.001)],('Arme mg42 tambour',(.5,.5)),y0=yy,z0=min(zz-.012,-.085),k=28);P=(P+np.array([xx,0,0],np.float32)).reshape(-1,3,3)[:,::-1].reshape(-1,3);N=N.reshape(-1,3,3)[:,::-1].reshape(-1,3);Uu=Uu.reshape(-1,3,2)[:,::-1].reshape(-1,2)
        for lay in('near','far'):ASSETS[a+'_chargeur'][lay].append((m,P,N,Uu))
    if k=='vs':  # two true lenses in the scope: the file has only a painted plate
        Q=np.concatenate([p[0] for p in ob['optic']]).reshape(-1,3,3);cz=.0744;v=[];MATS['Arme vss verre']=dict(teinte=[.016,.020,.023],rugosite=.07,metal=.6,verre=True)
        for A_ in Q:
            x,z=A_[:,0],A_[:,2]-cz;d=(z[1]-z[2])*(x[0]-x[2])+(x[2]-x[1])*(z[0]-z[2])
            if abs(d)<1e-12:continue
            l=((z[1]-z[2])*-x[2]+(x[2]-x[1])*-z[2])/d;m_=((z[2]-z[0])*-x[2]+(x[0]-x[2])*-z[2])/d
            if min(l,m_,1-l-m_)>=0:v.append(l*A_[0,1]+m_*A_[1,1]+(1-l-m_)*A_[2,1])
        print('lentilles',sorted(round(x,4) for x in v))
        for y,s_,cz in((-.1592,-1,.0690),(max(v)+.0012,1,.0744)):
            pr=[(y,.0002),(y,.0165)] if s_<0 else [(y,.0135),(y,.0002)];P,N,Uu,m=tour(pr,('Arme vss verre',(.5,.5)),z0=cz,k=24);P=P.reshape(-1,3,3)[:,::-1].reshape(-1,3);N=N.reshape(-1,3,3)[:,::-1].reshape(-1,3);ASSETS[a+'_lunette']['near'].append((m,P,N,Uu))
    # measures on the whole weapon
    whole=[p for g,v in ob.items() if g!='optic' for p in v];Q=dense(whole);solid=dense([p for g,v in ob.items() if g not in('mag','optic') for p in v])
    def sec(y,e=.012,q=solid):
        s=q[(abs(q[:,1]-y)<e)&(abs(q[:,0])<.06)];return (float(s[:,2].min()),float(s[:,2].max()),float(np.abs(s[:,0]).max())) if len(s) else (0,0,.02)
    D=dict(groups=list(groups),muzzle=float(Q[:,1].max()),rear=float(Q[:,1].min()),tris=sum(len(x[1])//3 for g in ob for x in ASSETS[a+SUF.get(g,'')]['near']))
    grip={}
    for gz in(-.045,-.06,-.075,-.09,-.105):
        s=solid[(abs(solid[:,2]-gz)<.006)&(solid[:,1]>-.14)&(solid[:,1]<-.005)&(abs(solid[:,0])<.05)]
        grip[int(-gz*1000)]=[round(float(v),3) for v in(np.percentile(s[:,1],2),np.percentile(s[:,1],98))] if len(s)>30 else None
    D['grip']=grip
    D['sec']={f'{y:.2f}':[round(v,3) for v in sec(y)] for y in[-.04,0,.04,.08,.12,.16,.2,.24,.28,.32,.36,.40] if y<D['muzzle']}
    if 'mag' in ob:
        Q2=dense(ob['mag'],8000);D['mag']=[round(float(v),3) for v in(np.percentile(Q2[:,1],3),np.percentile(Q2[:,1],97),Q2[:,2].min(),Q2[:,2].max())]
    if 'pump' in ob:Q2=dense(ob['pump'],8000);D['pump']=[round(float(v),3) for v in(Q2[:,1].min(),Q2[:,1].max(),Q2[:,2].min(),Q2[:,2].max(),np.abs(Q2[:,0]).max())]
    if 'bolt' in ob:Q2=np.concatenate([p[0] for p in ob['bolt']]);D['bolt']=[[round(float(v),3) for v in Q2.min(0)],[round(float(v),3) for v in Q2.max(0)]]
    if 'optic' in ob:Q2=np.concatenate([p[0] for p in ob['optic']]);D['optic']=[[round(float(v),3) for v in Q2.min(0)],[round(float(v),3) for v in Q2.max(0)]]
    D['top']=round(float(solid[(solid[:,1]>-.06)&(abs(solid[:,0])<.03)][:,2].max()),4)
    s=solid[(solid[:,1]>D['muzzle']-.09)&(abs(solid[:,0])<.02)];D['front']=[round(float(s[:,2].max()),4),round(float(s[s[:,2].argmax()][1]),3)]
    if 'optic' in ob:
        q=dense(ob['optic']);D['oz']=[[y,round(float(q[abs(q[:,1]-y)<.008][:,2].max()),3),round(float(q[abs(q[:,1]-y)<.008][:,2].min()),3)] for y in(-.06,0,.05,.1,.15) if (abs(q[:,1]-y)<.008).any()]
    DATA[a]=D;print(a,json.dumps(D,separators=(',',':')),flush=True)
    AM.D_done=True
for n,A_ in ASSETS.items():pass
AM.OUT=S+'/data';AM.ecrit('plus_armes_v26')
json.dump(DATA,open(S+'/log/mesures.json','w'))
