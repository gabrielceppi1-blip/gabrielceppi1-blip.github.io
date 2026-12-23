"""The sound of the film, laid on the same figures as sacre.js: music, pilot, blades, smoke, steps. python3 son.py -> film_son.wav"""
import numpy as np, re, subprocess, json, wave
F='/tmp/claude-0/s/676820219990/scratchpad/v17/tournage/'; SR=44100; s=open(F+'neuf/sacre.js',encoding='utf8').read()
P=json.loads(re.search(r'export const PLANS=(\[\[.*?\]\]);',s).group(1).replace("'",'"')); M=re.search(r'const MOTS=(\{.*?\});',s).group(1); T={}; t=0
for n,d in P: T[n]=t; t+=d
D=t+.3; X=np.zeros((int(D*SR)+SR*8,2),np.float32)
def lit(n): return np.frombuffer(subprocess.run(['ffmpeg','-v','quiet','-i',F+'f/'+n+'.mp3','-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'<f4').reshape(-1,2).copy()
def met(a,q,g=1.,pan=0.):
    i=int(q*SR); a=a[:max(0,len(X)-i)]; X[i:i+len(a)]+=a*g*np.array([1-max(0,pan),1+min(0,pan)],np.float32)
met(lit('musique_sacre'),T['fumee'],.60)
# the pilot: his words sit above the rest
V=[]
for n,l in re.findall(r"(\w+):\[((?:\['\w+',[\d.]+\],?)+)\]",M):
    for v,q in re.findall(r"\['(\w+)',([\d.]+)\]",l): a=lit('voix_'+v); met(a,T[n]+float(q),1.12); V.append((T[n]+float(q),len(a)/SR))
# the blades: how loud at each moment
E=[(T['fumee'],.04),(T['fumee']+2.5,.16),(T['pose'],.42),(T['pose']+2.4,.62),(T['course'],.55),(T['monte'],.66),(T['decolle'],.62),(T['large']-.3,.34),(T['large']+.2,.30),(T['pieds'],.44),(T['carte'],.10),(T['visage'],.34),(D-.8,.26),(D,.0)]
b=lit('helico_vol'); n=len(X); k=int(.25*SR); r=np.linspace(0,1,k)[:,None]; L=np.zeros((n+len(b),2),np.float32); i=int(T['fumee']*SR)
while i<n: c=b.copy(); c[:k]*=r; c[-k:]*=r[::-1]; L[i:i+len(c)]+=c; i+=len(c)-k
q=np.arange(n)/SR; X+=L[:n]*np.interp(q,[e[0] for e in E],[e[1] for e in E])[:,None]*(q>=T['fumee'])[:,None]
p=lit('helico_passe')
for q,g in((T['fumee']+1.2,.30),(T['decolle'],.50),(T['large'],.42)): met(p,q,g)
for q,g in((T['fumee']-.0,.55),(T['fumee']+.5,.35)): met(lit('fumi'),q,g)
# the last shot, slowed down: a blow, its long tail, two notes
g=np.random.default_rng(4); m=int(2.6*SR); q=np.arange(m)/SR; o=np.sin(2*np.pi*np.cumsum(38+70*np.exp(-q*6))/SR)*np.exp(-q*1.9)*.85; w=np.convolve(g.standard_normal(m),np.ones(18)/18,'same'); o+=w*np.exp(-q*5)*1.3; w2=np.convolve(g.standard_normal(m),np.ones(90)/90,'same'); o+=w2*np.exp(-q*1.3)*1.4; met(np.stack([o,o],1).astype(np.float32),.02,.55)
for f,a in((660,.35),(880,.62)): u=int(1.4*SR); q=np.arange(u)/SR; o=(np.sin(2*np.pi*f*q)+.4*np.sin(2*np.pi*f*2*q))*np.exp(-q*3.2)*np.minimum(1,q*200)*.11; met(np.stack([o,o],1).astype(np.float32),a)
# steps on the grass, then on the floor
for i in range(11): u=int(.09*SR); q=np.arange(u)/SR; o=np.convolve(g.standard_normal(u),np.ones(10)/10,'same')*np.exp(-q*46)*.55; met(np.stack([o,o],1).astype(np.float32),T['course']+.15+i*.315,.34,.2*(-1)**i)
for q0,z in((T['monte']+.12,.5),(T['monte']+.58,.9)): u=int(.22*SR); q=np.arange(u)/SR; o=(np.sin(2*np.pi*92*q)*.7+np.convolve(g.standard_normal(u),np.ones(7)/7,'same'))*np.exp(-q*26); met(np.stack([o,o],1).astype(np.float32),q0,.5*z)
X=X[:int(D*SR)]
# the music gives way to the voice
duck=np.ones(len(X),np.float32); X*=np.minimum(1,(len(X)-np.arange(len(X)))/(1.1*SR))[:,None]; e=np.abs(X).max(); X=np.tanh(X*1.05)/np.tanh(1.05) if e>1 else X
w=wave.open(F+'film_son.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(X,-1,1)*32000).astype('<i2').tobytes()); w.close(); print('son',round(len(X)/SR,2),'s, crête',round(float(e),2),'voix',[(round(a,1),round(b,1)) for a,b in V])
