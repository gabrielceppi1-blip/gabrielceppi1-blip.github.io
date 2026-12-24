"""mh.py: bodies on the MakeHuman / MPFB topology (CC0). metres, x = left of the person, y up, z forward"""
import numpy as np,gzip,json,os,glob
C='/tmp/claude-0/s/676820219990/scratchpad/v25/corps/'; D=C+'dl/mpfb/data/'; A=C+'dl/mhassets/'
def obj(f):
    V=[];T=[];F=[];FT=[];G=[];g=''
    for l in open(f,encoding='utf8',errors='ignore'):
        s=l.split()
        if not s: continue
        if s[0]=='v': V.append([float(x) for x in s[1:4]])
        elif s[0]=='vt': T.append([float(x) for x in s[1:3]])
        elif s[0]=='g': g=s[1] if len(s)>1 else ''
        elif s[0]=='f':
            q=[x.split('/') for x in s[1:]]; F.append([int(x[0])-1 for x in q]); FT.append([int(x[1])-1 if len(x)>1 and x[1] else 0 for x in q]); G.append(g)
    return np.array(V),np.array(T),F,FT,np.array(G)
BV,BT,BF,BFT,BG=obj(D+'3dobjs/base.obj')
CUBE={}
for g in set(BG):
    if g.startswith('joint'): CUBE[g]=np.unique(np.concatenate([BF[i] for i in np.where(BG==g)[0]]))
BODY=[i for i in range(len(BF)) if BG[i]=='body']; NB=1+max(max(BF[i]) for i in BODY)
_c={}
def tgt(p):
    if p not in _c:
        f=D+'targets/'+p+'.target.gz'
        if not os.path.exists(f): print('absent',p); _c[p]=None
        else:
            I=[];X=[]
            for l in gzip.open(f,'rt'):
                s=l.split()
                if len(s)==4 and s[0][0]!='#': I.append(int(s[0]));X.append([float(x) for x in s[1:]])
            _c[p]=(np.array(I,int),np.array(X).reshape(-1,3))
    return _c[p]
def add(V,p,w):
    if abs(w)<1e-4: return
    t=tgt(p)
    if t is not None: V[t[0]]+=w*t[1]
def two(x,a,b,c):  # 0..1 -> three steps
    return {a:max(0,1-2*x),b:1-abs(2*x-1),c:max(0,2*x-1)}
def forme(sexe,age=.55,muscle=.8,poids=.5,prop=.8,haut=.5,cup=.5,ferme=.6,race={'caucasian':1},detail={}):
    V=BV.copy(); ages={'young':max(0,2-2*age),'old':max(0,2*age-1)} if age>=.5 else {'young':1}
    M=two(muscle,'minmuscle','averagemuscle','maxmuscle'); W=two(poids,'minweight','averageweight','maxweight'); H=two(haut,'minheight','','maxheight'); P=two(prop,'uncommonproportions','','idealproportions')
    for a,wa in ages.items():
        if wa<=0: continue
        for r,wr in race.items(): add(V,f'macrodetails/{r}-{sexe}-{a}',wa*wr)
        for m,wm in M.items():
            for w,ww in W.items():
                k=wa*wm*ww
                if k<=0: continue
                add(V,f'macrodetails/universal-{sexe}-{a}-{m}-{w}',k)
                for h,wh in H.items():
                    if h and wh: add(V,f'macrodetails/height/{sexe}-{a}-{m}-{w}-{h}',k*wh)
                for h,wh in P.items():
                    if h and wh: add(V,f'macrodetails/proportions/{sexe}-{a}-{m}-{w}-{h}',k*wh)
                if sexe=='female':
                    for c,wc in two(cup,'mincup','averagecup','maxcup').items():
                        for f,wf in two(ferme,'minfirmness','averagefirmness','maxfirmness').items():
                            if wc*wf and not(c=='averagecup' and f=='averagefirmness'): add(V,f'breast/{sexe}-{a}-{m}-{w}-{c}-{f}',k*wc*wf)
    for p,w in detail.items():
        if '/l-' in p: add(V,p,w); add(V,p.replace('/l-','/r-'),w)
        else: add(V,p,w)
    return V
RIG=json.load(open(D+'rigs/standard/rig.game_engine.json')); RIG=RIG.get('bones',RIG)
OS=[b for b in RIG if b!='Root']; _o=[]
def _p(b):
    if b in _o or b=='Root' or not b: return
    _p(RIG[b]['parent']); _o.append(b)
for b in OS: _p(b)
OS=_o; PAR={b:(RIG[b]['parent'] if RIG[b]['parent'] in OS else None) for b in OS}
WJ=json.load(open(D+'rigs/standard/weights.game_engine.json'))['weights']
W0=np.zeros((len(BV),len(OS)))
for i,b in enumerate(OS):
    for v,w in WJ.get(b,[]): W0[int(v),i]=w
W0[W0.sum(1)==0,0]=1; W0/=W0.sum(1,keepdims=True)
def joints(V):
    J={b:V[CUBE[RIG[b]['head']['cube_name']]].mean(0) for b in OS}
    for b in OS:
        t=RIG[b]['tail']
        if t['strategy']=='CUBE': J[b+'>']=V[CUBE[t['cube_name']]].mean(0)
    return J
def echelle(V,h):
    b=V[:NB]; s=h/(b[:,1].max()-b[:,1].min()); V=V*s; V[:,1]-=V[:NB,1].min(); m=V[:NB,0].min()+V[:NB,0].max(); V[:,0]-=m/2; return V
def mhclo(f):
    d=os.path.dirname(f); R=[];S={};mode='';dele=[];o=None
    for l in open(f,encoding='utf8',errors='ignore'):
        s=l.split()
        if not s or s[0]=='#': continue
        if s[0] in('x_scale','y_scale','z_scale'): S[s[0][0]]=(int(s[1]),int(s[2]),float(s[3]))
        elif s[0]=='obj_file': o=s[1]
        elif s[0]=='verts': mode='v'
        elif s[0]=='delete_verts': mode='d'
        elif mode=='v' and (s[0].isdigit()):
            R.append([int(s[0])]*3+[1,0,0,0,0,0] if len(s)==1 else [int(x) for x in s[:3]]+[float(x) for x in s[3:9]])
        elif mode=='d':
            k=0
            while k<len(s):
                if k+2<len(s) and s[k+1]=='-': dele+=range(int(s[k]),int(s[k+2])+1);k+=3
                elif s[k].isdigit(): dele.append(int(s[k]));k+=1
                else: k+=1
    P,T,F,FT,G=obj(d+'/'+o); R=np.array(R); return dict(I=R[:,:3].astype(int),B=R[:,3:6],O=R[:,6:9],S=S,F=F,FT=FT,T=T,G=G,dele=np.array(dele,int))
def pose_mhclo(c,V,W):
    k=np.array([abs(V[c['S'][a][0],i]-V[c['S'][a][1],i])/c['S'][a][2] if a in c['S'] else 1. for i,a in enumerate('xyz')])
    P=(V[c['I']]*c['B'][:,:,None]).sum(1)+c['O']*k; w=(W[c['I']]*np.clip(c['B'],0,None)[:,:,None]).sum(1); w/=np.maximum(w.sum(1,keepdims=True),1e-9); return P,w
