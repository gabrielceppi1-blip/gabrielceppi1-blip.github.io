# Past round 40 the dead stop getting tougher so fast: round 100 can be reached with the best equipment.
import sys,re; sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v15/outils')
from ed import ed
R=sys.argv[1]
t=open(R+'manches.js',encoding='utf8').read();a=t[t.index("/** Life of an ordinary one:"):].rstrip('\n')
ed(R+'manches.js',[(a,'''/** Life of an ordinary one: each giant beaten makes them all tougher, and past round 25 it runs away; past round 40 it only creeps up, so that a well armed player can see round 100. */
export const vie=(n,dur)=>{const m=min(n,40);return(70+m*14)*(1+.14*min(dur,6))*(m>25?1.055**(m-25):1)*(1+.025*Math.max(0,n-40))};
/** The same for a giant. */
export const geant=(n,dur)=>{const m=min(n,40);return(1500+m*230)*(1+.12*min(dur,6))*(m>25?1.05**(m-25):1)*(1+.03*Math.max(0,n-40))};'''),
("P.left=min(P.left,240+40*more)","P.left=min(P.left,190+40*more)")])
t=open(R+'survie.js',encoding='utf8').read();m=re.search(r"import ?\{([^}]*)\} ?from '\./manches\.js'",t);print(m.group(0))
ed(R+'survie.js',[("boss?(1500+n*230)*(1+.12*(V.dur??0))*(n>25?1.05**(n-25):1):vie(","boss?geant(n,V.dur??0):vie("),(m.group(0),m.group(0).replace(m.group(1),m.group(1)+',geant'))])
