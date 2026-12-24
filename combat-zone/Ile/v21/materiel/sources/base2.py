# Tools of the sound of the second great ending: figures of the film, reading, laying, our own drums, brass, held notes, echo of the valley.
import subprocess,numpy as np,re,json,os
S='/tmp/claude-0/s/676820219990/scratchpad';MAT=S+'/v21/materiel/';D=MAT+'sons/dl/';J=[S+'/plusfin/',MAT+'pret/',S+'/v15/donnees/petit/'];SR=44100;G=np.random.default_rng(21);C={}
A=S+'/v21/fin2/neuf/finale2_plans.js'
PL=[['silence',3],['encercle',5],['phares',3.5],['percee',4.5],['debout',6.5],['chars',3.5],['armee',7.5],['essaim',6],['cordes',2.5],['ciel',2.5],['colosse',6.5],['feu',5.5],['rapaces',8],['calme',4],['base',2.5],['geant',5],['rampe',2.5],['marche',3],['main',5.5],['depart',4],['retour',6],['poursuite',9],['prise',6],['ordre',5],['bombe',4],['eclair',2],['champignon',7.5],['onde',6],['escorte',5],['fin',6.5]]
DIT={'encercle':[('g2_1',2.6)],'phares':[('g2_2',1.3)],'debout':[('g2_5',.5)],'essaim':[('g2_7',.5)],'feu':[('g2_13',.1)],'rapaces':[('g2_15',.1)],'rampe':[('g2_18',.3)],'main':[('g2_21',2.6)],'depart':[('g2_22',.2)],'retour':[('g2_26',1.6)],'poursuite':[('g2_27',.3)],'prise':[('g2_29',2.6)],'ordre':[('g2_30',1.2)],'bombe':[('g2_31',.8)],'onde':[('g2_32',.3)],'escorte':[('g2_33',.8)]}
# The true figures as soon as they are those of the film with its last act.
if os.path.exists(A) and 'champignon' in open(A).read():
    src=open(A).read();PL=[(a,float(b)) for a,b in re.findall(r"\['(\w+)',([\d.]+)\]",src.split('PLANS=')[1].split(';')[0])];DIT={}
    for n,L in re.findall(r"(\w+):\[((?:\['g2_\w+',[\d.]+\],?)+)\]",src.split('export const DIT=')[1].split('};')[0]):DIT[n]=[(a,float(b)) for a,b in re.findall(r"\['(g2_\w+)',([\d.]+)\]",L)]
    print('figures of A')
DUR=dict(PL);DEB={};_t=0.
for _n,_d in PL:DEB[_n]=_t;_t+=_d
TOT=_t
def lit(n):
    if n in C:return C[n]
    f=D+n+'.mp3' if n.isdigit() else next(p+n+'.mp3' for p in J if os.path.exists(p+n+'.mp3'));C[n]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy();return C[n]
def filtre(a,bas=None,haut=None,o=4):
    n=len(a);X=np.fft.rfft(a,axis=0);f=np.fft.rfftfreq(n,1/SR);k=np.ones_like(f)
    if bas:k*=1/(1+(f/bas)**o)**.5
    if haut:k*=(f/haut)**(o/2)/(1+(f/haut)**o)**.5
    return np.fft.irfft(X*k[:,None],n,axis=0).astype(np.float32)
def vite(a,r):x=np.arange(0,len(a)-1,r);i=x.astype(int);k=(x-i)[:,None];return a[i]*(1-k)+a[i+1]*k
def etire(a,tempo,ton=0):
    if abs(tempo-1)<.002 and not ton:return a
    p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(SR),'-ac','2','-i','-','-af',f'rubberband=tempo={tempo:.5f}:pitch={2**(ton/12):.6f}:transients=crisp:pitchq=quality','-f','f32le','-'],input=np.asarray(a,np.float32).tobytes(),capture_output=True,check=True);return np.frombuffer(p.stdout,np.float32).reshape(-1,2).copy()
def pan2(a,p):p=np.linspace(*(p if isinstance(p,(list,tuple)) else (p,p)),len(a));return a*np.stack([np.sqrt((1-p)/2),np.sqrt((1+p)/2)],1)*1.414
def pose(T,a,t):
    i=int(round(t*SR))
    if i<0:a=a[-i:];i=0
    m=min(len(a),len(T)-i)
    if m>0:T[i:i+m]+=a[:m]
def bords(a,fi,fo):
    a=a.copy();x=min(int(fi*SR),len(a)//2);y=min(int(fo*SR),len(a)//2)
    if x:a[:x]*=(np.linspace(0,1,x)**1.5)[:,None]
    if y:a[-y:]*=(np.linspace(1,0,y)**1.5)[:,None]
    return a
def mets(T,n,t,db=0,de=0,dur=None,fi=.05,fo=.3,pan=0,r=1.,bas=None,haut=None,norme=True):
    "Lays the sound n at t seconds. db: level, counted from its loudest part. pan: -1 left, 1 right (or [from, to])."
    a=lit(n);a=a[int(de*SR):None if dur is None else int((de+dur*r)*SR)].copy()
    if len(a)<200:return
    if r!=1:a=vite(a,r)
    if bas or haut:a=filtre(a,bas,haut)
    if norme:q=a[:max(1,len(a)//2205)*2205];q=q[:len(q)//2205*2205].reshape(-1,2205,2) if len(a)>=2205 else a[None];e=np.sqrt((q**2).mean((1,2)));a=a*(.25/(np.percentile(e,96)+1e-6))
    pose(T,pan2(bords(a,fi,fo),pan).astype(np.float32)*10**(db/20),t)
def boum(T,t,db=0,f0=62,f1=27,d=1.6,pan=0):
    n=int(d*SR);x=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-x*7);a=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*3.1/d*1.4)*np.minimum(1,x*400);b=G.standard_normal(n)*np.exp(-x*9)*.35;b=filtre(np.stack([b,b],1),900)[:,0];pose(T,pan2(np.stack([a*.8+b]*2,1),pan).astype(np.float32)*.42*10**(db/20),t)
def vallee(a,d=2.6,vol=.30,bas=3200,pre=.03):
    "the echo of the place"
    n=int(d*SR);g=np.random.default_rng(3);k=g.standard_normal((n,2))*np.exp(-np.arange(n)/SR*6.9/d)[:,None];k=filtre(k,bas,120);k/=np.sqrt((k**2).sum(0));m=len(a)+n;X=np.fft.rfft(a,m,axis=0)*np.fft.rfft(k,m,axis=0);w=np.fft.irfft(X,m,axis=0)*vol;o=np.zeros((m+int(pre*SR),2),np.float32);o[:len(a)]+=a;o[int(pre*SR):]+=w;return o
def tambour(d=1.1,f0=96,f1=52,dur=.8,grain=.5,graine=0):
    "a big drum of ours: skin, stick, body"
    g=np.random.default_rng(graine);n=int(d*SR);x=np.arange(n)/SR;f=f1+(f0-f1)*np.exp(-x*22);a=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-x*5.2/dur)+.35*np.sin(2*np.pi*np.cumsum(f*1.59)/SR)*np.exp(-x*9/dur)+.18*np.sin(2*np.pi*np.cumsum(f*2.3)/SR)*np.exp(-x*14/dur);b=filtre(np.stack([g.standard_normal(n)]*2,1)*np.exp(-x*38)[:,None],2600,180);o=np.stack([a,a],1)*.75+b*grain*2.2;return (np.tanh(o*1.5)*.5).astype(np.float32)
def cuivres(f,d=2.6,ouvre=.35,fort=1.):
    "low brass of ours: many slightly false horns, the sound opens then closes"
    n=int((d+.5)*SR);x=np.arange(n)/SR;g=np.random.default_rng(int(f*7));o=np.zeros((n,2))
    for h,v in((1,1.),(1.5,.55),(2,.8),(3,.30),(4,.28)):
        for q in range(5):
            y=f*h*(1+g.normal(0,.0035)+.0025*np.sin(2*np.pi*(4.1+q*.23)*x+q)*np.minimum(1,x*1.2));p=np.cumsum(y)/SR+g.random();s=2*(p%1)-1;o+=np.stack([s*(.5+.5*np.sin(q*2.1)*.7),s*(.5-.5*np.sin(q*2.1)*.7)],1)*v/5
    e=np.minimum(1,x/.07)*np.where(x<d,1,np.exp(-(x-d)*9))*np.exp(-x*.35);k=np.minimum(1,x/ouvre)*np.exp(-np.maximum(0,x-ouvre)*.8);b=[filtre(o,q,30,3) for q in(180,500,1300,2600)];w=k*3*fort;out=sum(b[i]*np.clip(1-np.abs(w-i),0,1)[:,None] for i in range(4));return (np.tanh(out*e[:,None]*1.6)*.42).astype(np.float32)
def tenue(f,d,voix=6,bas=700,souffle=.0,graine=5):
    "one held note of strings"
    n=int(d*SR);x=np.arange(n)/SR;g=np.random.default_rng(graine);o=np.zeros((n,2))
    for h,v in((1,1.),(2,.42),(3,.16)):
        for q in range(voix):
            y=f*h*(1+g.normal(0,.0028)+.0016*np.sin(2*np.pi*(4.6+g.random())*x+g.random()*6));p=np.cumsum(y)/SR+g.random();s=(2*(p%1)-1)*(1+.18*np.sin(2*np.pi*(.11+.07*g.random())*x+g.random()*6));k=g.uniform(-.8,.8);o+=np.stack([s*np.sqrt((1-k)/2),s*np.sqrt((1+k)/2)],1)*v/voix
    o=filtre(o,bas,40,3)
    if souffle:o+=filtre(np.stack([g.standard_normal(n),g.standard_normal(n)],1),bas*3,bas)*souffle
    return o.astype(np.float32)
doux=lambda a,p=.92,s=.6:np.where(np.abs(a)>s,np.sign(a)*(s+(p-s)*np.tanh((np.abs(a)-s)/(p-s))),a).astype(np.float32)
def rms(a):return 20*np.log10(np.sqrt((np.asarray(a,float)**2).mean())+1e-6)
def ecrit(a,f,k=None):
    t=f+'.tmp'+os.path.splitext(f)[1];subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','2','-i','-']+(['-c:a','libmp3lame','-b:a',f'{k}k','-map_metadata','-1'] if k else ['-c:a','pcm_s16le'])+[t],input=np.asarray(a,np.float32).tobytes(),check=True);os.replace(t,f)

def place_voix(x,t0,force=1.):
    "x lies at t0 in the film: it gives way where somebody speaks (from 0.12 s before to 0.10 s after), more where it is loud"
    x=x.copy()
    for k in DIT:
        for v,q in DIT[k]:
            f=MAT+f'pret/fin2_{v}.mp3'
            if not os.path.exists(f):continue
            a=lit('fin2_'+v);s=DEB[k]+q-t0;i=int((s+.05)*SR);j=int((s+len(a)/SR-.12)*SR)
            if j<=0 or i>=len(x):continue
            l=rms(x[max(0,i):min(len(x),j)]);d=np.clip((l-CIBLE+SOUS.get(v,0))*force,0,22)
            if d>.3:y=np.arange(len(x))/SR;x*=(10**(-np.interp(y,[s-.10,s+.06,s+len(a)/SR-.10,s+len(a)/SR+.12],[0,d,d,0])/20))[:,None].astype(np.float32)
    return x
SOUS={'g2_13':5,'g2_15':-3.5,'g2_18':2,'g2_31':2}   # those that need more room
CIBLE=-24.5
