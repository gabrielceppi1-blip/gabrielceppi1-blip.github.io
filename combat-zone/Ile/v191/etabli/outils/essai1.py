import sys;sys.path.insert(0,'/tmp/claude-0/s/676820219990/scratchpad/v191/etabli/outils')
from convertit import *
# first look: every model as it lies in its file, small pictures
for n,d,want in (('sac0','sacs0',9e9),('sac2','sacs2',9e9),('sac3','sacs3',9e9),('sac11','sacs11',9e9),('sac62','sacs62',9e9),('sac64','sacs64',9e9),('couteau','petits78',12000),('kabar','petits33',9e9),('grenade_','petits77',9e9),('coffret','fond8',14000),('coffret2','fond54',9e9),('radio','petits7',9e9),('plaques','petits31',9e9)):
    J,L=lis(d);ms=list(dict.fromkeys(o['m'] for o in L))
    for i,m in enumerate(ms):matiere(n+(str(i) if i else ''),d,J,m,sc=1024,sn=1024,sa=512)
    objet(n,L,{m:n+(str(i) if i else '') for i,m in enumerate(ms)},dim=1,axe=int(np.argmax(np.ptp(np.concatenate([o['P'] for o in L]),0))),want=want)
ecrit('etabli_vu')
